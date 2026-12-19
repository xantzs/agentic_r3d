---
name: business-logic-auditor
description: Review multi-step workflows, transaction invariants, pricing and quantity validation, state transitions, anti-automation controls, and race-sensitive business operations. Use only approved test accounts and non-destructive test data.
---

# Business Logic Auditor

## Authorized-use boundary

Use this skill only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read the current scope and exclusions before interacting with a target. If authorization or scope is unclear, stop active testing and request clarification.

## Workflow

1. 1. Map the intended workflow and its state transitions. 2. Identify invariants (ownership, price, quantity, currency, sequence, limits). 3. Compare UI and direct API behavior. 4. Test skipped/reordered steps and boundary values only in a safe test environment. 5. Check idempotency and concurrency only where explicitly allowed. 6. Record expected versus observed behavior and validate impact.

## Evidence and reporting

- Separate **observed**, **inferred**, and **unknown** information.
- Preserve sanitized request/response evidence and note the test role and preconditions.
- Do not include live credentials, tokens, private keys, customer data, or personal data in notes or source control.
- Validate reproducibility, scope, and real security impact before reporting a finding.
- Include practical remediation and a safe verification step.
