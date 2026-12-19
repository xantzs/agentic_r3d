---
name: application-architecture-auditor
description: Review application trust boundaries, secure design, component interactions, dependency risks, data flow, and implementation-level security assumptions.
---

# Application Architecture Auditor

## Authorization boundary

Use only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read scope and exclusions before interacting with targets. If scope is missing or unclear, stop active testing and ask for clarification.

## Method

1. 1. Draw the system context and trust-boundary map. 2. Identify identity, authorization, input-validation, serialization, and data-flow boundaries. 3. Review client/server responsibilities and server-side enforcement. 4. Assess mass assignment, over-posting, prototype/DOM risks, unsafe deserialization, dependency and supply-chain controls, and race-prone state transitions. 5. Trace sensitive data and secrets through components. 6. Prioritize exploitable paths and document design-level remediation.

## Evidence standard

- Separate observed facts, inferences, hypotheses, and unknowns.
- Record the role, preconditions, timestamp, and sanitized request/response evidence.
- Never commit credentials, tokens, private keys, customer data, or personal data.
- Avoid destructive actions, denial of service, brute force, and testing outside the written scope.
- Validate reproducibility and security impact before reporting; include remediation and a safe retest.
