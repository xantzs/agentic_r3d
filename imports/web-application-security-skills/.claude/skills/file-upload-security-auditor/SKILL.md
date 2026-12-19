---
name: file-upload-security-auditor
description: Review file upload, processing, storage, retrieval, and download authorization for type confusion, path traversal, unsafe parsing, public exposure, and resource exhaustion.
---

# File Upload Security Auditor

## Authorized-use boundary

Use this skill only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read the current scope and exclusions before interacting with a target. If authorization or scope is unclear, stop active testing and request clarification.

## Workflow

1. 1. Map upload and download endpoints and accepted formats. 2. Use harmless synthetic test files. 3. Compare declared MIME type, extension, and file signature. 4. Check filename normalization, storage isolation, malware scanning, parser sandboxing, and download authorization. 5. Avoid oversized or destructive payloads. 6. Document safe reproduction and remediation.

## Evidence and reporting

- Separate **observed**, **inferred**, and **unknown** information.
- Preserve sanitized request/response evidence and note the test role and preconditions.
- Do not include live credentials, tokens, private keys, customer data, or personal data in notes or source control.
- Validate reproducibility, scope, and real security impact before reporting a finding.
- Include practical remediation and a safe verification step.
