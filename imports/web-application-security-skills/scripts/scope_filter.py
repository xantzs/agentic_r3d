#!/usr/bin/env python3
"""
scope_filter.py — Parse scope.md and filter URLs against regex include/exclude rules.

Usage as a library (from the skill scripts):
    from scope_filter import ScopeFilter
    sf = ScopeFilter.from_scope_file("targets/example-target/scope.md")
    sf.is_in_scope("https://api.example-corp.com/users/123")  # True
    sf.is_in_scope("https://status.example-corp.com/health")  # False
    filtered = sf.filter_urls(list_of_urls)  # returns only in-scope URLs

Usage from CLI:
    python scripts/scope_filter.py targets/example-target/scope.md --test "https://api.example-corp.com/users"
    python scripts/scope_filter.py targets/example-target/scope.md --file urls.txt
    echo "https://example-corp.com/login" | python scripts/scope_filter.py targets/example-target/scope.md --stdin
"""

import re
import sys
import argparse
from pathlib import Path
from typing import Optional


class ScopeFilter:
    """Filters URLs using regex include/exclude patterns parsed from scope.md."""

    def __init__(self, include_patterns: list[str], exclude_patterns: list[str]):
        self.include_regexes = []
        self.exclude_regexes = []

        for p in include_patterns:
            p = p.strip()
            if p:
                try:
                    self.include_regexes.append(re.compile(p))
                except re.error as e:
                    print(f"WARNING: Invalid include regex '{p}': {e}", file=sys.stderr)

        for p in exclude_patterns:
            p = p.strip()
            if p:
                try:
                    self.exclude_regexes.append(re.compile(p))
                except re.error as e:
                    print(f"WARNING: Invalid exclude regex '{p}': {e}", file=sys.stderr)

    def is_in_scope(self, url: str) -> bool:
        """Check if a URL is in scope. Include must match, exclude must not."""
        if not self.include_regexes:
            return False

        included = any(r.search(url) for r in self.include_regexes)
        if not included:
            return False

        excluded = any(r.search(url) for r in self.exclude_regexes)
        return not excluded

    def filter_urls(self, urls: list[str]) -> list[str]:
        """Return only in-scope URLs from a list."""
        return [u for u in urls if self.is_in_scope(u)]

    def summary(self) -> str:
        """Return a human-readable summary of the scope rules."""
        lines = []
        lines.append(f"Include patterns ({len(self.include_regexes)}):")
        for r in self.include_regexes:
            lines.append(f"  + {r.pattern}")
        lines.append(f"Exclude patterns ({len(self.exclude_regexes)}):")
        for r in self.exclude_regexes:
            lines.append(f"  - {r.pattern}")
        return "\n".join(lines)

    @classmethod
    def from_scope_file(cls, filepath: str) -> "ScopeFilter":
        """Parse a scope.md file and extract include/exclude regex patterns."""
        content = Path(filepath).read_text()
        include_patterns = []
        exclude_patterns = []

        # State machine: track which section we're in
        section = None  # "include" or "exclude"
        in_code_block = False

        for line in content.split("\n"):
            stripped = line.strip()

            # Detect section headers
            lower = stripped.lower()
            if "### include" in lower and "pattern" in lower:
                section = "include"
                continue
            elif "### exclude" in lower and "pattern" in lower:
                section = "exclude"
                continue
            elif stripped.startswith("### ") or stripped.startswith("## "):
                # New section that isn't include/exclude — stop collecting
                if section is not None and not in_code_block:
                    section = None
                continue

            # Track code blocks
            if stripped.startswith("```"):
                in_code_block = not in_code_block
                continue

            # Collect patterns inside code blocks in the right section
            if in_code_block and section and stripped:
                if section == "include":
                    include_patterns.append(stripped)
                elif section == "exclude":
                    exclude_patterns.append(stripped)

        return cls(include_patterns, exclude_patterns)


def main():
    parser = argparse.ArgumentParser(description="Filter URLs against scope.md regex rules")
    parser.add_argument("scope_file", help="Path to scope.md file")
    parser.add_argument("--test", help="Test a single URL against scope", metavar="URL")
    parser.add_argument("--file", help="Filter URLs from a file (one per line)", metavar="FILE")
    parser.add_argument("--stdin", action="store_true", help="Read URLs from stdin")
    parser.add_argument("--summary", action="store_true", help="Print scope rules summary")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    sf = ScopeFilter.from_scope_file(args.scope_file)

    if args.summary:
        print(sf.summary())
        return

    if args.test:
        result = sf.is_in_scope(args.test)
        if args.json:
            import json
            print(json.dumps({"url": args.test, "in_scope": result}))
        else:
            status = "IN SCOPE" if result else "OUT OF SCOPE"
            print(f"{status}: {args.test}")
        return

    # Batch filtering from file or stdin
    urls = []
    if args.file:
        urls = Path(args.file).read_text().strip().split("\n")
    elif args.stdin:
        urls = sys.stdin.read().strip().split("\n")
    else:
        parser.print_help()
        return

    filtered = sf.filter_urls(urls)

    if args.json:
        import json
        print(json.dumps({
            "total": len(urls),
            "in_scope": len(filtered),
            "out_of_scope": len(urls) - len(filtered),
            "urls": filtered
        }, indent=2))
    else:
        for u in filtered:
            print(u)


if __name__ == "__main__":
    main()
