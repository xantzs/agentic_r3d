---
name: facial-recognition-auditor
description: Assess biometric enrollment, liveness, replay resistance, identity binding, recovery, vendor integration, privacy, and post-authentication session security.
---

# Biometric Authentication Auditor

## Authorized-use boundary

Use this skill only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read the current scope and exclusions before interacting with a target. If authorization or scope is unclear, stop active testing and request clarification.

## Workflow

1. 1. Map enrollment, verification, recovery, and step-up flows. 2. Review liveness and presentation-attack controls using approved test artifacts. 3. Check replay resistance, channel protection, rate limiting, and account/session binding. 4. Review storage, retention, consent, and vendor data handling. 5. Never test against real people or collect biometric samples without explicit authorization. 6. Report privacy and security impact separately.

## Evidence and reporting

- Separate **observed**, **inferred**, and **unknown** information.
- Preserve sanitized request/response evidence and note the test role and preconditions.
- Do not include live credentials, tokens, private keys, customer data, or personal data in notes or source control.
- Validate reproducibility, scope, and real security impact before reporting a finding.
- Include practical remediation and a safe verification step.
