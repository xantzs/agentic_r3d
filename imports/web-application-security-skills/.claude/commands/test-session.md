Run session-management security testing against an explicitly authorized target.

1. Read the target scope and rules of engagement.
2. Identify login, logout, password-change, account-settings, and API authentication flows.
3. Use only approved test accounts. Keep live session tokens outside source-controlled notes and redact them in evidence.
4. Review applicable controls:
   - Cookie Secure, HttpOnly, SameSite, Domain, Path, and expiry attributes.
   - Session identifier rotation after login and privilege changes.
   - Logout invalidation and token revocation.
   - Idle and absolute timeout behavior.
   - CSRF protection and token/session binding.
   - Concurrent-session policy and session invalidation.
   - Token exposure in URLs, logs, browser storage, and Referer headers.
   - JWT signature, algorithm, issuer, audience, expiry, and key handling.
5. Establish a baseline session and vary one condition at a time. Avoid account lockouts and avoid testing real users.
6. Use low-frequency probes for timeout checks. Record the exact idle interval and last-success/first-failure window.
7. Capture relevant request/response evidence and redact all secrets.
8. Record confirmed findings, impact, CWE/ASVS mapping, severity rationale, and remediation.
9. Summarize categories tested, vulnerabilities found, and remaining coverage gaps.
