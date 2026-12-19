---
name: configuration-auditor
description: Assess build, deployment, runtime, secret-management, and information-disclosure settings including debug modes, exposed source maps, verbose errors, default interfaces, and unsafe headers.
---

# Configuration Auditor

## Authorized-use boundary

Use this skill only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read the current scope and exclusions before interacting with a target. If authorization or scope is unclear, stop active testing and request clarification.

## Workflow

1. 1. Review externally observable headers and error behavior. 2. Inspect approved deployment/configuration artifacts. 3. Check debug features, directory listings, public config files, source maps, and administrative surfaces. 4. Verify secrets are not embedded in client assets or logs. 5. Record evidence without copying secret values. 6. Recommend secure defaults and rotation when exposure is confirmed.

## Evidence and reporting

- Separate **observed**, **inferred**, and **unknown** information.
- Preserve sanitized request/response evidence and note the test role and preconditions.
- Do not include live credentials, tokens, private keys, customer data, or personal data in notes or source control.
- Validate reproducibility, scope, and real security impact before reporting a finding.
- Include practical remediation and a safe verification step.
