from contextlib import nullcontext
from datetime import timedelta
from unittest.mock import Mock, patch

from django.contrib.auth import get_user_model
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from apps.catalog.models import (
    Offer,
    OfferCandidate,
    OfferClick,
    OfferFamilyPlacement,
    OfferObservation,
    ProductFamily,
)
from apps.catalog.services.cavitation_availability import (
    monitor_cavitation_availability,
    select_manual_cavitation_batch,
)
from apps.catalog.services.offer_maintenance import select_maintenance_batch
from apps.integrations.aliexpress.client import AliExpressClient
from apps.integrations.aliexpress.exceptions import (
    AliExpressAPIError,
    AliExpressRateLimitError,
    AliExpressResponseError,
    AliExpressTransportError,
)
from apps.integrations.aliexpress.types import AliExpressProduct


@override_settings(PUBLIC_RECENT_PRICE_REQUIRED=True)
class CavitationManualOnlyTests(TestCase):
    def setUp(self):
        self.family = ProductFamily.objects.create(
            name="Cavitação + RF + Vacuum",
            slug="cavitacao-rf-vacuum-corpo",
            display_order=1,
        )
        self.other = ProductFamily.objects.create(
            name="HIFU", slug="hifu", display_order=4
        )
        self.staff = get_user_model().objects.create_user(
            username="cavitation-owner", password="secret", is_staff=True
        )
        self.manual = self.make_offer("1005012193878441", self.family)
        OfferObservation.objects.create(
            offer=self.manual, destination_country="PT",
            price="139.90", currency="EUR",
        )
        self.legacy = Offer.objects.create(
            source=Offer.Source.ALIEXPRESS,
            external_product_id="legacy-cav",
            title="Legacy should not be published or auto-refreshed",
            product_family=self.family,
        )
        self.pending = OfferCandidate.objects.create(
            product_family=self.family,
            source=Offer.Source.ALIEXPRESS,
            external_product_id="legacy-pending",
        )

    @staticmethod
    def make_offer(product_id, family):
        offer = Offer.objects.create(
            source=Offer.Source.ALIEXPRESS_OWNER,
            external_product_id=product_id,
            title="Owner product " + product_id,
            affiliate_url="https://s.click.aliexpress.com/e/_" + product_id,
            product_url="https://www.aliexpress.com/item/" + product_id + ".html",
            image_url="https://ae01.alicdn.com/kf/test-product.jpg",
            protocol_verified_at=timezone.now(),
        )
        OfferFamilyPlacement.objects.create(
            offer=offer, product_family=family,
        )
        return offer

    def test_owner_historical_eur_price_survives_24h_and_null_availability(self):
        previous = timezone.now() - timedelta(days=2)
        OfferObservation.objects.filter(
            offer=self.manual, price__isnull=False
        ).update(observed_at=previous)
        # This is what the availability-only timer writes: no price.
        OfferObservation.objects.create(
            offer=self.manual, destination_country="PT",
            observed_at=timezone.now(),
            availability=OfferObservation.Availability.UNKNOWN,
        )
        count_before = OfferObservation.objects.filter(offer=self.manual).count()
        original_url = self.manual.affiliate_url

        for url in (
            reverse("storefront:home"),
            reverse("storefront:product-family-detail", args=[self.family.slug]),
        ):
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertContains(response, "139,90 EUR")
                if url == reverse("storefront:home"):
                    self.assertContains(response, "Observado em")
                else:
                    self.assertNotContains(response, "Observado em")
        detail = self.client.get(
            reverse("storefront:product-family-detail", args=[self.family.slug])
        )
        self.assertIn('data-price="139.90" data-currency="EUR"', detail.content.decode())
        self.assertEqual(OfferObservation.objects.filter(offer=self.manual).count(), count_before)
        self.manual.refresh_from_db()
        self.assertEqual(self.manual.affiliate_url, original_url)
        self.assertEqual(
            self.client.head(reverse("storefront:offer-go", args=[self.manual.pk])).status_code,
            302,
        )

    def test_owner_eur_price_older_than_seven_days_shows_explicit_warning(self):
        OfferObservation.objects.filter(
            offer=self.manual, price__isnull=False
        ).update(observed_at=timezone.now() - timedelta(days=12))
        detail = self.client.get(
            reverse("storefront:product-family-detail", args=[self.family.slug])
        )
        self.assertContains(detail, "139,90 EUR")
        self.assertContains(detail, "Observação com mais de 7 dias.")
        self.assertContains(detail, "Confirme o preço atual no parceiro.")

    def test_owner_without_genuine_pt_eur_price_stays_unavailable(self):
        OfferObservation.objects.filter(offer=self.manual).delete()
        now = timezone.now()
        for price, currency, age in (
            ("0.00", "EUR", 3),
            ("999.00", "USD", 2),
            ("500.00", "EUR", -1),
        ):
            OfferObservation.objects.create(
                offer=self.manual, price=price, currency=currency,
                destination_country="PT",
                observed_at=now - timedelta(hours=age),
            )
        OfferObservation.objects.create(
            offer=self.manual, price="300.00", currency="EUR",
            destination_country="ES", observed_at=now - timedelta(hours=1),
        )
        detail = self.client.get(
            reverse("storefront:product-family-detail", args=[self.family.slug])
        )
        self.assertContains(detail, "Preço observado")
        self.assertContains(detail, "Não disponível")
        self.assertNotContains(detail, "999,00 USD")
        self.assertNotContains(detail, "500,00 EUR")
        self.assertNotContains(detail, "300,00 EUR")
        self.assertNotContains(detail, "0,00 EUR")

    def test_private_panel_shows_only_montra_and_delete(self):
        self.client.force_login(self.staff)
        url = reverse("owner-panel:family", args=[self.family.slug])
        for suffix in ("", "?vista=rever", "?vista=aprovados"):
            response = self.client.get(url + suffix)
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, "MONTRA")
            self.assertContains(response, "ELIMINAR DA MONTRA")
            self.assertContains(response, "CONFIRMAR ELIMINAÇÃO")
            self.assertNotContains(response, "A REVER")
            self.assertNotContains(response, "APROVAR")
            self.assertNotContains(response, "REVALIDAR")
            self.assertNotContains(response, "GERAR LINK")

    def test_private_public_category_only_has_manual_delete_action(self):
        self.client.force_login(self.staff)
        response = self.client.get(
            reverse("storefront:product-family-detail", args=[self.family.slug])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "ELIMINAR DA MONTRA")
        self.assertNotContains(response, "A rever <span>")
        self.assertNotContains(response, "MUDAR FAMÍLIA")
        self.assertNotContains(response, "APROVAR")
        self.assertNotContains(response, "RETIRAR DA MONTRA")

    def test_owner_can_remove_exactly_one_offer_without_changing_link(self):
        second = self.make_offer("1005002200220022", self.family)
        other = self.make_offer("1005003300330033", self.other)
        self.client.force_login(self.staff)
        original = self.manual.affiliate_url
        response = self.client.post(
            reverse("owner-panel:offer-hide", args=[self.family.slug, self.manual.pk])
        )
        self.assertEqual(response.status_code, 302)
        self.manual.refresh_from_db()
        second.refresh_from_db()
        other.refresh_from_db()
        self.assertTrue(self.manual.owner_hidden)
        self.assertEqual(self.manual.affiliate_url, original)
        self.assertFalse(second.owner_hidden)
        self.assertFalse(other.owner_hidden)
        self.assertEqual(
            self.client.head(reverse("storefront:offer-go", args=[self.manual.pk])).status_code,
            404,
        )
        self.assertEqual(OfferClick.objects.filter(offer=self.manual).count(), 0)
        response = self.client.get(reverse("owner-panel:family", args=[self.family.slug]))
        self.assertNotContains(response, self.manual.title)
        self.assertContains(response, second.title)

    def test_manual_action_requires_csrf_and_owner(self):
        url = reverse("owner-panel:offer-hide", args=[self.family.slug, self.manual.pk])
        self.assertEqual(self.client.post(url).status_code, 302)
        strict = Client(enforce_csrf_checks=True)
        strict.force_login(self.staff)
        self.assertEqual(strict.post(url).status_code, 403)
        self.manual.refresh_from_db()
        self.assertFalse(self.manual.owner_hidden)

    def test_legacy_actions_are_forbidden_for_cavitation(self):
        self.client.force_login(self.staff)
        endpoints = (
            ("manual-candidate-intake", [self.family.slug]),
            ("candidate-approve", [self.family.slug, self.pending.pk]),
            ("candidate-reject", [self.family.slug, self.pending.pk]),
            ("candidate-revalidate", [self.family.slug, self.pending.pk]),
            ("candidate-move", [self.family.slug, self.pending.pk]),
            ("offer-publish", [self.family.slug, self.manual.pk]),
        )
        for name, args in endpoints:
            with self.subTest(name=name):
                self.assertEqual(
                    self.client.post(reverse("owner-panel:" + name, args=args)).status_code,
                    403,
                )

    @override_settings(LOCALE_SEO_ENABLED=True)
    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_pt_stockout_does_not_global_hide_and_only_pt_positive_resolves(self, lock):
        lock.return_value = nullcontext()
        client = Mock()
        client.get_product_detail.return_value = AliExpressProduct(
            product_id=self.manual.external_product_id,
            availability_raw="out of stock",
        )
        start = timezone.now()
        original = self.manual.affiliate_url

        result = monitor_cavitation_availability(client=client, now=start)
        self.assertEqual(result.awaiting_confirmation, 1)
        self.manual.refresh_from_db()
        self.assertFalse(self.manual.owner_hidden)

        result = monitor_cavitation_availability(
            client=client, now=start + timedelta(hours=4)
        )
        self.assertEqual(result.removed_from_storefront, 0)
        self.assertEqual(result.confirmed_pt_unavailable, 1)
        self.manual.refresh_from_db()
        self.assertFalse(self.manual.owner_hidden)
        self.assertTrue(self.manual.is_active)
        flag = self.manual.availability_pt_unavailable_since
        self.assertIsNotNone(flag)
        self.assertEqual(self.manual.affiliate_url, original)
        # Shared redirect and both locale catalogues remain valid. A Portuguese
        # destination price/inventory status may differ from Spain.
        for route in ("product-pt", "product-es"):
            response = self.client.get(reverse("storefront:" + route, args=[self.family.slug]))
            self.assertContains(response, f"/go/{self.manual.pk}/")
        self.assertEqual(
            self.client.head(reverse("storefront:offer-go", args=[self.manual.pk])).status_code,
            302,
        )
        OfferObservation.objects.create(
            offer=self.manual, destination_country="ES",
            observed_at=start + timedelta(hours=4, minutes=1),
            availability=OfferObservation.Availability.AVAILABLE,
        )
        client.get_product_detail.return_value = AliExpressProduct(
            product_id=self.manual.external_product_id, title=self.manual.title,
        )
        unknown = monitor_cavitation_availability(client=client, now=start + timedelta(hours=5))
        self.assertEqual((unknown.selected, unknown.unknown, unknown.unresolved_pt_unavailable),
                         (1, 1, 1))
        self.manual.refresh_from_db()
        self.assertEqual(self.manual.availability_pt_unavailable_since, flag)
        client.get_product_detail.return_value = AliExpressProduct(
            product_id=self.manual.external_product_id,
            title=self.manual.title, availability_raw="in stock",
        )
        positive = monitor_cavitation_availability(client=client, now=start + timedelta(hours=6))
        self.assertEqual((positive.available, positive.unresolved_pt_unavailable), (1, 0))
        self.manual.refresh_from_db()
        self.assertIsNone(self.manual.availability_pt_unavailable_since)
        self.assertTrue(self.manual.is_active)
        self.assertFalse(self.manual.owner_hidden)
        self.assertEqual(client.generate_affiliate_link.call_count, 0)

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_unknown_or_transient_error_never_eliminates_and_breaks_streak(self, lock):
        lock.return_value = nullcontext()
        client = Mock()
        client.get_product_detail.side_effect = [
            AliExpressProduct(product_id=self.manual.external_product_id,
                              availability_raw="offline"),
            AliExpressTransportError("network outage"),
            AliExpressProduct(product_id=self.manual.external_product_id,
                              availability_raw="offline"),
        ]
        start = timezone.now()
        first = monitor_cavitation_availability(client=client, now=start)
        middle = monitor_cavitation_availability(
            client=client, now=start + timedelta(hours=4)
        )
        last = monitor_cavitation_availability(
            client=client, now=start + timedelta(hours=8)
        )
        self.assertEqual(first.awaiting_confirmation, 1)
        self.assertEqual(middle.unknown, 1)
        self.assertEqual(last.awaiting_confirmation, 1)
        self.manual.refresh_from_db()
        self.assertTrue(self.manual.is_active)
        self.assertFalse(self.manual.owner_hidden)

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_explicit_seller_removal_is_hidden_on_first_check(self, lock):
        lock.return_value = nullcontext()
        client = Mock()
        client.get_product_detail.side_effect = AliExpressAPIError(
            "AliExpress product removed by seller"
        )
        original_url = self.manual.affiliate_url
        first = monitor_cavitation_availability(client=client, now=timezone.now())
        self.assertEqual(first.removed_from_storefront, 1)
        self.assertEqual(first.awaiting_confirmation, 0)
        self.manual.refresh_from_db()
        self.assertFalse(self.manual.is_active)
        self.assertTrue(self.manual.owner_hidden)
        self.assertEqual(self.manual.affiliate_url, original_url)
        self.assertEqual(monitor_cavitation_availability(client=client).selected, 0)
        self.assertEqual(client.generate_affiliate_link.call_count, 0)

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_definitive_removed_detail_is_hidden_on_first_check(self, lock):
        lock.return_value = nullcontext()
        client = Mock()
        client.get_product_detail.return_value = AliExpressProduct(
            product_id=self.manual.external_product_id,
            availability_raw="deleted by seller",
        )
        result = monitor_cavitation_availability(client=client, now=timezone.now())
        self.assertEqual(result.removed_from_storefront, 1)
        self.manual.refresh_from_db()
        self.assertTrue(self.manual.owner_hidden)
        self.assertEqual(client.generate_affiliate_link.call_count, 0)

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_stockout_requires_two_signals_at_least_twenty_minutes_apart(self, lock):
        lock.return_value = nullcontext()
        client = Mock()
        client.get_product_detail.return_value = AliExpressProduct(
            product_id=self.manual.external_product_id,
            availability_raw="sold out",
        )
        start = timezone.now()
        first = monitor_cavitation_availability(client=client, now=start)
        too_soon = monitor_cavitation_availability(
            client=client, now=start + timedelta(minutes=10)
        )
        self.assertEqual(first.awaiting_confirmation, 1)
        self.assertEqual(too_soon.awaiting_confirmation, 1)
        self.manual.refresh_from_db()
        self.assertFalse(self.manual.owner_hidden)
        confirmed = monitor_cavitation_availability(
            client=client, now=start + timedelta(minutes=35)
        )
        self.assertEqual(confirmed.removed_from_storefront, 0)
        self.assertEqual(confirmed.confirmed_pt_unavailable, 1)
        self.manual.refresh_from_db()
        self.assertFalse(self.manual.owner_hidden)
        self.assertIsNotNone(self.manual.availability_pt_unavailable_since)
        self.assertEqual(client.generate_affiliate_link.call_count, 0)

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_affiliate_unavailable_or_missing_is_review_even_when_repeated(self, lock):
        lock.return_value = nullcontext()
        client = Mock()
        client.get_product_detail.side_effect = AliExpressAPIError(
            "Product unavailable"
        )
        start = timezone.now()
        first = monitor_cavitation_availability(client=client, now=start)
        self.assertEqual(
            (first.unknown, first.review_pending, first.removed_from_storefront), (1, 1, 0)
        )
        self.manual.refresh_from_db()
        self.assertFalse(self.manual.owner_hidden)
        self.assertEqual(self.manual.availability_review_since, start)
        for msg in ("product not found", "product does not exist", "product removed",
                    "item deleted", "item unavailable"):
            client.get_product_detail.side_effect = AliExpressAPIError(msg)
            second = monitor_cavitation_availability(
                client=client, now=start + timedelta(hours=7)
            )
            self.assertEqual(
                (second.unknown, second.review_stale, second.removed_from_storefront), (1, 1, 0)
            )
        self.manual.refresh_from_db()
        self.assertTrue(self.manual.is_active)
        self.assertEqual(self.manual.availability_review_since, start)
        self.assertEqual(client.generate_affiliate_link.call_count, 0)

    def test_manual_cavitation_and_hifu_are_monitored_but_legacy_is_not(self):
        other_manual = self.make_offer("1005008800880088", self.other)
        selected = select_manual_cavitation_batch()
        self.assertEqual({x.pk for x in selected}, {self.manual.pk, other_manual.pk})
        selected_old = select_maintenance_batch(20)
        self.assertNotIn(self.manual.pk, [x.pk for x in selected_old])
        self.assertNotIn(self.legacy.pk, [x.pk for x in selected_old])
        self.assertNotIn(self.legacy.pk, [x.pk for x in selected])

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_multiple_products_use_one_detail_request(self, lock):
        lock.return_value = nullcontext()
        other = self.make_offer("1005009990000001", self.other)
        client = Mock()
        client.get_product_details.return_value = [
            AliExpressProduct(product_id=other.external_product_id, availability_raw="available"),
            AliExpressProduct(
                product_id=self.manual.external_product_id, availability_raw="available"
            ),
        ]
        result = monitor_cavitation_availability(client=client)
        self.assertEqual(result.selected, 2)
        self.assertEqual(result.checked, 2)
        client.get_product_details.assert_called_once()
        self.assertCountEqual(
            client.get_product_details.call_args.args[0],
            [self.manual.external_product_id, other.external_product_id],
        )
        client.get_product_detail.assert_not_called()
        for offer in (self.manual, other):
            offer.refresh_from_db()
            self.assertTrue(offer.is_active)
            self.assertFalse(offer.owner_hidden)

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_missing_batch_ids_only_one_probe_never_inferred_removed(self, lock):
        lock.return_value = nullcontext()
        second = self.make_offer("1005009990000002", self.other)
        third = self.make_offer("1005009990000003", self.other)
        client = Mock()
        client.get_product_details.return_value = []
        client.get_product_detail.side_effect = AliExpressTransportError("temporary")
        result = monitor_cavitation_availability(client=client)
        self.assertEqual(result.checked, 3)
        self.assertEqual(result.unknown, 3)
        self.assertEqual(result.removed_from_storefront, 0)
        client.get_product_details.assert_called_once()
        client.get_product_detail.assert_called_once()
        for offer in (self.manual, second, third):
            original = offer.affiliate_url
            offer.refresh_from_db()
            self.assertTrue(offer.is_active)
            self.assertFalse(offer.owner_hidden)
            self.assertEqual(offer.affiliate_url, original)

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_batch_level_not_found_never_removes_unidentified_offers(self, lock):
        lock.return_value = nullcontext()
        second = self.make_offer("1005009990000004", self.other)
        third = self.make_offer("1005009990000005", self.other)
        client = Mock()
        client.get_product_details.side_effect = AliExpressAPIError("product not found")
        client.get_product_detail.side_effect = AliExpressAPIError("product not found")
        result = monitor_cavitation_availability(client=client)
        self.assertEqual(result.removed_from_storefront, 0)
        self.assertEqual(result.unknown, 3)
        self.assertEqual(result.review_pending, 1)
        client.get_product_detail.assert_called_once()
        checked_id = client.get_product_detail.call_args.args[0]
        for offer in (self.manual, second, third):
            offer.refresh_from_db()
            self.assertFalse(offer.owner_hidden)
            self.assertTrue(offer.is_active)
            self.assertEqual(
                offer.availability_review_since is not None, offer.external_product_id == checked_id
            )

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_batch_rate_limit_is_visible_and_never_mutates_catalog(self, lock):
        lock.return_value = nullcontext()
        other = self.make_offer("1005009990000006", self.other)
        before = OfferObservation.objects.count()
        client = Mock()
        client.get_product_details.side_effect = AliExpressRateLimitError("quota")
        with self.assertRaises(AliExpressRateLimitError):
            monitor_cavitation_availability(client=client)
        client.get_product_detail.assert_not_called()
        self.assertEqual(OfferObservation.objects.count(), before)
        for offer in (self.manual, other):
            offer.refresh_from_db()
            self.assertTrue(offer.is_active)
            self.assertFalse(offer.owner_hidden)

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_persistent_misses_rotate_one_probe_then_hide_only_proven_item(self, lock):
        lock.return_value = nullcontext()
        others = [self.make_offer(str(1005010000000000 + i), self.other) for i in range(2)]
        ids = {x.external_product_id for x in [self.manual, *others]}
        doomed = others[-1]
        client = object.__new__(AliExpressClient)
        client.config = Mock(tracking_id="fixture")
        singly = []

        def reply(method, params):
            sent = params["product_ids"].split(",")
            if len(sent) == 1:
                singly.append(sent[0])
            envelope = {"resp_code": 200, "result": {"products": {"product": []}}}
            if sent == [doomed.external_product_id]:
                envelope = {"resp_code": 410, "resp_msg": "Product removed by seller."}
            return {"aliexpress_affiliate_productdetail_get_response": {"resp_result": envelope}}

        now = timezone.now()
        with patch.object(client, "_call", side_effect=reply) as calls:
            for i in range(3):
                report = monitor_cavitation_availability(
                    client=client, now=now + timedelta(minutes=30 * i)
                )
                self.assertEqual(report.individual_probes, 1)
            self.assertEqual(calls.call_count, 6)
        self.assertEqual(set(singly), ids)
        self.assertEqual(len(singly), len(ids))
        doomed.refresh_from_db()
        self.assertFalse(doomed.is_active)
        self.assertTrue(doomed.owner_hidden)
        self.assertTrue(OfferFamilyPlacement.objects.filter(offer=doomed).exists())
        self.assertEqual(
            self.client.head(reverse("storefront:offer-go", args=[doomed.pk])).status_code, 404
        )
        body = self.client.get(reverse("storefront:product-family-detail", args=[self.other.slug]))
        self.assertNotContains(body, f"/go/{doomed.pk}/")
        self.assertContains(body, f"/go/{others[0].pk}/")
        self.assertEqual(OfferClick.objects.count(), 0)

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_follow_up_individual_negative_before_rotating_again(self, lock):
        lock.return_value = nullcontext()
        other = self.make_offer("1005010000000060", self.other)
        client = Mock()
        client.get_product_details.return_value = []
        client.get_product_detail.side_effect = AliExpressAPIError("item out of stock")
        start = timezone.now()
        one = monitor_cavitation_availability(client=client, now=start)
        self.assertEqual(one.awaiting_confirmation, 1)
        two = monitor_cavitation_availability(client=client, now=start + timedelta(minutes=40))
        self.assertEqual(two.removed_from_storefront, 0)
        self.assertEqual(two.confirmed_pt_unavailable, 1)
        self.assertEqual(
            client.get_product_detail.call_args_list[0], client.get_product_detail.call_args_list[1]
        )
        self.assertEqual(
            sum(
                Offer.objects.filter(pk=o.pk, is_active=True).exists() for o in (other, self.manual)
            ),
            2,
        )

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_legacy_unavailable_observation_cannot_confirm_new_negative(self, lock):
        lock.return_value = nullcontext()
        start = timezone.now()
        OfferObservation.objects.create(
            offer=self.manual, destination_country="PT", observed_at=start-timedelta(minutes=40),
            availability=OfferObservation.Availability.UNAVAILABLE,
        )
        client = Mock()
        client.get_product_detail.return_value = AliExpressProduct(
            product_id=self.manual.external_product_id, availability_raw="sold out",
        )
        first = monitor_cavitation_availability(client=client, now=start)
        self.assertEqual(first.awaiting_confirmation, 1)
        self.manual.refresh_from_db()
        self.assertTrue(self.manual.is_active)
        self.assertEqual(self.manual.availability_negative_at, start)
        next_report = monitor_cavitation_availability(
            client=client, now=start + timedelta(minutes=30)
        )
        self.assertEqual(next_report.removed_from_storefront, 0)
        self.assertEqual(next_report.confirmed_pt_unavailable, 1)

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_review_persists_through_transient_errors_and_clears_on_exact_detail(self, lock):
        lock.return_value = nullcontext()
        client = Mock()
        start = timezone.now()
        client.get_product_detail.side_effect = AliExpressResponseError("empty")
        first = monitor_cavitation_availability(client=client, now=start)
        self.assertEqual(
            (first.review_required, first.review_pending, first.review_stale), (1, 1, 0)
        )
        client.get_product_detail.side_effect = AliExpressTransportError("temporary")
        later = monitor_cavitation_availability(client=client, now=start+timedelta(hours=7))
        self.assertEqual(
            (later.review_required, later.review_pending, later.review_stale), (0, 1, 1)
        )
        self.manual.refresh_from_db()
        self.assertEqual(self.manual.availability_review_since, start)
        client.get_product_detail.side_effect = None
        client.get_product_detail.return_value = AliExpressProduct(
            product_id=self.manual.external_product_id,
            title=self.manual.title,
        )
        fresh = monitor_cavitation_availability(client=client, now=start+timedelta(hours=8))
        self.assertEqual(
            (fresh.review_pending, fresh.review_stale, fresh.matched_without_stock, fresh.unknown),
            (0, 0, 1, 1),
        )
        self.assertEqual(fresh.removed_from_storefront, 0)
        self.manual.refresh_from_db()
        self.assertTrue(self.manual.is_active)
        self.assertIsNone(self.manual.availability_review_since)

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_nested_not_found_and_ambiguous_detail_states_are_review(self, lock):
        lock.return_value = nullcontext()
        client = object.__new__(AliExpressClient)
        client.config = Mock(tracking_id="fixture")
        now=timezone.now()
        denied={"aliexpress_affiliate_productdetail_get_response": {"resp_result": {
            "resp_code": 404, "resp_msg": "Product not found"
        }}}
        with patch.object(client, "_call", return_value=denied):
            for i in range(2):
                result=monitor_cavitation_availability(
                    client=client, now=now + timedelta(minutes=30*i)
                )
                self.assertEqual(
                    (result.unknown, result.review_pending, result.removed_from_storefront),
                    (1, 1, 0),
                )
        manual_client=Mock()
        for label in ("invalid", "removed", "deleted"):
            manual_client.get_product_detail.return_value = AliExpressProduct(
                product_id=self.manual.external_product_id, availability_raw=label,
            )
            result = monitor_cavitation_availability(
                client=manual_client, now=now + timedelta(hours=2)
            )
            self.assertEqual(
                (result.unknown, result.review_pending, result.removed_from_storefront), (1, 1, 0)
            )
        self.manual.refresh_from_db()
        self.assertTrue(self.manual.is_active)
        self.assertFalse(self.manual.owner_hidden)

    def test_pending_availability_warning_is_staff_only_and_preserves_offer(self):
        now=timezone.now()
        self.manual.availability_review_since=now-timedelta(hours=7)
        self.manual.save(update_fields=["availability_review_since"])
        self.client.force_login(self.staff)
        dashboard=self.client.get(reverse("owner-panel:dashboard"))
        self.assertEqual(dashboard.status_code, 200)
        self.assertEqual(dashboard.context["manual_review_pending"], 1)
        self.assertEqual(dashboard.context["manual_review_stale"], 1)
        self.assertEqual(dashboard.context["manual_stock_unconfirmed"], 1)
        self.assertContains(dashboard, "Revisão necessária.")
        self.assertEqual(dashboard["Cache-Control"], "private, no-store")
        visitor=Client().get(reverse("storefront:product-family-detail",args=[self.family.slug]))
        self.assertNotContains(visitor, "Revisão necessária.")
        self.assertContains(visitor, f"/go/{self.manual.pk}/")
        self.assertEqual(Client().get(reverse("owner-panel:dashboard")).status_code,302)
        self.manual.refresh_from_db()
        self.assertTrue(self.manual.is_active)

    @patch("apps.catalog.services.cavitation_availability.maintenance_run_lock")
    def test_error_containing_but_not_asserting_removal_never_hides(self, lock):
        lock.return_value = nullcontext()
        client = Mock()
        start = timezone.now()
        client.get_product_detail.side_effect = AliExpressAPIError(
            "AliExpress API error 50: product not found in cache; retry later", code="50"
        )
        for offset in (0, 40):
            report = monitor_cavitation_availability(
                client=client, now=start + timedelta(minutes=offset)
            )
            self.assertEqual((report.unknown, report.removed_from_storefront), (1, 0))
        self.manual.refresh_from_db()
        self.assertTrue(self.manual.is_active)
