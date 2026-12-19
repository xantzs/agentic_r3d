Run authorization and access-control testing across explicitly authorized roles.

1. Read the target scope and rules of engagement.
2. Review role definitions and obtain test accounts through the approved secure process. Do not put live tokens in repository files.
3. Review the endpoint inventory and identify object IDs, tenant boundaries, privileged functions, and role-specific workflows.
4. Select a bounded strategy: full matrix, priority-focused, differential, or object-level authorization checks.
5. Replay baseline requests using each authorized test role. Change only the identity or object reference needed for the test.
6. Compare response semantics and side effects, not only status codes. Classify results as BYPASSED, PARTIALLY BYPASSED, ENFORCED, or INCONCLUSIVE.
7. Test horizontal access, vertical privilege escalation, object-level authorization, function-level authorization, and unauthenticated access where in scope.
8. Never access or retain another real user's private data. Use seeded test objects and stop once the minimum proof is obtained.
9. Record the role matrix, request/response evidence, affected resource, security impact, CWE/OWASP mapping, severity rationale, and remediation.
10. Summarize endpoints and roles tested, confirmed bypasses, inconclusive cases, and coverage gaps.
