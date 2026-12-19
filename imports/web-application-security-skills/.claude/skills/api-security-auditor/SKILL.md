---
name: api-security-auditor
description: Assess REST, GraphQL, WebSocket, and other API interfaces for authentication, authorization, input validation, data exposure, protocol misuse, and resource controls.
---

# API Security Auditor

## Authorization boundary

Use only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read scope and exclusions before interacting with targets. If scope is missing or unclear, stop active testing and ask for clarification.

## Method

1. 1. Inventory API routes, methods, schemas, versions, and authentication mechanisms from authorized evidence. 2. Compare documented and observed behavior. 3. Review object-, function-, and field-level authorization using approved test roles. 4. Assess input validation, mass assignment, injection surfaces, content-type handling, CORS, caching, pagination, and rate controls. 5. For GraphQL, review introspection policy, depth/cost limits, resolver authorization, batching, and field exposure. 6. For WebSockets, review handshake authorization, Origin validation, message authorization, and session expiry. 7. Validate only with safe, bounded requests and report reproducible impact.

## Evidence standard

- Separate observed facts, inferences, hypotheses, and unknowns.
- Record the role, preconditions, timestamp, and sanitized request/response evidence.
- Never commit credentials, tokens, private keys, customer data, or personal data.
- Avoid destructive actions, denial of service, brute force, and testing outside the written scope.
- Validate reproducibility and security impact before reporting; include remediation and a safe retest.
