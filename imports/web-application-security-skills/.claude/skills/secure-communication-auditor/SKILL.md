---
name: secure-communication-auditor
description: Review external and internal communications, TLS configuration, certificate validation, HSTS, mutual TLS, service identity, and origin exposure.
---

# Secure Communication Auditor

## Authorized-use boundary

Use this skill only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read the current scope and exclusions before interacting with a target. If authorization or scope is unclear, stop active testing and request clarification.

## Workflow

1. 1. Inventory communication paths and trust boundaries. 2. Inspect supported protocol versions, cipher suites, certificates, hostname validation, and renewal. 3. Check HSTS and secure redirect behavior. 4. Review service-to-service authentication and mTLS where applicable. 5. Verify CDN/origin boundaries only within scope. 6. Recommend modern TLS settings and robust service identity.

## Evidence and reporting

- Separate **observed**, **inferred**, and **unknown** information.
- Preserve sanitized request/response evidence and note the test role and preconditions.
- Do not include live credentials, tokens, private keys, customer data, or personal data in notes or source control.
- Validate reproducibility, scope, and real security impact before reporting a finding.
- Include practical remediation and a safe verification step.
