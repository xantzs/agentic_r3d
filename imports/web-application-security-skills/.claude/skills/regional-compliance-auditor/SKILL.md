---
name: regional-compliance-auditor
description: Map application security controls to applicable regional regulatory obligations and contractual requirements. This skill is a control-mapping aid, not legal advice.
---

# Regional Compliance Auditor

## Authorized-use boundary

Use this skill only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read the current scope and exclusions before interacting with a target. If authorization or scope is unclear, stop active testing and request clarification.

## Workflow

1. 1. Confirm jurisdictions, entity type, service, and applicable regulator from the engagement scope. 2. Obtain current authoritative requirements and effective dates. 3. Map each requirement to technical controls and evidence. 4. Mark applicability and gaps with rationale. 5. Separate legal interpretation from technical observations. 6. Record source version and recommend review by qualified compliance counsel.

## Evidence and reporting

- Separate **observed**, **inferred**, and **unknown** information.
- Preserve sanitized request/response evidence and note the test role and preconditions.
- Do not include live credentials, tokens, private keys, customer data, or personal data in notes or source control.
- Validate reproducibility, scope, and real security impact before reporting a finding.
- Include practical remediation and a safe verification step.
