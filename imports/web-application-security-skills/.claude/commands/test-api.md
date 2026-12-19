Run API and web-service security testing against an explicitly authorized target.

1. Resolve the target and read its scope, rules of engagement, and available role definitions.
2. Review the endpoint map for GraphQL, WebSocket, REST/RPC/OData, HTTP/2, reverse proxies, and API specifications.
3. Confirm the specific test categories are permitted by the program. Do not assume every category is allowed.
4. Build a low-impact test plan covering applicable areas:
   - API authentication and authorization, object-level access, and function-level access.
   - GraphQL introspection, query depth/cost limits, and authorization on nested objects.
   - WebSocket transport security, Origin validation, authentication, and message authorization.
   - HTTP method handling, header validation, request parsing differences, and proxy trust boundaries.
   - HTTP/2 behavior and protocol downgrade handling.
   - Rate limits and resource consumption, using conservative request volumes.
5. Establish a baseline request before changing one variable at a time. Use test accounts and data explicitly supplied for the engagement.
6. Route requests through the approved proxy when required and preserve exact request/response evidence.
7. For each suspected issue, reproduce safely, confirm actual security impact, and distinguish confirmed results from inconclusive behavior.
8. Record affected endpoint, role, request mutation, response difference, impact, CWE/OWASP mapping, and remediation.
9. Stop if a test risks service degradation, data modification, or access to another person's data beyond the minimum authorized proof.
10. Summarize categories tested, coverage gaps, confirmed findings, and severity rationale.
