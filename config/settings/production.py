from .base import *  # noqa: F403
from .base import env_bool, env_int, env_list

DEBUG = False

# A published offer must have an actual recent positive EUR price observation.
# This guard does not claim stock, EU warehouse or five-day delivery certainty.
PUBLIC_RECENT_PRICE_REQUIRED = env_bool("DJANGO_PUBLIC_RECENT_PRICE_REQUIRED", True)

SECURE_SSL_REDIRECT = env_bool("DJANGO_SECURE_SSL_REDIRECT", True)
SESSION_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True
CSRF_COOKIE_SECURE = True
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
CSRF_TRUSTED_ORIGINS = env_list("DJANGO_CSRF_TRUSTED_ORIGINS")

# Start with a short, reversible HSTS lifetime; do not preload or include subdomains.
# The deployment environment may explicitly override this value.
SECURE_HSTS_SECONDS = env_int("DJANGO_SECURE_HSTS_SECONDS", 3600)
SECURE_HSTS_INCLUDE_SUBDOMAINS = env_bool("DJANGO_SECURE_HSTS_INCLUDE_SUBDOMAINS", False)
SECURE_HSTS_PRELOAD = env_bool("DJANGO_SECURE_HSTS_PRELOAD", False)

SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = "DENY"

# Compatible baseline, not a full script policy. Do not restrict scripts, styles,
# product images, API calls or external affiliate navigation without browser QA.
DOCUMENT_SECURITY_HEADERS = {
    "Content-Security-Policy": "base-uri 'self'; object-src 'none'; frame-ancestors 'none'",
    "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
}
