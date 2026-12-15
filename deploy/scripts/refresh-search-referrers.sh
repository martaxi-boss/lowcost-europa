#!/usr/bin/env bash
# Private aggregation only; no provider call, database change or public output.
set -Eeuo pipefail
umask 077
export PYTHONDONTWRITEBYTECODE=1
ROOT=/srv/projects/lowcost-europa
METRICS="$ROOT/.local-metrics"
REPORT="$METRICS/search-referrers.json"
LOCK="$ROOT/private/ops/ptes-deploy.lock"
LOG=/var/log/nginx/lowcost-europa.access.log
APPUSER=le001_1789265592

test "$(realpath "$ROOT")" = "$ROOT"
test -d "$ROOT/.git"
test "$(realpath "$METRICS")" = "$METRICS"
test -d "$METRICS" && test ! -L "$METRICS"
test "$(realpath "$ROOT/private/ops")" = "$ROOT/private/ops"
test ! -L "$LOCK" && test ! -L "$REPORT"
test -s "$LOG" && test ! -L "$LOG"
test "$(systemctl show lowcost-europa.service -p User --value)" = "$APPUSER"
exec 9>"$LOCK"
flock -w 120 9
systemctl is-active --quiet lowcost-europa.service
cd "$ROOT"
# A failed or interrupted refresh preserves the existing private report.
TEMP="$(mktemp "$METRICS/.referrer-stage.XXXXXXXX")"
trap 'rm -f -- "$TEMP"' EXIT
python3 -m apps.catalog.services.search_referral_metrics --log-dir /var/log/nginx --output "$TEMP" >/dev/null
python3 - "$TEMP" <<'PY'
from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys
from apps.catalog.services.search_referral_metrics import read_private_report
now = datetime.now(timezone.utc)
report = read_private_report(Path(sys.argv[1]), now=now)
assert report is not None
assert timedelta(0) <= now - report["checked_at"] <= timedelta(minutes=5)
PY
test -f "$TEMP" && test ! -L "$TEMP"
chmod 600 "$TEMP"
chown --no-dereference "$APPUSER:$APPUSER" "$TEMP"
mv -T -- "$TEMP" "$REPORT"
echo LOWCOST_PRIVATE_REFERRER_REFRESH=PASS
