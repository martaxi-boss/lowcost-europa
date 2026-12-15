from django.http import HttpResponse, JsonResponse
from django.test import RequestFactory, SimpleTestCase, override_settings

from apps.core.middleware import DocumentSecurityHeadersMiddleware

BASELINE = {
    "Content-Security-Policy": "base-uri 'self'; object-src 'none'; frame-ancestors 'none'",
    "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
}


@override_settings(DOCUMENT_SECURITY_HEADERS=BASELINE)
class DocumentSecurityHeadersTests(SimpleTestCase):
    def setUp(self):
        self.request = RequestFactory().get("/pt/")

    def test_baseline_preserves_existing_private_and_indexing_headers(self):
        response = HttpResponse("<h1>Example</h1>")
        response["Cache-Control"] = "private, no-store"
        response["X-Robots-Tag"] = "noindex, nofollow"
        result = DocumentSecurityHeadersMiddleware(lambda request: response)(self.request)
        self.assertEqual(result["Content-Security-Policy"], BASELINE["Content-Security-Policy"])
        self.assertEqual(result["Permissions-Policy"], BASELINE["Permissions-Policy"])
        self.assertEqual(result["Cache-Control"], "private, no-store")
        self.assertEqual(result["X-Robots-Tag"], "noindex, nofollow")
        self.assertNotIn("default-src", result["Content-Security-Policy"])

    def test_explicit_response_policy_not_overwritten(self):
        response = HttpResponse()
        response["Content-Security-Policy"] = "default-src 'self'"
        result = DocumentSecurityHeadersMiddleware(lambda request: response)(self.request)
        self.assertEqual(result["Content-Security-Policy"], "default-src 'self'")

    def test_non_document_is_unchanged(self):
        response = JsonResponse({"status": "ok"})
        result = DocumentSecurityHeadersMiddleware(lambda request: response)(self.request)
        self.assertNotIn("Content-Security-Policy", result)
        self.assertNotIn("Permissions-Policy", result)

    @override_settings(DOCUMENT_SECURITY_HEADERS={})
    def test_policy_disabled(self):
        result = DocumentSecurityHeadersMiddleware(lambda request: HttpResponse())(self.request)
        self.assertNotIn("Content-Security-Policy", result)
