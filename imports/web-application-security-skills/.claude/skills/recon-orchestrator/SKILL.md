---
name: recon-orchestrator
description: Coordinate passive and low-impact discovery for an explicitly authorized web assessment; consolidate assets, routes, protocols, and evidence without exceeding scope.
---

# Authorized Recon Orchestrator

## Authorization boundary

Use only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read scope and exclusions before interacting with targets. If scope is missing or unclear, stop active testing and ask for clarification.

## Method

1. 1. Read authorization, include/exclude rules, rate limits, and testing windows. 2. Review existing maps and artifacts before new discovery. 3. Prefer supplied asset lists, documentation, API schemas, source maps, and passive sources. 4. Run only approved low-impact discovery tools and keep request rates within policy. 5. Correlate hosts, ports, protocols, routes, parameters, and technology observations. 6. Label each item observed, inferred, or unknown. 7. Produce a deduplicated inventory and coverage gaps; do not treat discovery as permission to exploit.

## Evidence standard

- Separate observed facts, inferences, hypotheses, and unknowns.
- Record the role, preconditions, timestamp, and sanitized request/response evidence.
- Never commit credentials, tokens, private keys, customer data, or personal data.
- Avoid destructive actions, denial of service, brute force, and testing outside the written scope.
- Validate reproducibility and security impact before reporting; include remediation and a safe retest.
