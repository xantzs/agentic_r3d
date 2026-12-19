---
name: cryptography-auditor
description: Review cryptographic design and implementation: algorithms, key sizes, randomness, password hashing, key derivation, encryption modes, signatures, and key lifecycle.
---

# Cryptography Auditor

## Authorized-use boundary

Use this skill only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read the current scope and exclusions before interacting with a target. If authorization or scope is unclear, stop active testing and request clarification.

## Workflow

1. 1. Identify data and trust boundaries requiring cryptographic protection. 2. Inventory algorithms, parameters, libraries, and key-management boundaries from authorized evidence. 3. Check randomness, nonce/IV uniqueness, password hashing, authenticated encryption, certificate validation, and key rotation. 4. Avoid extracting or publishing private keys. 5. Distinguish configuration weakness from exploitable impact. 6. Provide migration guidance to supported standards.

## Evidence and reporting

- Separate **observed**, **inferred**, and **unknown** information.
- Preserve sanitized request/response evidence and note the test role and preconditions.
- Do not include live credentials, tokens, private keys, customer data, or personal data in notes or source control.
- Validate reproducibility, scope, and real security impact before reporting a finding.
- Include practical remediation and a safe verification step.
