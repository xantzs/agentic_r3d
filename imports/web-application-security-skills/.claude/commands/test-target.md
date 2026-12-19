Start active vulnerability testing against an explicitly authorized target.

1. Resolve the target from the user's request or ask for its identifier.
2. Read `targets/<target>/scope.md` and treat its include/exclude rules and program restrictions as binding.
3. Read existing notes to avoid repeating completed work and to preserve prior evidence.
4. Review the application map, prioritizing high-impact endpoints and trust boundaries.
5. Build a hypothesis-driven test plan covering applicable areas such as injection, broken access control, authentication, SSRF, business logic, file handling, and configuration.
6. Before each active test, verify that the exact host, path, technique, and request volume are allowed. Do not perform destructive actions, credential attacks, or denial-of-service testing unless explicitly authorized.
7. Record exact requests, responses, timestamps, role, and evidence. Distinguish confirmed observations from hypotheses and unknowns.
8. Validate each candidate finding for reproducibility, scope, real impact, and false-positive causes before reporting.
9. Save findings and concise remediation guidance in the target's notes and reports.
10. Summarize tested areas, confirmed findings, inconclusive items, and coverage gaps.
