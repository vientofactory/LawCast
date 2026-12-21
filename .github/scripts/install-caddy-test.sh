#!/usr/bin/env bash
set -euo pipefail
: "${RUNNER_TEMP:?RUNNER_TEMP must identify the test temporary directory}"
case "$RUNNER_TEMP" in /*) ;; *) exit 2 ;; esac
[[ "$RUNNER_TEMP" != *$'\n'* ]] || exit 2
case "$(uname -s)/$(uname -m)" in
  Linux/x86_64) platform=linux_amd64 ;;
  Darwin/arm64) platform=mac_arm64 ;;
  *) echo 'Unsupported origin test runtime platform' >&2; exit 2 ;;
esac
version=2.11.9
name="caddy_${version}_${platform}.tar.gz"
directory="$RUNNER_TEMP/lawcast-caddy-test"
mkdir -p "$directory"
base="https://github.com/caddyserver/caddy/releases/download/v$version"
curl --fail --location --silent --show-error --connect-timeout 15 --max-time 600 --retry 2 "$base/$name" -o "$directory/$name"
curl --fail --location --silent --show-error --connect-timeout 15 --max-time 600 --retry 2 "$base/caddy_${version}_checksums.txt" -o "$directory/checksums.txt"
python3 - "$directory" "$name" <<'PY'
from pathlib import Path
import hashlib,sys
root=Path(sys.argv[1]);name=sys.argv[2]
rows=[line.split() for line in (root/'checksums.txt').read_text().splitlines() if line.split() and line.split()[-1].lstrip('*')==name]
assert len(rows)==1 and len(rows[0][0])==128
assert hashlib.sha512((root/name).read_bytes()).hexdigest()==rows[0][0].lower()
PY
tar -xzf "$directory/$name" -C "$directory" caddy
chmod 755 "$directory/caddy"
test "$("$directory/caddy" version | awk '{print $1}')" = "v$version"
if [[ -n "${GITHUB_ENV:-}" ]]; then
  printf 'LAWCAST_TEST_CADDY=%s/caddy\n' "$directory" >> "$GITHUB_ENV"
fi
printf '%s/caddy\n' "$directory"
