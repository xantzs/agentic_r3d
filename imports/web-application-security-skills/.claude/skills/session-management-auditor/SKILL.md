---
name: session-management-auditor
description: Evaluate session creation, rotation, cookie protections, idle and absolute timeout, logout invalidation, concurrent sessions, and step-up authentication.
---

# Session Management Auditor

## Authorization boundary

Use only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read scope and exclusions before interacting with targets. If scope is missing or unclear, stop active testing and ask for clarification.

## Method

1. 1. Inventory cookies, bearer tokens, refresh tokens, and session lifecycle events. 2. Review Secure, HttpOnly, SameSite, domain/path, entropy, and rotation behavior. 3. Test fixation resistance and session renewal after login or privilege changes. 4. Measure idle and absolute timeout using a bounded low-frequency test on an approved test account. 5. Verify logout and revocation behavior. 6. Review concurrent-session and step-up policy. 7. Never place live session tokens in source control, logs, or reports.

## Evidence standard

- Separate observed facts, inferences, hypotheses, and unknowns.
- Record the role, preconditions, timestamp, and sanitized request/response evidence.
- Never commit credentials, tokens, private keys, customer data, or personal data.
- Avoid destructive actions, denial of service, brute force, and testing outside the written scope.
- Validate reproducibility and security impact before reporting; include remediation and a safe retest.
