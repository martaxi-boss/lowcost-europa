from datetime import timedelta

from django.core.management.base import BaseCommand, CommandError
from django.db.models import OuterRef, Q, Subquery
from django.utils import timezone

from apps.catalog.models import Offer, OfferObservation, ProductFamily
from apps.catalog.services.existing_offer_refresh import observe_existing_offer_detail_batch
from apps.integrations.aliexpress.client import (
    MAX_DETAIL_BATCH_SIZE,
    AliExpressClient,
    format_execution_metrics,
)
from apps.integrations.aliexpress.exceptions import (
    AliExpressAPIError,
    AliExpressError,
    AliExpressRateLimitError,
)


class Command(BaseCommand):
    help = (
        "Revalidate stale prices for existing storefront offers without changing "
        "affiliate links."
    )

    def add_arguments(self, parser):
        parser.add_argument("--commit", action="store_true")
        parser.add_argument("--days", type=int, default=7)
        parser.add_argument("--batch-size", type=int, default=5)
        parser.add_argument("--limit", type=int)

    def handle(self, *args, **options):
        days = options["days"]
        batch_size = options["batch_size"]
        limit = options["limit"]
        if days < 1:
            raise CommandError("--days must be at least 1")
        if not 1 <= batch_size <= MAX_DETAIL_BATCH_SIZE:
            raise CommandError(f"--batch-size must be between 1 and {MAX_DETAIL_BATCH_SIZE}")
        if limit is not None and limit < 1:
            raise CommandError("--limit must be at least 1")

        operational = [
            ProductFamily.Status.NEW,
            ProductFamily.Status.TESTING,
            ProductFamily.Status.VERIFIED,
            ProductFamily.Status.PROVEN,
            ProductFamily.Status.WINNER,
            ProductFamily.Status.OBSERVATION,
        ]
        latest_pt_eur_price = (
            OfferObservation.objects.filter(
                offer_id=OuterRef("pk"),
                destination_country="PT",
                currency__iexact="EUR",
                price__gt=0,
            )
            .order_by("-observed_at", "-pk")
            .values("observed_at")[:1]
        )
        cutoff = timezone.now() - timedelta(days=days)
        queryset = (
            Offer.objects.filter(
                is_active=True,
                owner_hidden=False,
                family_placements__product_family__status__in=operational,
            )
            .annotate(last_pt_eur_price_at=Subquery(latest_pt_eur_price))
            .filter(Q(last_pt_eur_price_at__lt=cutoff) | Q(last_pt_eur_price_at__isnull=True))
            .distinct()
            .order_by("pk")
        )
        offer_ids = list(queryset.values_list("pk", flat=True))
        if limit is not None:
            offer_ids = offer_ids[:limit]
        self.stdout.write(f"STALE_OFFERS={len(offer_ids)} MARKET=PT CURRENCY=EUR")
        if not options["commit"]:
            self.stdout.write("DRY_RUN_PASS — no provider calls and no database writes")
            return

        client = AliExpressClient()
        observed = missing = invalid = batches = 0
        try:
            for start in range(0, len(offer_ids), batch_size):
                result = observe_existing_offer_detail_batch(
                    offer_ids[start : start + batch_size],
                    country="PT",
                    currency="EUR",
                    client=client,
                )
                batches += 1
                observed += result.observed_offers
                missing += len(result.missing_products)
                invalid += len(result.invalid_products)
        except AliExpressRateLimitError as exc:
            self.stdout.write("\n".join(format_execution_metrics(client.execution_metrics)))
            self.stdout.write("RATE_LIMIT_ABORT=YES")
            raise CommandError(
                "AliExpress rate-limit abort; prior valid batches remain recorded"
            ) from exc
        except AliExpressAPIError as exc:
            self.stdout.write("\n".join(format_execution_metrics(client.execution_metrics)))
            safe_code = "".join(
                character
                for character in exc.code
                if character.isalnum() or character in "._-"
            )
            safe_sub_code = "".join(
                character for character in exc.sub_code if character.isalnum() or character in "._-"
            )
            self.stdout.write(f"API_ERROR_CODE={safe_code or 'UNSPECIFIED'}")
            self.stdout.write(f"API_ERROR_SUB_CODE={safe_sub_code or 'UNSPECIFIED'}")
            raise CommandError("AliExpressAPIError") from None
        except AliExpressError as exc:
            self.stdout.write("\n".join(format_execution_metrics(client.execution_metrics)))
            raise CommandError(type(exc).__name__) from None

        self.stdout.write(
            f"BATCHES={batches} OBSERVED={observed} MISSING={missing} INVALID={invalid}"
        )
        self.stdout.write("\n".join(format_execution_metrics(client.execution_metrics)))
        self.stdout.write(self.style.SUCCESS("PRICE_REVALIDATION_PASS"))
