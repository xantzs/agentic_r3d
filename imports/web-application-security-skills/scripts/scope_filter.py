#!/usr/bin/env python3
"""Filter URLs against include/exclude regex patterns in an engagement scope.md.

Usage:
  python scripts/scope_filter.py scope.md --test https://app.example.test/api
  python scripts/scope_filter.py scope.md --file urls.txt --json
  cat urls.txt | python scripts/scope_filter.py scope.md --stdin
"""
import argparse
import json
import re
import sys
from pathlib import Path


class ScopeFilter:
    """Fail-closed URL scope matcher: include must match, exclude must not."""

    def __init__(self, include_patterns: list[str], exclude_patterns: list[str]):
        self.include_regexes = []
        self.exclude_regexes = []
        for pattern in include_patterns:
            try:
                self.include_regexes.append(re.compile(pattern.strip()))
            except re.error as exc:
                raise ValueError(f"Invalid include regex {pattern!r}: {exc}") from exc
        for pattern in exclude_patterns:
            try:
                self.exclude_regexes.append(re.compile(pattern.strip()))
            except re.error as exc:
                raise ValueError(f"Invalid exclude regex {pattern!r}: {exc}") from exc

    def is_in_scope(self, url: str) -> bool:
        if not self.include_regexes:
            return False
        if not any(rx.search(url) for rx in self.include_regexes):
            return False
        return not any(rx.search(url) for rx in self.exclude_regexes)

    def filter_urls(self, urls: list[str]) -> list[str]:
        return [url for url in urls if self.is_in_scope(url)]

    def summary(self) -> str:
        lines = [f"Include patterns ({len(self.include_regexes)}):"]
        lines.extend(f"  + {rx.pattern}" for rx in self.include_regexes)
        lines.append(f"Exclude patterns ({len(self.exclude_regexes)}):")
        lines.extend(f"  - {rx.pattern}" for rx in self.exclude_regexes)
        return "\n".join(lines)

    @classmethod
    def from_scope_file(cls, filepath: str) -> "ScopeFilter":
        content = Path(filepath).read_text(encoding="utf-8")
        include, exclude = [], []
        section = None
        in_code = False
        for line in content.splitlines():
            stripped = line.strip()
            lower = stripped.lower()
            if "### include" in lower and "pattern" in lower:
                section = "include"
                continue
            if "### exclude" in lower and "pattern" in lower:
                section = "exclude"
                continue
            if stripped.startswith(("### ", "## ")) and not in_code:
                section = None
                continue
            if stripped.startswith("```"):
                in_code = not in_code
                continue
            if in_code and section and stripped:
                (include if section == "include" else exclude).append(stripped)
        return cls(include, exclude)


def main() -> int:
    parser = argparse.ArgumentParser(description="Filter URLs against scope.md regex rules")
    parser.add_argument("scope_file")
    parser.add_argument("--test", metavar="URL")
    parser.add_argument("--file", metavar="FILE")
    parser.add_argument("--stdin", action="store_true")
    parser.add_argument("--summary", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        scope = ScopeFilter.from_scope_file(args.scope_file)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if args.summary:
        print(scope.summary())
        return 0
    if args.test:
        result = {"url": args.test, "in_scope": scope.is_in_scope(args.test)}
        if args.json:
            print(json.dumps(result))
        else:
            print(f"{'IN SCOPE' if result['in_scope'] else 'OUT OF SCOPE'}: {args.test}")
        return 0
    if args.file:
        urls = Path(args.file).read_text(encoding="utf-8").splitlines()
    elif args.stdin:
        urls = sys.stdin.read().splitlines()
    else:
        parser.print_help()
        return 0
    filtered = scope.filter_urls(urls)
    if args.json:
        print(json.dumps({"total": len(urls), "in_scope": len(filtered),
                          "out_of_scope": len(urls) - len(filtered), "urls": filtered}, indent=2))
    else:
        print("\n".join(filtered))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
