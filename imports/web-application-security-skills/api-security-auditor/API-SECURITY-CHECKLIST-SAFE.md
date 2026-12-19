# API Security Assessment Checklist (Safe / Scope-Bounded)

This is a framework-neutral checklist for authorized API reviews. It is a curated,
safety-normalized replacement for operational exploit recipes. Use only assigned hosts,
documented test accounts, and data created for the assessment. Avoid credential attacks,
high-volume fuzzing, resource exhaustion, destructive requests, and access to third-party
or unrelated user data.

Status: [ ] not tested · [~] inconclusive · [!] potential/confirmed finding · [x] tested with no issue observed

## 1. Discovery and inventory
- [ ] Collect API hosts, base paths, versions, and methods from approved documentation and observed application traffic.
- [ ] Review OpenAPI/Swagger, GraphQL schemas, gRPC descriptors, WSDL, and Postman collections when intentionally exposed or supplied.
- [ ] Identify deprecated versions and undocumented routes from source code, client bundles, and approved inventories.
- [ ] Map authentication requirements and data sensitivity for each endpoint.
- [ ] Record rate limits and operational constraints before active testing.

## 2. Authentication and token handling
- [ ] Verify authentication is required on every protected route and method.
- [ ] Review password, MFA, recovery, and token issuance flows using test accounts only.
- [ ] Validate JWT signature, allowed algorithms, issuer, audience, expiry, not-before, and key rotation.
- [ ] Review OAuth/OIDC redirect URI validation, state, nonce, PKCE, scopes, and account linking.
- [ ] Verify API keys and client secrets are not exposed in responses, client bundles, URLs, or logs.
- [ ] Check token revocation, logout, refresh-token rotation, and replay protections.
- [ ] Review mTLS and service identity enforcement at both gateway and backend layers.

## 3. Authorization and object/property access
- [ ] Build a role-to-endpoint authorization matrix.
- [ ] Test object-level authorization only with resources owned by tester-controlled accounts.
- [ ] Verify tenant isolation with separate test tenants.
- [ ] Verify function-level authorization for administrative and privileged operations.
- [ ] Check property-level authorization for sensitive fields in request and response objects.
- [ ] Review nested resources, bulk operations, GraphQL nodes/connections, and gRPC methods.
- [ ] Confirm authorization is enforced server-side and is not dependent on hidden UI controls.

## 4. Input validation and injection resistance
- [ ] Review schema validation, type constraints, length limits, and canonicalization.
- [ ] Check parameter pollution and duplicate-key behavior across gateway and application parsers.
- [ ] Review SQL/NoSQL/LDAP/XPath/template/command injection defenses through code review or inert test markers.
- [ ] Review GraphQL variable coercion, directives, aliases, depth, and complexity controls.
- [ ] Review XML parser settings and external entity restrictions.
- [ ] Verify content-type enforcement and safe handling of unexpected encodings.
- [ ] Check mass assignment and ensure server-side allowlists protect privileged fields.

## 5. Resource and abuse controls
- [ ] Review per-account, per-token, and per-IP rate limits.
- [ ] Confirm pagination, batch sizes, upload sizes, query depth, and message sizes have documented bounds.
- [ ] Review timeouts, concurrency limits, queue limits, and cancellation behavior.
- [ ] Review expensive workflows and third-party cost controls.
- [ ] Validate controls using a small, pre-approved request budget; do not conduct load or denial-of-service tests.
- [ ] Check idempotency and replay protection for payments, transfers, bookings, and other state changes.

## 6. Data protection and response handling
- [ ] Confirm responses expose only fields required by the caller.
- [ ] Check sensitive data is not leaked through errors, headers, URLs, caches, or debug metadata.
- [ ] Review TLS, CORS, cache directives, and content security boundaries.
- [ ] Verify secrets and personal data are redacted from logs and telemetry.
- [ ] Check file and object storage access controls, signed URL expiry, and download authorization.
- [ ] Review retention, deletion, and export behavior against documented requirements.

## 7. Protocol and integration security
- [ ] Review HTTP method handling and gateway/backend consistency.
- [ ] Check WebSocket handshake authentication, origin validation, and per-message authorization.
- [ ] Check gRPC metadata, per-method authorization, deadlines, and message limits.
- [ ] Review webhook signature validation, replay prevention, and event authenticity.
- [ ] Review service-to-service authentication, network segmentation, and direct-backend exposure.
- [ ] Check SSRF protections for URL importers, webhooks, previewers, and document processors through configuration review or safe canary infrastructure explicitly in scope.

## 8. Business logic and state transitions
- [ ] Map each workflow's states, preconditions, and authorized transitions.
- [ ] Verify ownership and permission checks on create/read/update/delete operations using test data.
- [ ] Check duplicate submission, replay, idempotency, and race-sensitive logic in staging.
- [ ] Review price, quantity, role, status, and ownership fields for server-side calculation/enforcement.
- [ ] Check whether partial failures leave inconsistent or unauthorized state.
- [ ] Use bounded concurrency and reversible test fixtures only when explicitly approved.

## 9. Logging, monitoring, and operational controls
- [ ] Confirm security-relevant API events are logged and correlated.
- [ ] Verify alerting for repeated authentication failures, privilege changes, and suspicious access.
- [ ] Check audit-log access controls, retention, and tamper resistance.
- [ ] Review API inventory ownership, deprecation, version retirement, and incident response procedures.

## Reporting template
For each finding include:
- Endpoint, method, environment, and scope reference.
- Test identity/role and tester-owned object used.
- Expected versus observed authorization or validation behavior.
- Minimal reproducible evidence with tokens, secrets, and personal data redacted.
- Impact, likelihood, confidence, and remediation.
- Explicit distinction between confirmed observations, hypotheses, and unknowns.

## Stop conditions
Stop testing and report immediately if a test would require access to another person's data,
credential guessing, destructive state changes, service degradation, external third-party
interaction, or activity outside the approved scope. Do not continue after a finding is
sufficiently demonstrated.
