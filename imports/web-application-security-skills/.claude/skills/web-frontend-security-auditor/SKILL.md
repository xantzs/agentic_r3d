---
name: web-frontend-security-auditor
description: Assess browser security controls including CSP, framing protections, origin isolation, cookie attributes, MIME handling, referrer policy, permissions policy, and subresource integrity.
---

# Web Frontend Security Auditor

## Authorized-use boundary

Use this skill only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read the current scope and exclusions before interacting with a target. If authorization or scope is unclear, stop active testing and request clarification.

## Workflow

1. 1. Inventory page origins and third-party resources. 2. Review CSP and report-only behavior, framing controls, COOP/COEP/CORP, and MIME protections. 3. Check cookie flags and browser storage. 4. Verify SRI and dependency loading. 5. Check referrer and permissions policies. 6. Capture sanitized response headers and explain practical browser impact.

## Evidence and reporting

- Separate **observed**, **inferred**, and **unknown** information.
- Preserve sanitized request/response evidence and note the test role and preconditions.
- Do not include live credentials, tokens, private keys, customer data, or personal data in notes or source control.
- Validate reproducibility, scope, and real security impact before reporting a finding.
- Include practical remediation and a safe verification step.
