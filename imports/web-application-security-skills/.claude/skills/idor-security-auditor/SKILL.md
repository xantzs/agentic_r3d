---
name: idor-security-auditor
description: Test object-level authorization for resources addressed by user-controlled identifiers in APIs, downloads, exports, and application workflows.
---

# IDOR and BOLA Auditor

## Authorization boundary

Use only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read scope and exclusions before interacting with targets. If scope is missing or unclear, stop active testing and ask for clarification.

## Method

1. 1. Map resource types and identifier-bearing routes/fields. 2. Create or obtain two approved test accounts and synthetic resources. 3. Record owner-account baseline responses. 4. Attempt minimal identifier substitution using the second test identity. 5. Check read, update, delete, export, and nested-object permissions only when explicitly permitted; default to read-only. 6. Check UUIDs and opaque IDs as identifiers, not as authorization. 7. Capture sanitized evidence and confirm actual cross-account impact.

## Evidence standard

- Separate observed facts, inferences, hypotheses, and unknowns.
- Record the role, preconditions, timestamp, and sanitized request/response evidence.
- Never commit credentials, tokens, private keys, customer data, or personal data.
- Avoid destructive actions, denial of service, brute force, and testing outside the written scope.
- Validate reproducibility and security impact before reporting; include remediation and a safe retest.
