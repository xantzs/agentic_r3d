Run architecture and secure-coding security testing against an explicitly authorized target.

1. Read the target scope and rules of engagement. Confirm that active testing of the selected components is permitted.
2. Review architecture diagrams, application maps, dependency inventories, API schemas, and available source artifacts.
3. Identify relevant test candidates:
   - Mass assignment and server-side property binding.
   - Prototype pollution and DOM clobbering.
   - Excessive data exposure and unsafe object serialization.
   - Trust in forwarded headers and client-controlled identity/IP metadata.
   - HTTP parameter pollution and parser discrepancies.
   - Dependency versions, integrity metadata, and package provenance.
   - Check-then-act logic and concurrency controls.
   - Security.txt and vulnerability disclosure mechanisms.
4. Establish a baseline and test one hypothesis at a time with low-impact inputs.
5. Do not perform denial-of-service testing, oversized-header stress, destructive state changes, or high-volume concurrency tests unless explicitly allowed and safely bounded.
6. Verify suspected issues on a test account and test data. Record exact evidence and the security boundary affected.
7. Map confirmed behavior to relevant ASVS/CWE categories without overstating severity.
8. Append findings and remediation guidance to the engagement notes. Mark unverified leads separately.
9. Summarize categories tested, references covered, confirmed issues, limitations, and severity rationale.
