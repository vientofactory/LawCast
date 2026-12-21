#!/usr/bin/env bash
# Apply only the authenticated origin configuration, with private diagnostics and rollback.
set -euo pipefail
[[ $# -eq 0 && "$(id -u)" = 0 ]] || exit 2
source_dir="$(cd -- "$(dirname -- "$0")" && pwd)"
config_dir=/etc/lawcast-origin
caddy=/usr/local/bin/lawcast-origin-caddy
backup_root=/var/backups/lawcast-origin
config="$config_dir/Caddyfile"
environment="$config_dir/service.env"
[[ -f "$config" && ! -L "$config" && -f "$environment" && ! -L "$environment" ]]
systemctl is-active --quiet lawcast-origin.service
if cmp -s "$source_dir/Caddyfile" "$config"; then
  echo 'Authenticated origin configuration unchanged'
  exit 0
fi
[[ "$(stat -c '%u:%a' "$environment")" = 0:600 ]]
set -a
# This root-owned environment is the existing service's credential source.
. "$environment"
set +a
python3 "$source_dir/check-env.py"
[[ "$("$caddy" version | awk '{print $1}')" = v2.11.9 ]]
install -d -m 700 "$backup_root"
backup="$(mktemp -d "$backup_root/reload.XXXXXX")"
cp -p "$config" "$backup/Caddyfile.original"
install -m 644 "$source_dir/Caddyfile" "$backup/Caddyfile.candidate"
applied=0
verified=0
finish() {
  result=$?
  trap - EXIT
  if [[ "$applied" = 1 && "$verified" = 0 ]]; then
    cp -p "$backup/Caddyfile.original" "$config_dir/Caddyfile.rollback"
    mv -f "$config_dir/Caddyfile.rollback" "$config"
    if ! "$caddy" reload --address unix//run/lawcast-origin/admin.sock --config "$config" --adapter caddyfile > "$backup/rollback.log" 2>&1; then
      echo 'Authenticated origin rollback reload failed; preserved root-only diagnostics' >&2
    fi
  fi
  if [[ "$result" -ne 0 ]]; then
    echo 'Authenticated origin update failed; original configuration preserved and private diagnostics retained' >&2
  fi
  exit "$result"
}
trap finish EXIT
"$caddy" validate --config "$backup/Caddyfile.candidate" --adapter caddyfile > "$backup/validate.log" 2>&1
install -m 644 "$backup/Caddyfile.candidate" "$config_dir/Caddyfile.next"
mv -f "$config_dir/Caddyfile.next" "$config"
applied=1
"$caddy" reload --address unix//run/lawcast-origin/admin.sock --config "$config" --adapter caddyfile > "$backup/reload.log" 2>&1
request() {
  # Credentials travel only through stdin, never command arguments or output.
  printf 'header = "X-Lawcast-Service-Token: %s"\n' "$LAWCAST_API_SERVICE_TOKEN" | \
    curl --config - --fail --silent --show-error --connect-timeout 5 --max-time 15 --max-filesize 8388608 \
      --resolve lawcast-origin.viento.me:443:127.0.0.1 -D "$backup/$2.headers" -o "$backup/$2.body" \
      "https://lawcast-origin.viento.me$1" 2> "$backup/$2.request.log"
}
request '/api/notices/archive?page=1&limit=1&sortOrder=desc' archive
grep -iq '^cache-control:.*no-store' "$backup/archive.headers"
number="$(python3 - "$backup/archive.body" <<'PY'
import json,sys
body=json.load(open(sys.argv[1]));assert body['success'] is True
num=body['data']['items'][0]['num'];assert isinstance(num,int) and 0<num<=9007199254740991
print(num)
PY
)"
request "/api/notices/$number/og.png" image
python3 - "$backup" <<'PY'
from pathlib import Path
import struct,sys
root=Path(sys.argv[1]);headers=(root/'image.headers').read_text().lower().splitlines()
assert headers[0].split()[1]=='200'
assert [h.split(':',1)[1].strip() for h in headers if h.startswith('cache-control:')]==['public, max-age=300']
assert any(h.startswith('content-type: image/png') for h in headers)
body=(root/'image.body').read_bytes();assert body[:8]==b'\x89PNG\r\n\x1a\n'
assert struct.unpack('>II',body[16:24])==(1200,630)
PY
status="$(curl --silent --show-error --connect-timeout 5 --max-time 10 --resolve lawcast-origin.viento.me:443:127.0.0.1 \
  -D "$backup/unauthorized.headers" -o "$backup/unauthorized.body" -w '%{http_code}' \
  https://lawcast-origin.viento.me/api/notices/1/og.png 2> "$backup/unauthorized.request.log")"
[[ "$status" = 403 ]]
grep -iq '^cache-control:.*no-store' "$backup/unauthorized.headers"
verified=1
echo 'Authenticated origin verified: public PNG cache policy, private API no-store, unauthorized 403; other services unchanged'
