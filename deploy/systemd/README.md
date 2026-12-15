# Owner-only catalogue policy (five manual categories)

As of 12 November 2026, **legacy weekly discovery and legacy automatic catalogue maintenance must remain disabled** on production. Their unit definitions are retained solely as historical files for rollback/tests; they are not authorized to run, generate affiliate links, or add offers. The only supported automatic catalogue job is `lowcost-europa-cavitation-availability.timer`, which checks all five manual categories every 20 minutes, up to 10 distinct offers per batched product-detail request, with at most one additional single-ID probe when an ID is absent, using the AliExpress product-detail API without ever generating links. Definitive deletion/nonexistence hides the product at first evidence; other explicit unavailability requires two checks at least 20 minutes apart. UNKNOWN, 429 and transport errors never hide an offer. The monitor enforces at least 10 seconds between API requests and retains the shared operation lock, retry limits and error reporting; the schedule and batching reduce routine calls from up to 1,440/day to 72/day (plus bounded probes and retries). An omitted ID in a multi-product response is UNKNOWN, not proof of removal. Click and order reports, backups and SEO timers are independent.

## Historical catalogue maintenance policy

Implementation reference, not a live host-health certificate. Current infrastructure/authorization is recorded in PROJECT_STATE.md. Historical backup units/scripts below do not authorize reinstalling or enabling an old backup policy.

`lowcost-europa-catalog-maintenance.timer` runs catalog availability maintenance hourly after an initial 15 minute boot delay. The timer is persistent.

`lowcost-europa-catalog-maintenance.service` runs:

```text
/srv/projects/lowcost-europa/.venv/bin/python manage.py maintain_catalog_offers --batch-size 10
```

This means **up to 10 eligible Offers per hourly execution**, not a guarantee that 10 Offers are always checked. A run may have fewer eligible Offers or stop early when the existing AliExpress rate-limit breaker aborts the batch.

Maintenance remains single-concurrency and keeps the existing AliExpress cadence/operation locking, retry/backoff/jitter, `Retry-After`, HTTP 429 breaker/accounting, HTTP 5xx handling and transport-error handling.

Only factual unavailability deactivates an Offer. Transient failures do not deactivate it and are recorded as `UNKNOWN`. Normal maintenance selects only active Offers, so inactive Offers are never auto-reactivated.

## Shared AliExpress runtime state

AliExpress operation locking and cadence use `/run/lowcost-europa/aliexpress.lock` and `/run/lowcost-europa/aliexpress.last-start`. The directory is defined by `deploy/tmpfiles.d/lowcost-europa.conf` as `0750`, owned by `le001_1789265592:le001_1789265592`.

Deployment must install the versioned tmpfiles rule under the system tmpfiles configuration and run the normal `systemd-tmpfiles --create` provisioning step **before** starting/restarting application or maintenance processes that may instantiate `AliExpressClient`. The client deliberately does not create the parent directory itself.

`PrivateTmp=true` remains enabled on both `lowcost-europa.service` and `lowcost-europa-catalog-maintenance.service`. `/run/lowcost-europa` is outside those private `/tmp` namespaces, so Django, hourly maintenance and direct management commands share the same lock/cadence inodes. State files remain `0600` through `_secure_state_open()`.

## Offsite backup and disaster recovery

The existing local PostgreSQL timer remains unchanged at 03:15 UTC. The versioned offsite timer runs at 03:45 UTC and invokes `/usr/local/sbin/lowcost-europa-offsite-backup`.

The offsite script is root-only at runtime because it must read `/etc/lowcost-europa/r2.env`, `/etc/lowcost-europa/restic-password` and the application environment. It validates the two Restic bootstrap secret files as regular, non-symlink files owned by `root:root` with mode `0600`.

Before any upload, the newest local PostgreSQL dump must be non-empty, have a valid SHA256 sidecar and be no older than 6 hours. A dedicated `/run/lock/lowcost-europa-restic.lock` prevents concurrent Restic operations.

The offsite snapshot contains the local daily backup directory and `/etc/lowcost-europa/lowcost-europa.env`. It deliberately excludes `r2.env` and `restic-password` to avoid circular recovery dependencies. After each successful backup and repository validation, Restic retention keeps 7 daily, 4 weekly and 3 monthly snapshots for the matching Lowcost Europa tag scope, then prunes unused data. Only after backup, validation, retention and prune all succeed is `/var/lib/lowcost-europa/offsite-backup.last-success` atomically replaced.

A daily health timer runs at 05:15 UTC and requires both a <=36h success marker and a <=36h matching offsite snapshot before running `restic check`. The restore drill is manual: it restores files into a temporary root-only directory, creates a uniquely named PostgreSQL temporary database, performs a real `pg_restore`, validates migrations/core catalog readability, drops only that temporary database and removes the temporary directory.

Runtime installation/enabling of these new units is performed only after the corresponding implementation has been audited and merged.

## Private local referrer aggregation

The owner-approved hourly local timer refreshes the existing private JSON report independently of GitHub-hosted schedule delays. It reads only the existing dedicated Nginx log, uses the existing deployment lock, writes a verified staged report atomically, and never invokes the merchant or analytics providers. The app account retains read access only to the same sanitized report. Root is needed to read the dedicated rotated Nginx log; the unit has a read-only system, restricted writable paths and no network. GitHub Actions remains the deployment and independent public canary mechanism. Validate real systemd runs and report freshness, not just installation. Never publish private metrics in workflow logs.
