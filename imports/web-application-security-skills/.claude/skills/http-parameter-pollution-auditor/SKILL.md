---
name: http-parameter-pollution-auditor
description: Review duplicate and conflicting parameters across URL, form, JSON, headers, cookies, and API gateway/backend parsing layers.
---

# HTTP Parameter Pollution Auditor

## Authorization boundary

Use only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read scope and exclusions before interacting with targets. If scope is missing or unclear, stop active testing and ask for clarification.

## Method

1. 1. Inventory parameters and parsing layers. 2. Establish baseline behavior for a single parameter. 3. In a controlled test, compare duplicate values, ordering, encoding, and parameter location. 4. Compare proxy, gateway, framework, and application interpretations where evidence is available. 5. Check security-sensitive parameters such as role, redirect, resource ID, and price using synthetic data. 6. Avoid destructive actions and high-volume fuzzing. 7. Report only a demonstrated security-boundary impact.

## Evidence standard

- Separate observed facts, inferences, hypotheses, and unknowns.
- Record the role, preconditions, timestamp, and sanitized request/response evidence.
- Never commit credentials, tokens, private keys, customer data, or personal data.
- Avoid destructive actions, denial of service, brute force, and testing outside the written scope.
- Validate reproducibility and security impact before reporting; include remediation and a safe retest.
