#!/usr/bin/env python3
"""
session_timeout_tester.py -- Automated session timeout prober.

Sends an authenticated request repeatedly with a growing delay between each
attempt, mirroring the PortSwigger Burp Intruder methodology:

  Intruder -> Null payloads (continue indefinitely)
  Resource Pool -> Increase delay in increments of N seconds

Measures the idle timeout by detecting the first response that indicates
session invalidation (non-2xx status, redirect to login, or body pattern).

Usage
-----
    # Incremental delay (PortSwigger-style): 30s, 60s, 90s, 120s gaps...
    python scripts/session_timeout_tester.py \
        --url https://example.com/api/me \
        --header "Cookie: session=abc123" \
        --delay-start 30 \
        --delay-step 30

    # Fixed interval: probe every 5 minutes
    python scripts/session_timeout_tester.py \
        --url https://example.com/api/me \
        --header "Authorization: Bearer TOKEN" \
        --delay-start 300 \
        --delay-step 0

    # Route through Burp (generates Intruder-compatible traffic in proxy history)
    python scripts/session_timeout_tester.py \
        --url https://example.com/api/me \
        --header "Cookie: session=abc123" \
        --proxy http://127.0.0.1:8080 \
        --no-verify

    # Detect redirect to login page as invalidation signal
    python scripts/session_timeout_tester.py \
        --url https://example.com/api/me \
        --header "Cookie: session=abc123" \
        --login-path /login \
        --output targets/example/maps/session-timeout-2026-04-11.csv

Output
------
Probe   Delay     Elapsed    Time of Day   Status  Final URL                           Result
-----   -----     --------   -----------   ------  ---------                           ------
    0      0s    00:00:00   14:30:00.12     200   https://example.com/api/me          ALIVE
    1     30s    00:00:30   14:30:30.45     200   https://example.com/api/me          ALIVE
    2     90s    00:01:30   14:32:00.78     401   https://example.com/api/me          DEAD (HTTP 401)

Session timeout detected:
  Last alive : probe 1 at 14:30:30  (inactivity gap before probe: 30s)
  First dead : probe 2 at 14:32:00  (cumulative elapsed: 00:01:30)
  Timeout window  : between 30s and 00:01:30 of inactivity
  Severity hint   : PASS -- timeout within acceptable range (15-30 min)
"""

import argparse
import csv
import re
import ssl
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta
from pathlib import Path


# ── HTTP probe ─────────────────────────────────────────────────────────────────

class _NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Stop urllib from following redirects so we can inspect Location headers."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # Returning None causes urllib to raise HTTPError with the 3xx


def _build_opener(proxy: str | None, verify_ssl: bool) -> urllib.request.OpenerDirector:
    handlers: list = [_NoRedirectHandler()]

    if proxy:
        handlers.append(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))

    if not verify_ssl:
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        handlers.append(urllib.request.HTTPSHandler(context=ctx))

    return urllib.request.build_opener(*handlers)


def send_probe(
    opener: urllib.request.OpenerDirector,
    url: str,
    headers: dict,
    request_timeout: int,
) -> dict:
    """Send one HTTP request and return a normalized result dict."""
    req = urllib.request.Request(url, headers=headers)
    ts = datetime.now()

    try:
        with opener.open(req, timeout=request_timeout) as resp:
            body = resp.read(4096).decode("utf-8", errors="replace")
            return {
                "ts": ts,
                "status": resp.status,
                "final_url": resp.url,
                "location": None,
                "body_snippet": body[:300],
                "error": None,
            }
    except urllib.error.HTTPError as exc:
        # HTTPError covers both genuine HTTP errors AND our intercepted redirects
        location = exc.headers.get("Location", "")
        try:
            body = exc.read(2048).decode("utf-8", errors="replace")
        except Exception:
            body = ""
        return {
            "ts": ts,
            "status": exc.code,
            "final_url": url,
            "location": location,
            "body_snippet": body[:300],
            "error": None,
        }
    except Exception as exc:
        return {
            "ts": ts,
            "status": None,
            "final_url": url,
            "location": None,
            "body_snippet": "",
            "error": str(exc),
        }


# ── Invalidation detection ─────────────────────────────────────────────────────

def is_invalidated(
    result: dict,
    invalidation_codes: set,
    login_path: str | None,
    body_regex,
) -> tuple:
    """Return (bool invalidated, str reason)."""
    status = result["status"]
    location = result.get("location") or ""
    body = result.get("body_snippet") or ""
    error = result.get("error")

    if error:
        return True, f"connection error: {error}"

    if status is None:
        return True, "no response received"

    if status in invalidation_codes:
        return True, f"HTTP {status}"

    if 300 <= status < 400:
        if login_path and login_path.lower() in location.lower():
            return True, f"redirect to login ({location})"
        # Any unrecognised redirect is treated as session dead
        return True, f"unexpected redirect -> {location or '(no Location header)'}"

    if body_regex and body_regex.search(body):
        return True, f"body matched '{body_regex.pattern}'"

    return False, ""


# ── Formatting ─────────────────────────────────────────────────────────────────

def fmt_duration(seconds: float) -> str:
    td = timedelta(seconds=int(seconds))
    total = int(td.total_seconds())
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def fmt_delay(seconds: float) -> str:
    """Human-readable delay: 30s, 4.5m, 2.1h."""
    if seconds == 0:
        return "0s"
    elif seconds < 60:
        return f"{seconds:.0f}s"
    elif seconds < 3600:
        return f"{seconds / 60:.1f}m"
    else:
        return f"{seconds / 3600:.1f}h"


def truncate(s: str, n: int) -> str:
    return (s[: n - 3] + "...") if len(s) > n else s


# ── Main ───────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Session timeout prober -- incremental delay (PortSwigger-aligned)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--url", required=True,
        help="Authenticated endpoint to probe (e.g. https://example.com/api/me)",
    )
    parser.add_argument(
        "--header", metavar="KEY:VALUE", action="append", default=[],
        help="HTTP header to include (repeatable). "
             "E.g. --header 'Cookie: session=abc' --header 'X-CSRF-Token: xyz'",
    )
    parser.add_argument(
        "--delay-start", type=float, default=30, metavar="SECONDS",
        help="Delay before the first timed probe in seconds (default: 30). "
             "This is the gap between probe 0 (baseline) and probe 1.",
    )
    parser.add_argument(
        "--delay-step", type=float, default=30, metavar="SECONDS",
        help="Additional seconds added to each subsequent delay (default: 30). "
             "Set to 0 for a fixed interval. "
             "Example with start=30 step=30: gaps are 30s, 60s, 90s, 120s...",
    )
    parser.add_argument(
        "--max-probes", type=int, default=60, metavar="N",
        help="Safety cap on number of probes after the baseline (default: 60)",
    )
    parser.add_argument(
        "--invalidation-codes", type=int, nargs="+", default=[401, 403],
        metavar="CODE",
        help="HTTP status codes that signal session death (default: 401 403)",
    )
    parser.add_argument(
        "--login-path", metavar="PATTERN",
        help="Substring of the redirect Location header that indicates a login page "
             "(e.g. /login, /signin). Any redirect is treated as dead if this is unset.",
    )
    parser.add_argument(
        "--body-pattern", metavar="REGEX",
        help="Regex matched against the response body to detect expiry messages "
             "(e.g. 'session.expired|please.log.in')",
    )
    parser.add_argument(
        "--proxy", metavar="URL",
        help="HTTP/S proxy URL (e.g. http://127.0.0.1:8080 to route through Burp). "
             "All probes appear in Burp proxy history for comparison with Intruder results.",
    )
    parser.add_argument(
        "--no-verify", action="store_true",
        help="Disable SSL certificate verification (required when proxying through Burp)",
    )
    parser.add_argument(
        "--request-timeout", type=int, default=30, metavar="SECONDS",
        help="Per-request network timeout in seconds (default: 30)",
    )
    parser.add_argument(
        "--output", metavar="FILE",
        help="Save a CSV of all probes to this path "
             "(e.g. targets/example/maps/session-timeout-2026-04-11.csv)",
    )
    args = parser.parse_args()

    # ── Parse headers ──────────────────────────────────────────────────────────
    headers = {"User-Agent": "SessionTimeoutTester/1.0"}
    for raw in args.header:
        if ":" not in raw:
            print(f"ERROR: --header must be 'Key: Value', got: {raw!r}", file=sys.stderr)
            sys.exit(1)
        k, _, v = raw.partition(":")
        headers[k.strip()] = v.strip()

    # ── Compile body regex ─────────────────────────────────────────────────────
    body_regex = None
    if args.body_pattern:
        try:
            body_regex = re.compile(args.body_pattern, re.IGNORECASE)
        except re.error as exc:
            print(f"ERROR: Invalid --body-pattern: {exc}", file=sys.stderr)
            sys.exit(1)

    invalidation_codes = set(args.invalidation_codes)
    opener = _build_opener(args.proxy, verify_ssl=not args.no_verify)

    # ── CSV ────────────────────────────────────────────────────────────────────
    csv_file = None
    csv_writer = None
    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        csv_file = open(out_path, "w", newline="", encoding="utf-8")
        csv_writer = csv.writer(csv_file)
        csv_writer.writerow([
            "Probe", "Delay_s", "Cumulative_elapsed_s", "Time_of_Day",
            "HTTP_Status", "Final_URL", "Invalidated", "Reason",
        ])

    # ── Table header ──────────────────────────────────────────────────────────
    W_PROBE, W_DELAY, W_ELAPSED, W_TOD, W_STATUS, W_URL = 5, 8, 9, 12, 6, 44

    def table_row(probe, delay_str, elapsed_str, tod, status_str, url_str, result, note=""):
        note_part = f"  ({note})" if note else ""
        return (
            f"{probe:>{W_PROBE}}  "
            f"{delay_str:>{W_DELAY}}  "
            f"{elapsed_str:>{W_ELAPSED}}  "
            f"{tod:<{W_TOD}}  "
            f"{status_str:>{W_STATUS}}  "
            f"{url_str:<{W_URL}}  "
            f"{result}{note_part}"
        )

    header_line = table_row(
        "Probe", "Delay", "Elapsed", "Time of Day", "Status", "Final URL", "Result",
    )
    separator = "-" * len(header_line)

    print(f"\nTarget  : {args.url}")
    print(f"Headers : {', '.join(f'{k}' for k in headers if k != 'User-Agent')}")
    mode_desc = (
        f"delay-start={fmt_delay(args.delay_start)}, "
        f"delay-step={fmt_delay(args.delay_step)} "
        f"({'fixed interval' if args.delay_step == 0 else 'incremental, PortSwigger-style'})"
    )
    print(f"Mode    : {mode_desc}")
    print(f"Dead if : HTTP {sorted(invalidation_codes)}"
          + (f" | redirect contains '{args.login_path}'" if args.login_path else "")
          + (f" | body matches '{args.body_pattern}'" if args.body_pattern else ""))
    if args.proxy:
        print(f"Proxy   : {args.proxy}  (probes visible in Burp history)")
    print()
    print(header_line)
    print(separator)

    # ── Probe loop ─────────────────────────────────────────────────────────────
    start_time = time.monotonic()
    last_alive = None
    first_dead = None
    total_probes = 0

    for i in range(args.max_probes + 1):  # i=0 is the immediate baseline
        delay_this = 0.0 if i == 0 else (args.delay_start + args.delay_step * (i - 1))

        if delay_this > 0:
            print(
                f"  {'':>{W_PROBE}}  waiting {fmt_delay(delay_this)} ...",
                flush=True,
            )
            time.sleep(delay_this)

        elapsed = time.monotonic() - start_time
        result = send_probe(opener, args.url, headers, args.request_timeout)
        total_probes += 1

        dead, reason = is_invalidated(result, invalidation_codes, args.login_path, body_regex)
        label = "DEAD" if dead else "ALIVE"
        status_str = str(result["status"]) if result["status"] is not None else "ERR"
        tod_str = result["ts"].strftime("%H:%M:%S.%f")[:12]
        url_short = truncate(result["final_url"] or args.url, W_URL)

        print(
            table_row(i, fmt_delay(delay_this), fmt_duration(elapsed),
                      tod_str, status_str, url_short, label, reason),
            flush=True,
        )

        entry = {
            "probe": i,
            "delay_s": delay_this,
            "elapsed_s": round(elapsed, 1),
            "tod": result["ts"].isoformat(),
            "status": result["status"],
            "final_url": result["final_url"] or args.url,
            "dead": dead,
            "reason": reason,
        }

        if csv_writer:
            csv_writer.writerow([
                i, delay_this, round(elapsed, 1),
                result["ts"].strftime("%H:%M:%S.%f"),
                result["status"], result["final_url"] or args.url,
                dead, reason,
            ])
            csv_file.flush()

        if dead:
            first_dead = entry
            break
        else:
            last_alive = entry

    # ── Summary ────────────────────────────────────────────────────────────────
    print()
    print("=" * len(separator))
    print()

    if first_dead is None:
        last_elapsed = last_alive["elapsed_s"] if last_alive else 0
        print(f"[NO TIMEOUT DETECTED] Session remained alive across all {total_probes - 1} timed probes.")
        print(f"Total test duration : {fmt_duration(last_elapsed)}")
        print(f"FINDING             : Session may have no idle timeout -> MEDIUM severity")
        print()
        print("Next steps:")
        print("  - Extend --max-probes or --delay-start for a longer test")
        print("  - Check for absolute timeout (session age limit) separately")
        print("  - Escalate to Burp Intruder for a sustained overnight run")

    elif last_alive is None:
        print("[BASELINE FAILED] Session was already invalid on probe 0.")
        print("Ensure the session token is valid before running this tool.")
        print("Tip: capture a fresh token from Burp proxy history and retry.")

    else:
        gap_lo = last_alive["delay_s"]           # inactivity gap before last alive probe
        gap_hi = first_dead["elapsed_s"]          # cumulative time at first dead probe
        elapsed_lo = last_alive["elapsed_s"]

        print(f"Session timeout detected:")
        print(f"  Last alive  : probe {last_alive['probe']:>3}  "
              f"at {last_alive['tod'][:19]}  "
              f"(gap before this probe: {fmt_delay(gap_lo)})")
        print(f"  First dead  : probe {first_dead['probe']:>3}  "
              f"at {first_dead['tod'][:19]}  "
              f"(cumulative elapsed: {fmt_duration(gap_hi)})")
        print(f"  Reason      : {first_dead['reason']}")
        print()
        print(f"  Timeout window  : inactivity between {fmt_delay(gap_lo)} and {fmt_duration(gap_hi)}")
        print()

        # Severity assessment
        timeout_min = elapsed_lo / 60
        if timeout_min > 480:
            verdict = "MEDIUM -- idle timeout > 8 hours (excessive for most apps)"
        elif timeout_min > 30:
            verdict = "LOW/INFO -- timeout is long; compare against application policy"
        elif timeout_min >= 15:
            verdict = "PASS -- timeout within standard range (15-30 min)"
        else:
            verdict = "PASS -- aggressive timeout (< 15 min)"

        print(f"  Severity hint   : {verdict}")
        print()
        print("Evidence for report:")
        print(f"  Last 200 at : {last_alive['tod'][:19]}")
        print(f"  First dead  : {first_dead['tod'][:19]}  [{first_dead['reason']}]")
        print(f"  Measured window: {fmt_delay(gap_lo)} -- {fmt_duration(gap_hi)}")

    print()
    print("=" * len(separator))

    if args.output and csv_file:
        csv_file.close()
        print(f"\nCSV saved: {args.output}")


if __name__ == "__main__":
    main()
