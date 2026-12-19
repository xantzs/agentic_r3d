#!/usr/bin/env bash
# launch-chrome-proxied.sh — Launch a persistent, Burp-proxied Chrome instance with
# remote debugging enabled, so chrome-devtools-mcp can attach to it via --browserUrl
# instead of spawning its own ephemeral, extension-less profile.
#
# Use this (instead of letting chrome-devtools-mcp launch its own browser) whenever you
# need a Chrome Web Store extension loaded — e.g. "Login Recorder for Burp Suite" — since
# Web Store extensions only persist in a real, stable user-data-dir profile and can only
# be installed through Chrome's own UI (no CLI/CDP automation can do that install step).
#
# Usage: ./scripts/launch-chrome-proxied.sh
#
# First-time setup: after running this once, open chrome://extensions or the Chrome Web
# Store inside the window it opens and install the extension manually. It will persist in
# this profile directory on every subsequent run.

set -euo pipefail

CHROME_BIN="/c/Program Files/Google/Chrome/Application/chrome.exe"
PROFILE_DIR="${CHROME_PROXIED_PROFILE_DIR:-$HOME/.chrome-profiles/burp-proxied}"
DEBUG_PORT="${CHROME_REMOTE_DEBUG_PORT:-9222}"
BURP_PROXY="${BURP_PROXY:-http://127.0.0.1:8080}"

if [ ! -f "$CHROME_BIN" ]; then
    echo "Error: Chrome not found at: $CHROME_BIN"
    echo "Set CHROME_BIN in this script to your Chrome install path."
    exit 1
fi

mkdir -p "$PROFILE_DIR"

echo "Launching Chrome:"
echo "  Profile:         $PROFILE_DIR (persistent — extensions installed here survive restarts)"
echo "  Remote debugging: 127.0.0.1:${DEBUG_PORT}"
echo "  Proxy:           $BURP_PROXY (all traffic lands in Burp proxy history)"
echo
echo "First run only: install the Login Recorder for Burp Suite extension from the Chrome"
echo "Web Store in the window that opens — it will persist in this profile from then on."

"$CHROME_BIN" \
    --remote-debugging-port="$DEBUG_PORT" \
    --user-data-dir="$PROFILE_DIR" \
    --proxy-server="$BURP_PROXY" \
    --ignore-certificate-errors \
    --no-first-run \
    --no-default-browser-check &

echo
echo "Chrome launched (PID $!). Once it's up, chrome-devtools-mcp will attach via:"
echo "  --browserUrl=http://127.0.0.1:${DEBUG_PORT}"
