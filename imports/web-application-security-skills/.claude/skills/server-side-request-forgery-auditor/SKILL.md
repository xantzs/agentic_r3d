---
name: server-side-request-forgery-auditor
description: Review server-side URL fetching, webhook delivery, importers, document renderers, image proxies, and other features that may make outbound requests.
---

# SSRF Auditor

## Authorization boundary

Use only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read scope and exclusions before interacting with targets. If scope is missing or unclear, stop active testing and ask for clarification.

## Method

1. 1. Identify user-controlled URL or hostname inputs and server-side fetch workflows. 2. Review allowlists, URL parsing, DNS resolution, redirect handling, and IP-range restrictions. 3. Assess cloud metadata and internal-network protections only in an explicitly authorized test environment. 4. Use controlled callback infrastructure supplied by the engagement; do not probe unrelated internal services. 5. Check protocol restrictions, DNS rebinding defenses, and redirect revalidation. 6. Capture minimal evidence and avoid retrieving secrets or internal data. 7. Recommend robust egress controls and safe URL validation.

## Evidence standard

- Separate observed facts, inferences, hypotheses, and unknowns.
- Record the role, preconditions, timestamp, and sanitized request/response evidence.
- Never commit credentials, tokens, private keys, customer data, or personal data.
- Avoid destructive actions, denial of service, brute force, and testing outside the written scope.
- Validate reproducibility and security impact before reporting; include remediation and a safe retest.
