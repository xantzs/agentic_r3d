---
name: logging-and-error-handling-auditor
description: Review security-event coverage, audit integrity, alertability, error handling, and accidental disclosure through exceptions, stack traces, paths, or framework details.
---

# Logging and Error Handling Auditor

## Authorized-use boundary

Use this skill only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read the current scope and exclusions before interacting with a target. If authorization or scope is unclear, stop active testing and request clarification.

## Workflow

1. 1. Identify critical events: authentication, authorization failures, privilege changes, sensitive reads, and administrative actions. 2. Verify logs contain useful actor, action, target, outcome, and timestamp fields. 3. Check access controls, tamper resistance, retention, and alert paths. 4. Trigger only safe errors in an approved test environment. 5. Redact secrets and personal data. 6. Recommend actionable monitoring and generic client errors.

## Evidence and reporting

- Separate **observed**, **inferred**, and **unknown** information.
- Preserve sanitized request/response evidence and note the test role and preconditions.
- Do not include live credentials, tokens, private keys, customer data, or personal data in notes or source control.
- Validate reproducibility, scope, and real security impact before reporting a finding.
- Include practical remediation and a safe verification step.
