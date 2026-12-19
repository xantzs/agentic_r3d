---
name: jwt-security-auditor
description: Review JSON Web Token creation, validation, claims, signing algorithms, key distribution, storage, and lifecycle.
---

# JWT Security Auditor

## Authorization boundary

Use only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read scope and exclusions before interacting with targets. If scope is missing or unclear, stop active testing and ask for clarification.

## Method

1. 1. Identify token type, issuer, audience, algorithms, key source, and consumers. 2. Review signature verification, algorithm allowlists, issuer/audience/expiry/not-before checks, and key rotation. 3. Check claim trust, role/tenant claims, token revocation, refresh rotation, and key separation. 4. Review JWKS caching and key identifier handling. 5. Use only dedicated test tokens; never brute-force secrets or publish tokens. 6. Validate suspected issues with controlled non-production tokens and document impact.

## Evidence standard

- Separate observed facts, inferences, hypotheses, and unknowns.
- Record the role, preconditions, timestamp, and sanitized request/response evidence.
- Never commit credentials, tokens, private keys, customer data, or personal data.
- Avoid destructive actions, denial of service, brute force, and testing outside the written scope.
- Validate reproducibility and security impact before reporting; include remediation and a safe retest.
