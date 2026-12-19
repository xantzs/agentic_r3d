# Authorization Review Patterns

A practical, reusable guide for authorized access-control assessments. All validation must
use tester-controlled identities, synthetic resources, and assets explicitly in scope.

## 1. Horizontal access control
**Question:** Can one ordinary user access another user's object?

Review resource ownership checks on read, update, delete, export, download, and search
operations. Build two test accounts and create separate synthetic objects. Compare
authorization outcomes without using real user IDs or data.

## 2. Vertical privilege boundaries
**Question:** Can a lower-privileged role invoke a function reserved for a higher role?

Build a role/endpoint matrix from documented permissions. Review server-side middleware,
controller guards, and service-layer authorization. Validate with assigned test roles;
do not modify real privileges or invoke destructive admin actions.

## 3. Tenant isolation
**Question:** Are tenant boundaries enforced consistently across every data access path?

Review tenant context derivation, database query scoping, background jobs, exports, caches,
and object storage. Use two test tenants and synthetic data. Do not attempt access to
another organization's production tenant.

## 4. Nested and indirect objects
**Question:** Does access to a parent object incorrectly imply access to every child?

Review nested routes, relationship IDs in request bodies, search results, bulk operations,
and GraphQL connections. Confirm authorization at the object actually being returned or
changed, not only at the parent.

## 5. Property-level access
**Question:** Can a caller read or change fields that their role should not control?

Review serializers, DTOs, GraphQL resolvers, update schemas, and model binding. Protect
privileged fields such as role, owner, tenant, approval state, and financial values with
server-side allowlists and explicit policy checks.

## 6. State and lifecycle authorization
**Question:** Are permissions rechecked after ownership, role, or resource state changes?

Review archived/deleted records, invitations, shared links, revoked memberships, and
pending workflows. Verify revocation and lifecycle rules using test fixtures.

## 7. Alternate protocol and method paths
**Question:** Do REST, GraphQL, gRPC, WebSocket, mobile, and legacy endpoints apply
equivalent authorization?

Compare policy enforcement across transports and methods. Review gateway and backend
responsibilities. Use only documented test routes and safe requests.

## 8. Caching and asynchronous processing
**Question:** Can a response or queued job cross identity or tenant boundaries?

Review cache keys, authorization-before-cache behavior, job ownership, event payload
trust, and service identities. Use synthetic records and test queues.

## Evidence standard
Record the policy expected, test role, synthetic resource owner, exact operation, observed
allow/deny result, and a redacted proof. A different status code alone is not proof of data
exposure. Distinguish confirmed access from inferred risk.

## Stop conditions
Stop after a clear unauthorized result. Do not retrieve unrelated records, change another
user's data, escalate privileges on real accounts, or continue to maximize impact.
