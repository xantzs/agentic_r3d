---
name: data-protection-auditor
description: Evaluate protection of personal, financial, and other sensitive data at rest, in transit, in browser storage, caches, exports, and logs.
---

# Data Protection Auditor

## Authorized-use boundary

Use this skill only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read the current scope and exclusions before interacting with a target. If authorization or scope is unclear, stop active testing and request clarification.

## Workflow

1. 1. Identify sensitive data classes and where they flow. 2. Check minimization, masking, access control, cache directives, browser storage, autocomplete, exports, and deletion lifecycle. 3. Use synthetic records wherever possible. 4. Verify access boundaries with approved roles. 5. Redact all personal data in evidence. 6. Recommend minimization, encryption, retention limits, and safe deletion.

## Evidence and reporting

- Separate **observed**, **inferred**, and **unknown** information.
- Preserve sanitized request/response evidence and note the test role and preconditions.
- Do not include live credentials, tokens, private keys, customer data, or personal data in notes or source control.
- Validate reproducibility, scope, and real security impact before reporting a finding.
- Include practical remediation and a safe verification step.
