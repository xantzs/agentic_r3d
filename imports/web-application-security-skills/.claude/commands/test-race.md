Run bounded race-condition testing against an explicitly authorized target.

1. Read scope and rules of engagement. Exclude financial transfers, payouts, refunds, destructive actions, and any endpoint the program does not explicitly permit for concurrency testing.
2. Review the application map and business logic for check-then-act patterns, per-account limits, coupon/claim redemption, idempotency, inventory reservations, and multi-step state transitions.
3. Use a dedicated test account and disposable test data. Establish the expected single-request behavior and record the baseline state.
4. Confirm that a second sequential request is handled as expected before attempting concurrency.
5. If concurrency testing is permitted, use a small bounded synchronized burst (normally 5–10 requests) and stop immediately if service health degrades. Do not increase volume merely to force a result.
6. Compare every response with the authoritative post-test state. More than one success is only a signal; confirm that the protected state actually violated an invariant.
7. Restore test data using the documented reverse operation where possible, and verify restoration.
8. Capture request/response evidence, concurrency parameters, state before/after, and any cleanup performed.
9. Record confirmed findings with CWE-362 or CWE-367 where appropriate, impact, severity rationale, and remediation.
10. Summarize tested candidates, confirmed races, inconclusive results, and limitations.
