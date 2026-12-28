"""Availability-only AliExpress checks across all five Owner-curated storefronts.

Definitive deleted/nonexistent products are hidden on their first authoritative signal.
Temporary stock-out/offline signals need two checks, protecting against false positives.
Never create/change affiliate URLs, publish products or reactivate hidden items.
"""

from dataclasses import dataclass, field, replace
from datetime import timedelta

from django.db import transaction
from django.db.models import F, Max, OuterRef, Q, Subquery
from django.utils import timezone

from apps.catalog.models import Offer, OfferObservation
from apps.catalog.services.manual_storefront import MANUAL_ONLY_FAMILY_SLUGS
from apps.catalog.services.offer_maintenance import (
    is_factually_available,
    is_factually_unavailable,
    maintenance_run_lock,
)
from apps.integrations.aliexpress.client import AliExpressClient
from apps.integrations.aliexpress.config import AliExpressConfig
from apps.integrations.aliexpress.exceptions import (
    AliExpressAPIError,
    AliExpressError,
    AliExpressListingStateError,
    AliExpressRateLimitError,
    AliExpressRuntimeStateError,
)

# A single negative response is not sufficient to remove an Owner-curated offer.
MIN_CONFIRMATION_GAP = timedelta(minutes=20)
MAX_CONFIRMATION_AGE = timedelta(hours=6)
MAX_BATCH_SIZE = 10
# One batched detail request and at most one individually attributable probe.
MIN_MONITOR_INTERVAL_SECONDS = 10.0


@dataclass
class AvailabilityReport:
    selected: int = 0
    checked: int = 0
    explicit_unavailable: int = 0
    awaiting_confirmation: int = 0
    removed_from_storefront: int = 0
    available: int = 0
    unknown: int = 0
    matched_without_stock: int = 0
    individual_probes: int = 0
    errors: list[str] = field(default_factory=list)


def select_manual_cavitation_batch(batch_size=MAX_BATCH_SIZE):
    if not 1 <= batch_size <= MAX_BATCH_SIZE:
        raise ValueError("batch_size must be 1..10")
    # The historical ALIEXPRESS offers are intentionally NOT selected.
    # Only published Owner links in a manual-only category are eligible.
    latest_pt = OfferObservation.objects.filter(
        offer_id=OuterRef("pk"), destination_country="PT"
    ).order_by("-observed_at", "-pk")
    queryset = (
        Offer.objects.filter(
            source=Offer.Source.ALIEXPRESS_OWNER,
            is_active=True,
            owner_hidden=False,
            family_placements__product_family__slug__in=MANUAL_ONLY_FAMILY_SLUGS,
        )
        .distinct()
        .annotate(
            last_pt_state=Subquery(latest_pt.values("availability")[:1]),
            last_pt_check=Max(
                "observations__observed_at",
                filter=Q(observations__destination_country="PT"),
            )
        )
        .order_by(F("last_pt_check").asc(nulls_first=True), "pk")
    )
    return list(queryset[:batch_size])


def _listing_error_signal(exc):
    """Only a complete listing-specific message is evidence, never a substring."""
    message = " ".join(str(exc).casefold().split()).rstrip(".")
    code = getattr(exc, "code", "").casefold()
    if code in {"401", "403", "429", "500", "502", "503", "504"}:
        return None
    message = message.removeprefix(f"aliexpress api error {code}: ").removeprefix("aliexpress ")
    for kind in ("product", "item"):
        if message in {f"{kind} {suffix}" for suffix in
                       ("does not exist", "not found", "removed", "deleted")}:
            return "definitive"
        if message in {f"{kind} {suffix}" for suffix in
                       ("unavailable", "sold out", "out of stock")}:
            return "temporary"
    return None


def _definitively_removed_detail(detail):
    status = str(getattr(detail, "availability_raw", "") or "").casefold()
    status = " ".join(status.replace("_", " ").replace("-", " ").split())
    return status in {"removed", "deleted"}


def _probe_first(candidates, now):
    """One follow-up for a recent attributable negative; otherwise least recently probed."""
    def priority(offer):
        due = (
            offer.last_pt_state == OfferObservation.Availability.UNAVAILABLE
            and offer.last_pt_check is not None
            and MIN_CONFIRMATION_GAP <= now - offer.last_pt_check <= MAX_CONFIRMATION_AGE
        )
        prior = offer.availability_probed_at
        return (not due, prior is not None, prior or now, offer.pk)

    return min(candidates, key=priority).external_product_id if candidates else None


def _record_check(offer_id, status, now, *, definitive=False, individually_probed=False):
    """Lock each offer and commit only the availability observation or hide flag."""
    with transaction.atomic():
        offer = Offer.objects.select_for_update().get(pk=offer_id)
        if (
            offer.source != Offer.Source.ALIEXPRESS_OWNER
            or offer.owner_hidden
            or not offer.is_active
        ):
            return "SKIPPED"
        if not offer.family_placements.filter(
            product_family__slug__in=MANUAL_ONLY_FAMILY_SLUGS
        ).exists():
            return "SKIPPED"

        previous = (
            OfferObservation.objects.filter(
                offer=offer, destination_country="PT", observed_at__lte=now
            )
            .order_by("-observed_at", "-pk")
            .first()
        )
        OfferObservation.objects.create(
            offer=offer,
            observed_at=now,
            destination_country="PT",
            availability=status,
        )
        if individually_probed:
            # This is an attempt timestamp, never a claim of listing/stock availability.
            offer.availability_probed_at = now
            offer.save(update_fields=["availability_probed_at"])
        if status != OfferObservation.Availability.UNAVAILABLE:
            return status

        confirmed = (
            previous is not None
            and previous.availability == OfferObservation.Availability.UNAVAILABLE
            and MIN_CONFIRMATION_GAP <= now - previous.observed_at <= MAX_CONFIRMATION_AGE
        )
        if not definitive and not confirmed:
            return "AWAITING_CONFIRMATION"

        # The affiliate URL itself, commercial details and historical clicks
        # remain immutable. Hide also blocks /go/ before anybody can click.
        offer.owner_hidden = True
        offer.is_active = False
        offer.save(update_fields=["owner_hidden", "is_active", "updated_at"])
        return "REMOVED"


def monitor_cavitation_availability(*, batch_size=MAX_BATCH_SIZE, client=None, now=None):
    now = now or timezone.now()
    if client is None:
        config = AliExpressConfig.from_env()
        client = AliExpressClient(
            replace(
                config,
                min_interval_seconds=max(
                    config.min_interval_seconds, MIN_MONITOR_INTERVAL_SECONDS
                ),
                backoff_base_seconds=max(config.backoff_base_seconds, 10.0),
                backoff_max_seconds=max(config.backoff_max_seconds, 30.0),
            )
        )
    report = AvailabilityReport()
    with maintenance_run_lock():
        offers = select_manual_cavitation_batch(batch_size)
        report.selected = len(offers)
        details = {}
        batch_mode = len(offers) > 1
        probe_id = None
        if batch_mode:
            ids = [offer.external_product_id for offer in offers]
            try:
                products = client.get_product_details(ids, "PT", "EUR")
                details = {product.product_id: product for product in products}
                # A missing entry is not evidence that the seller removed it.
                # Probe at most one missing ID per execution; all other misses
                # are UNKNOWN, never inferred as definitive removal.
                probe_id = _probe_first(
                    [o for o in offers if o.external_product_id not in details], now
                )
            except (AliExpressRateLimitError, AliExpressRuntimeStateError):
                raise
            except (AliExpressAPIError, AliExpressListingStateError) as exc:
                report.errors.append("BATCH:API")
                # A batch-level not-found error cannot identify a product.
                # Only a single-ID request may turn this into removal evidence.
                if _listing_error_signal(exc):
                    probe_id = _probe_first(offers, now)
            except AliExpressError as exc:
                report.errors.append("BATCH:" + exc.__class__.__name__)
        for offer in offers:
            status = OfferObservation.Availability.UNKNOWN
            definitive = False
            individual = not batch_mode or offer.external_product_id == probe_id
            try:
                if individual:
                    report.individual_probes += 1
                    detail = client.get_product_detail(
                        offer.external_product_id, "PT", "EUR"
                    )
                else:
                    detail = details.get(offer.external_product_id)
            except (AliExpressRateLimitError, AliExpressRuntimeStateError):
                # Do not interpret rate limits, credentials or failed runtime as
                # seller unavailability; signal failure to the systemd job.
                raise
            except (AliExpressAPIError, AliExpressListingStateError) as exc:
                signal = _listing_error_signal(exc)
                if signal:
                    status = OfferObservation.Availability.UNAVAILABLE
                    definitive = signal == "definitive"
                else:
                    report.errors.append(offer.external_product_id + ":API")
            except AliExpressError as exc:
                report.errors.append(offer.external_product_id + ":" + exc.__class__.__name__)
            else:
                if detail is None:
                    report.errors.append(offer.external_product_id + ":MissingBatchDetail")
                elif detail.product_id == offer.external_product_id:
                    if is_factually_unavailable(detail):
                        status = OfferObservation.Availability.UNAVAILABLE
                        definitive = _definitively_removed_detail(detail)
                    elif is_factually_available(detail):
                        status = OfferObservation.Availability.AVAILABLE
                    else:
                        report.matched_without_stock += 1
                else:
                    report.errors.append(offer.external_product_id + ":ProductIdMismatch")

            result = _record_check(
                offer.pk, status, now, definitive=definitive, individually_probed=individual
            )
            if result == "SKIPPED":
                continue
            report.checked += 1
            if status == OfferObservation.Availability.UNAVAILABLE:
                report.explicit_unavailable += 1
            if result == "AWAITING_CONFIRMATION":
                report.awaiting_confirmation += 1
            elif result == "REMOVED":
                report.removed_from_storefront += 1
            elif result == OfferObservation.Availability.AVAILABLE:
                report.available += 1
            else:
                report.unknown += 1
    return report
