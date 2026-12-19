#!/usr/bin/env bash
# Launch a persistent Chrome profile through a local Burp proxy.
# Configure CHROME_BIN, CHROME_PROXIED_PROFILE_DIR, CHROME_REMOTE_DEBUG_PORT,
# and BURP_PROXY for your environment. Use only on authorized test systems.
set -euo pipefail
CHROME_BIN="${CHROME_BIN:-/c/Program Files/Google/Chrome/Application/chrome.exe}"
PROFILE_DIR="${CHROME_PROXIED_PROFILE_DIR:-$HOME/.chrome-profiles/burp-proxied}"
DEBUG_PORT="${CHROME_REMOTE_DEBUG_PORT:-9222}"
BURP_PROXY="${BURP_PROXY:-http://127.0.0.1:8080}"
if [ ! -f "$CHROME_BIN" ]; then
  echo "Chrome not found: $CHROME_BIN" >&2
  echo "Set CHROME_BIN to your Chrome executable." >&2
  exit 1
fi
mkdir -p "$PROFILE_DIR"
echo "Profile: $PROFILE_DIR"
echo "Remote debugging: 127.0.0.1:$DEBUG_PORT"
echo "Proxy: $BURP_PROXY"
echo "Install browser extensions manually in this persistent profile if required."
"$CHROME_BIN" --remote-debugging-port="$DEBUG_PORT" --user-data-dir="$PROFILE_DIR" --proxy-server="$BURP_PROXY" --no-first-run --no-default-browser-check &
echo "Chrome launched (PID $!). Attach your approved browser tooling to 127.0.0.1:$DEBUG_PORT."
