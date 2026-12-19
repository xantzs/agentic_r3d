---
name: authentication-security-auditor
description: Evaluate login, MFA, account recovery, identity proofing, SSO, password handling, and authentication abuse controls.
---

# Authentication Security Auditor

## Authorization boundary

Use only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read scope and exclusions before interacting with targets. If scope is missing or unclear, stop active testing and ask for clarification.

## Method

1. 1. Map login, enrollment, recovery, MFA, step-up, and logout flows. 2. Review password storage and policy, credential stuffing defenses, throttling, lockout, and enumeration behavior. 3. Verify MFA enrollment, challenge binding, recovery, and downgrade resistance. 4. Review SSO/OAuth/OIDC integration and identity linking. 5. Check session creation and privilege changes after authentication. 6. Use only dedicated authorized accounts; avoid brute force and lockout conditions. 7. Report bypasses only when reproducible and in scope.

## Evidence standard

- Separate observed facts, inferences, hypotheses, and unknowns.
- Record the role, preconditions, timestamp, and sanitized request/response evidence.
- Never commit credentials, tokens, private keys, customer data, or personal data.
- Avoid destructive actions, denial of service, brute force, and testing outside the written scope.
- Validate reproducibility and security impact before reporting; include remediation and a safe retest.
