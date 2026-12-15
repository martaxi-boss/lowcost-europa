# Operational reliability and compatible browser security baseline

Evidence on 15 December 2026: the latest public audit found HTTP 200 on the full
23-URL sitemap; the public HTML was missing CSP and Permissions-Policy.
The scheduled private referrer workflow reported successes on 13, 14 and
15 December but not every intended hour. A successful aggregation does not
prove all intervening runs or current search traffic.

This change prepares a local hourly systemd timer with the existing
private aggregate, lock and file permissions, without external APIs or
public visitor data. The owner panel distinguishes partial current-window
log retention from unknown legacy evidence. A positive retention marker
is not a guarantee of uninterrupted logs.

Production HTML gains a minimal CSP (base-uri, object-src, frame-ancestors)
and a Permissions-Policy for camera, microphone and browser geolocation.
There is no default-src, script-src or style-src restriction in this
baseline. IP-country language routing is server-side, not browser
geolocation. Validate browser navigation, images, search, login and links
before tightening additional directives. Security headers are not ranking
factors. No SEO text, catalogue, affiliate route, price, provider cooldown,
sitemap or database migration is modified. Deployment requires the exact
protected-main checks and consumer rollback. Confirm actual timer execution
and fresh private metrics after activation.
