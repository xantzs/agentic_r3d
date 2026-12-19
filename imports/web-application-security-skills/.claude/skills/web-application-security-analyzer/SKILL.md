---
name: web-application-security-analyzer
description: Perform structured, evidence-driven analysis of an authorized web application across its attack surface and security control domains.
---

# Web Application Security Analyzer

## Authorization boundary

Use only for systems covered by written authorization, a CTF/competition scope, or an explicitly assigned internal assessment. Read scope and exclusions before interacting with targets. If scope is missing or unclear, stop active testing and ask for clarification.

## Method

1. 1. Confirm scope, exclusions, roles, test windows, and prohibited techniques. 2. Review existing recon and avoid repeating completed checks. 3. Map application pages, APIs, parameters, authentication states, and data flows. 4. Build hypotheses across access control, authentication, injection, business logic, file handling, SSRF, configuration, cryptography, and client-side controls. 5. Prioritize high-impact trust boundaries and correlate evidence across ports, protocols, logs, and artifacts. 6. Test safely and within explicit scope. 7. Validate each candidate independently. 8. Produce one concise report separating confirmed findings, inconclusive leads, tested negatives, and coverage gaps.

## Evidence standard

- Separate observed facts, inferences, hypotheses, and unknowns.
- Record the role, preconditions, timestamp, and sanitized request/response evidence.
- Never commit credentials, tokens, private keys, customer data, or personal data.
- Avoid destructive actions, denial of service, brute force, and testing outside the written scope.
- Validate reproducibility and security impact before reporting; include remediation and a safe retest.
