# API Security Review Patterns

Original, framework-neutral review guidance. These patterns describe what to inspect and
how to validate safely; they are not a catalogue of third-party bug bounty reports.

Use only assigned assets and tester-controlled identities. Prefer code/configuration review
and staging. Use minimal requests, synthetic records, and stop once evidence is sufficient.

## 1. Unintended API exposure
**Where to look:** API documentation, client bundles, mobile application configuration,
service discovery metadata, legacy versions, and gateway route inventories.

**Review:** Determine whether each route is intended to be public, authenticated, or
privileged. Check whether debug, administrative, internal, and deprecated routes have
explicit access controls. Compare published schemas with actual routes from approved
application traffic.

**Safe validation:** Request only in-scope documentation or routes. Confirm access using
an assigned low-privilege test account. Do not enumerate broad path wordlists or access
internal infrastructure.

**Evidence:** Route, intended audience, test role, response status, and a redacted response
showing the access-control decision.

## 2. Object and tenant authorization gaps
**Where to look:** Resource IDs in paths, query parameters, request bodies, nested objects,
bulk endpoints, GraphQL nodes/connections, and gRPC methods.

**Review:** Check whether authorization is evaluated for the specific object and operation,
not merely for the endpoint or parent object. Review ownership, tenant, relationship, and
field-level checks.

**Safe validation:** Create two tester-owned accounts and synthetic objects. Verify that
each identity can access only its own objects and permitted shared objects. Avoid using
real customer identifiers.

**Evidence:** Account/role, synthetic object ownership, expected decision, observed
decision, and minimal redacted response.

## 3. Property-level authorization and mass assignment
**Where to look:** Create/update endpoints, nested JSON objects, GraphQL mutation inputs,
and ORM/model binding.

**Review:** Identify fields that should be server-controlled (role, owner, tenant, status,
balance, verification state, timestamps). Confirm explicit allowlists and separate
read/write permissions.

**Safe validation:** Use a staging fixture and harmless test-only fields. Verify that
unexpected or read-only properties are rejected or ignored. Never alter real account
privileges or financial values.

## 4. Authentication and token trust boundaries
**Where to look:** JWT validation, API keys, OAuth/OIDC callbacks, refresh tokens, service
credentials, and gateway-to-backend identity propagation.

**Review:** Validate signature and algorithm allowlists, issuer/audience, expiry, key
rotation, token revocation, scope enforcement, redirect URI matching, state/nonce, and
PKCE. Check that backend services do not trust caller-supplied identity headers.

**Safe validation:** Use tokens issued for dedicated test accounts and non-production
clients. Do not brute-force secrets, reuse leaked credentials, or test against real users.

## 5. Parser and protocol differentials
**Where to look:** Duplicate parameters, conflicting content types, JSON duplicate keys,
HTTP method overrides, proxy/backend routing, GraphQL batching, and WebSocket message
handling.

**Review:** Compare how the edge gateway, framework, and application parse the same
request. Look for inconsistent canonicalization or authorization decisions.

**Safe validation:** Use a controlled staging environment and harmless marker values.
Do not attempt live request smuggling, connection desynchronization, or service-impacting
payloads against production.

## 6. Resource consumption and abuse controls
**Where to look:** Pagination, batch endpoints, GraphQL depth/complexity, file processing,
streaming APIs, expensive workflows, and third-party API calls.

**Review:** Confirm bounded input sizes, timeouts, concurrency, quotas, per-account limits,
and cost controls.

**Safe validation:** Inspect configuration or use a pre-approved low request budget in
staging. Never run floods, oversized expansion payloads, or load tests without a separate
written test plan.

## 7. Workflow integrity and idempotency
**Where to look:** Payments, transfers, bookings, coupon redemption, account recovery,
multi-step onboarding, and asynchronous job APIs.

**Review:** Confirm server-side state transitions, ownership, preconditions, idempotency,
replay protection, and atomicity.

**Safe validation:** Use synthetic transactions and staging fixtures. Test retries and
out-of-order transitions without creating real charges, sending external messages, or
modifying real customer records.

## 8. Webhook and integration trust
**Where to look:** Incoming webhooks, import-from-URL features, document previews,
connectors, and service-to-service callbacks.

**Review:** Verify signature, timestamp, replay, destination allowlists, redirect handling,
DNS/IP validation, and least-privilege integration credentials.

**Safe validation:** Use a dedicated test webhook and controlled canary endpoint explicitly
included in scope. Do not target cloud metadata services, internal networks, or third-party
hosts without explicit authorization.

## Reporting
For each result, distinguish observed facts from inference. Include scope, test identity,
synthetic object, minimal redacted evidence, impact, confidence, and remediation. Stop when
the issue is demonstrated; do not expand access to prove the maximum possible impact.
