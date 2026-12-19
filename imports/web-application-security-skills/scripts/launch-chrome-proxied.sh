#!/usr/bin/env bash
# Launch Chrome with an explicit local proxy for an authorized test environment.
# Unlike insecure variants, this script does not disable certificate validation.
set -euo pipefail

CHROME_BIN="${CHROME_BIN:-}"
PROFILE_DIR="${CHROME_PROFILE_DIR:-$HOME/.chrome-profiles/authorized-proxy}"
DEBUG_PORT="${CHROME_REMOTE_DEBUG_PORT:-9222}"
BURP_PROXY="${BURP_PROXY:-http://127.0.0.1:8080}"

if [[ -z "$CHROME_BIN" || ! -x "$CHROME_BIN" ]]; then
  echo "Set CHROME_BIN to the Chrome executable path." >&2
  exit 1
fi
if [[ ! "$DEBUG_PORT" =~ ^[0-9]{1,5}$ ]] || (( DEBUG_PORT < 1024 || DEBUG_PORT > 65535 )); then
  echo "Invalid remote debugging port." >&2
  exit 2
fi
mkdir -p "$PROFILE_DIR"
echo "Profile: $PROFILE_DIR"
echo "Proxy: $BURP_PROXY"
echo "CDP endpoint: http://127.0.0.1:$DEBUG_PORT"
echo "Keep remote debugging bound to localhost; do not expose it to untrusted networks."
exec "$CHROME_BIN" \
  --remote-debugging-address=127.0.0.1 \
  --remote-debugging-port="$DEBUG_PORT" \
  --user-data-dir="$PROFILE_DIR" \
  --proxy-server="$BURP_PROXY" \
  --no-first-run \
  --no-default-browser-check
