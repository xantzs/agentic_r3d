---
name: authorization-security-auditor
description: Compare role and resource permissions across application endpoints to identify broken function-level, object-level, and field-level access control.
---

# Authorization Security Auditor

## Authorization boundary

Use only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read scope and exclusions before interacting with targets. If scope is missing or unclear, stop active testing and ask for clarification.

## Method

1. 1. Define approved roles and a permission hierarchy. 2. Build an endpoint-to-role access matrix. 3. Compare the same resource under each role, including anonymous access. 4. Check server-side authorization on direct API requests, alternate methods, nested resources, and bulk operations. 5. Review tenant boundaries and field-level exposure. 6. Prefer read-only checks and synthetic records. 7. Record denied/allowed evidence and validate that behavior violates intended policy.

## Evidence standard

- Separate observed facts, inferences, hypotheses, and unknowns.
- Record the role, preconditions, timestamp, and sanitized request/response evidence.
- Never commit credentials, tokens, private keys, customer data, or personal data.
- Avoid destructive actions, denial of service, brute force, and testing outside the written scope.
- Validate reproducibility and security impact before reporting; include remediation and a safe retest.
