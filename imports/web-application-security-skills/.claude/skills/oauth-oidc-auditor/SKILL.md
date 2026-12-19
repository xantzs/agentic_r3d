---
name: oauth-oidc-auditor
description: Assess OAuth 2.0 and OpenID Connect clients, authorization servers, and resource servers, including redirect handling, PKCE, state, nonce, token validation, scopes, and refresh-token lifecycle.
---

# OAuth and OpenID Connect Auditor

## Authorized-use boundary

Use this skill only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read the current scope and exclusions before interacting with a target. If authorization or scope is unclear, stop active testing and request clarification.

## Workflow

1. 1. Identify roles and protocol flows. 2. Verify redirect URI matching, state/nonce binding, PKCE, issuer/audience validation, signature and algorithm handling, and scope enforcement. 3. Review authorization-code and refresh-token lifecycle. 4. Use dedicated test clients and accounts. 5. Do not expose tokens or test against third-party identity providers outside scope. 6. Document protocol messages with secrets redacted.

## Evidence and reporting

- Separate **observed**, **inferred**, and **unknown** information.
- Preserve sanitized request/response evidence and note the test role and preconditions.
- Do not include live credentials, tokens, private keys, customer data, or personal data in notes or source control.
- Validate reproducibility, scope, and real security impact before reporting a finding.
- Include practical remediation and a safe verification step.
