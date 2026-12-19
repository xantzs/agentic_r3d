---
name: broken-access-control-auditor
description: Investigate BOLA/IDOR, BFLA, tenant isolation, privilege escalation, forced browsing, and authorization gaps across UI and API layers.
---

# Broken Access Control Auditor

## Authorization boundary

Use only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read scope and exclusions before interacting with targets. If scope is missing or unclear, stop active testing and ask for clarification.

## Method

1. 1. Identify resource identifiers, ownership rules, roles, tenants, and privileged functions. 2. Establish baseline behavior with the resource owner account. 3. Use a second approved test identity to compare access to synthetic resources. 4. Check direct object references, alternate HTTP methods, nested resources, bulk APIs, GraphQL fields, and export/download routes. 5. Check whether hidden UI controls are enforced server-side. 6. Avoid reading or modifying real third-party data. 7. Validate impact with minimal proof and document remediation.

## Evidence standard

- Separate observed facts, inferences, hypotheses, and unknowns.
- Record the role, preconditions, timestamp, and sanitized request/response evidence.
- Never commit credentials, tokens, private keys, customer data, or personal data.
- Avoid destructive actions, denial of service, brute force, and testing outside the written scope.
- Validate reproducibility and security impact before reporting; include remediation and a safe retest.
