# OWASP Top 10 2025 — Safe Web Application Assessment Checklist

Reference: https://owasp.org/Top10/2025/

Use only against assets explicitly included in the engagement scope. Prefer passive review,
test accounts, staging environments, and low-impact requests. Do not attempt password
guessing, credential stuffing, denial of service, destructive actions, or access to another
person's data. Stop when a control failure is demonstrated and preserve minimal evidence.

Status: [ ] not tested · [~] inconclusive · [!] potential/confirmed finding · [x] tested with no issue observed

## A01:2025 — Broken Access Control
- [ ] Object-level authorization: compare access to resources owned by two tester-controlled accounts.
- [ ] Function-level authorization: verify privileged routes reject roles that lack permission.
- [ ] Tenant isolation: use only test tenants/accounts to verify tenant IDs cannot cross boundaries.
- [ ] Direct navigation: verify server-side authorization independently of client-side route guards.
- [ ] HTTP method authorization: confirm each documented method applies the same access policy.
- [ ] CORS: review allowed origins, credentials, methods, and headers against the intended trust model.
- [ ] Path and file access: review canonicalization and authorization for file and path parameters.
- [ ] GraphQL/API object and field authorization: check resolver-level controls with test identities.

## A02:2025 — Security Misconfiguration
- [ ] Security headers: CSP, HSTS, frame protections, content-type, referrer and permissions policies.
- [ ] Cookie attributes: Secure, HttpOnly, SameSite, scope, and lifetime.
- [ ] Publicly exposed metadata: review only known, in-scope paths and confirm no secrets are exposed.
- [ ] Source maps and debug endpoints: check whether production artifacts disclose sensitive source or configuration.
- [ ] Default/test accounts: review documented account inventory; do not guess passwords.
- [ ] Unnecessary HTTP methods and directory listings: compare observed behavior with intended configuration.
- [ ] Error handling: confirm responses do not reveal stack traces, secrets, or internal topology.
- [ ] Mixed content, dangling DNS, and cloud metadata exposure: assess configuration without probing third-party or link-local systems unless explicitly authorized.

## A03:2025 — Software Supply Chain Failures
- [ ] Inventory client and server dependencies and compare versions with trusted advisories.
- [ ] Review lockfiles, package sources, build provenance, and dependency pinning.
- [ ] Check third-party scripts and integrity controls such as Subresource Integrity.
- [ ] Review CI/CD permissions, artifact signing, secrets handling, and release approvals.
- [ ] Check for abandoned or unsupported components and documented compensating controls.
- [ ] Review package namespace ownership and internal dependency naming for confusion risks.

## A04:2025 — Cryptographic Failures
- [ ] Verify TLS versions, certificate validation, and approved cipher configuration.
- [ ] Confirm sensitive data is not sent over cleartext channels.
- [ ] Review password hashing design and server-side secret storage; do not crack live credentials.
- [ ] Review JWT algorithms, key strength, key rotation, issuer/audience checks, and token lifetime.
- [ ] Check session/token entropy and invalidation through documented test flows.
- [ ] Check sensitive data in URLs, browser storage, logs, and referrer flows.
- [ ] Review encryption-at-rest coverage and key-management separation.

## A05:2025 — Injection
- [ ] Identify input-to-interpreter boundaries: SQL/NoSQL, OS commands, LDAP, XPath, templates, and headers.
- [ ] Use inert markers and controlled test values first; avoid payloads that execute commands or alter data.
- [ ] Verify parameterization, contextual output encoding, and server-side validation by code/config review where possible.
- [ ] Check XML parser settings and external entity handling using non-fetching test fixtures.
- [ ] Review GraphQL query depth, complexity, batching, and introspection policy without load testing.
- [ ] Review HTTP request parsing consistency and proxy/backend configuration; use a dedicated staging setup for desynchronization research.
- [ ] Confirm findings with minimal, reversible proof and stop before accessing unrelated data.

## A06:2025 — Insecure Design
- [ ] Review threat models, trust boundaries, abuse cases, and security requirements.
- [ ] Verify rate limits and anti-automation controls using a small, pre-agreed request budget.
- [ ] Review race-sensitive workflows in staging with test data and bounded concurrency only.
- [ ] Check workflow state transitions and server-side enforcement using tester-owned transactions.
- [ ] Review mass-assignment allowlists and sensitive field mutability.
- [ ] Check privacy defaults, data minimization, and account enumeration behavior.
- [ ] Review idempotency, transaction boundaries, and replay protection.

## A07:2025 — Authentication Failures
- [ ] Review password policy, breached-password controls, reset and recovery workflows.
- [ ] Verify MFA enforcement on login, recovery, and sensitive actions using test accounts.
- [ ] Check OTP expiry, one-time use, and server-side verification without guessing codes.
- [ ] Verify session rotation after authentication and privilege changes.
- [ ] Check idle/absolute timeouts, logout invalidation, and concurrent-session policy.
- [ ] Review OAuth/OIDC state, nonce, PKCE, redirect URI validation, and account linking.
- [ ] Confirm sensitive data is not exposed before authentication or step-up verification.

## A08:2025 — Software or Data Integrity Failures
- [ ] Review deserialization boundaries and allowed data formats without executing gadget payloads.
- [ ] Verify update packages and build artifacts are signed and signatures are validated.
- [ ] Verify webhook signatures, timestamp/replay controls, and secret rotation.
- [ ] Review request-signing schemes and canonicalization consistency.
- [ ] Check plugin/extension installation controls and provenance.
- [ ] Review CI/CD artifact access, build isolation, and deployment approvals.

## A09:2025 — Security Logging and Alerting Failures
- [ ] Confirm authentication, authorization, privilege, and sensitive-action events are logged.
- [ ] Verify alerting and response procedures through approved test events.
- [ ] Check that logs redact credentials, tokens, and unnecessary personal data.
- [ ] Review log access controls, retention, integrity, and time synchronization.
- [ ] Check log injection resilience using harmless marker strings in a test environment.
- [ ] Verify users can review and revoke active sessions where required.

## A10:2025 — Mishandling of Exceptional Conditions
- [ ] Review malformed-input handling and ensure errors are controlled and non-sensitive.
- [ ] Compare error and success responses for unintended information disclosure.
- [ ] Verify consistent status codes and response schemas.
- [ ] Review rollback and compensation behavior for failed multi-step operations.
- [ ] Check parser/body/header limits through configuration review or bounded staging tests.
- [ ] Review asynchronous error handling and client-side exception exposure.

## Evidence and reporting
For each [!] item record:
- Scope reference and test date.
- Tester-controlled account/role and affected component.
- Minimal request/response evidence with secrets and personal data redacted.
- Expected behavior, observed behavior, impact, and confidence.
- Whether the result is confirmed, inferred, or unresolved.

Do not label an item [x] solely because a single probe failed. Record coverage and limitations.
