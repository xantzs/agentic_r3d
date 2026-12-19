Run authentication security testing against an explicitly authorized target.

1. Read the target scope and rules of engagement.
2. Identify authentication endpoints and approved test accounts. Never request or store real credentials in source-controlled files; use a secure secret store or runtime environment.
3. Review login, registration, password change/reset, MFA, challenge/nonce, and SSO flows.
4. Confirm the program permits each selected test. Use low-volume, non-disruptive checks.
5. Assess applicable areas:
   - Password policy, truncation, masking, and breached-password controls.
   - Account enumeration and authentication error consistency.
   - Rate limiting and lockout behavior without password spraying or OTP brute force.
   - MFA enforcement, single-use challenges, expiry, and factor lifecycle.
   - Recovery and reset flow authorization.
   - SSO/SAML/OIDC validation, state/nonce binding, and assertion replay protection.
   - Session elevation and PII exposure before authentication is complete.
   - Challenge entropy and server-side validation.
6. Capture baseline and modified request/response pairs through the approved proxy.
7. Avoid testing against real users, sending unsolicited messages, or triggering account lockouts.
8. For each confirmed issue, record affected flow, test role, reproducible evidence, impact, CWE/ASVS mapping, severity rationale, and remediation.
9. Summarize categories tested, coverage gaps, confirmed findings, and safe follow-up steps.
