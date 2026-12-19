---
name: webrtc-auditor
description: Review WebRTC signaling, ICE/STUN/TURN configuration, DTLS-SRTP media protection, candidate exposure, relay access, and session authorization.
---

# WebRTC Security Auditor

## Authorized-use boundary

Use this skill only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read the current scope and exclusions before interacting with a target. If authorization or scope is unclear, stop active testing and request clarification.

## Workflow

1. 1. Map signaling channels and session lifecycle. 2. Verify authentication and authorization for room creation, joining, and renegotiation. 3. Review DTLS-SRTP and certificate identity. 4. Check TURN credential lifecycle and relay restrictions. 5. Assess ICE candidate exposure against the product's privacy model. 6. Use controlled test peers and avoid disrupting real sessions.

## Evidence and reporting

- Separate **observed**, **inferred**, and **unknown** information.
- Preserve sanitized request/response evidence and note the test role and preconditions.
- Do not include live credentials, tokens, private keys, customer data, or personal data in notes or source control.
- Validate reproducibility, scope, and real security impact before reporting a finding.
- Include practical remediation and a safe verification step.
