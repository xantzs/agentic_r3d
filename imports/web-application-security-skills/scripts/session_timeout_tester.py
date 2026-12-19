#!/usr/bin/env python3
"""Bounded session-idle timeout checker for explicitly authorized test accounts.

Example:
  SESSION_COOKIE='session=<test-session>' python scripts/session_timeout_tester.py \
    --url https://app.example.test/api/me --header-env SESSION_COOKIE \
    --delay-start 60 --delay-step 60 --max-probes 5

The tool never disables TLS certificate validation. Use only a dedicated test
account and an endpoint whose repeated GET requests are safe.
"""
import argparse
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from urllib.parse import urlparse


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def main() -> int:
    p = argparse.ArgumentParser(description="Bounded session timeout checker")
    p.add_argument("--url", required=True, help="Safe authenticated GET endpoint")
    p.add_argument("--header", action="append", default=[], metavar="KEY:VALUE",
                   help="Header value; avoid shell history and never log secrets")
    p.add_argument("--header-env", action="append", default=[], metavar="ENV_NAME",
                   help="Read a complete KEY:VALUE header from an environment variable")
    p.add_argument("--delay-start", type=float, default=60)
    p.add_argument("--delay-step", type=float, default=60)
    p.add_argument("--max-probes", type=int, default=5)
    p.add_argument("--request-timeout", type=int, default=15)
    p.add_argument("--login-path", default="")
    p.add_argument("--body-pattern", default="")
    p.add_argument("--invalidation-codes", type=int, nargs="+", default=[401, 403])
    args = p.parse_args()

    parsed = urlparse(args.url)
    if parsed.scheme != "https" or not parsed.hostname:
        p.error("Use an HTTPS URL with a valid hostname.")
    if not (1 <= args.max_probes <= 10):
        p.error("--max-probes must be between 1 and 10.")
    if not (1 <= args.request_timeout <= 30):
        p.error("--request-timeout must be between 1 and 30 seconds.")
    if not (10 <= args.delay_start <= 3600 and 0 <= args.delay_step <= 3600):
        p.error("Delays must be bounded: start 10..3600s, step 0..3600s.")

    headers = {}
    for item in args.header:
        if ":" not in item:
            p.error("--header must be KEY:VALUE")
        key, value = item.split(":", 1)
        headers[key.strip()] = value.strip()
    for env_name in args.header_env:
        value = os.environ.get(env_name)
        if not value or ":" not in value:
            p.error(f"Environment variable {env_name} must contain KEY:VALUE")
        key, val = value.split(":", 1)
        headers[key.strip()] = val.strip()

    opener = urllib.request.build_opener(NoRedirect())
    invalid_codes = set(args.invalidation_codes)
    body_rx = re.compile(args.body_pattern, re.I) if args.body_pattern else None

    def probe():
        req = urllib.request.Request(args.url, headers=headers, method="GET")
        timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
        try:
            with opener.open(req, timeout=args.request_timeout) as response:
                status = response.status
                location = response.headers.get("Location", "")
                body = response.read(1024).decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            status = exc.code
            location = exc.headers.get("Location", "")
            body = exc.read(1024).decode("utf-8", "replace")
        except Exception as exc:
            return timestamp, None, "", "", f"transport error: {type(exc).__name__}"
        return timestamp, status, location, body, ""

    print("Probe | UTC timestamp | HTTP | Result")
    for index in range(args.max_probes + 1):
        if index:
            delay = args.delay_start + (index - 1) * args.delay_step
            print(f"Waiting {delay:.0f}s before next bounded probe...", flush=True)
            time.sleep(delay)
        ts, status, location, body, error = probe()
        if error:
            result = f"INCONCLUSIVE ({error})"
        elif status in invalid_codes:
            result = f"SESSION INVALIDATED (HTTP {status})"
        elif 300 <= status < 400 and (
            not args.login_path or args.login_path.lower() in location.lower()
        ):
            result = f"REDIRECT (HTTP {status})"
        elif body_rx and body_rx.search(body):
            result = "SESSION EXPIRY PATTERN DETECTED"
        else:
            result = "SESSION RESPONDED"
        print(f"{index} | {ts} | {status if status is not None else '-'} | {result}")
        if error or status in invalid_codes or (status is not None and 300 <= status < 400) or (body_rx and body_rx.search(body)):
            break
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
