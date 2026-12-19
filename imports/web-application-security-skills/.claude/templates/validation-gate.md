# Validation Gate — 7 Questions

A lead is promoted to a confirmed finding only when every question is answered with evidence.

1. **Reproducible?** Can the exact request or action be repeated and produce the same result?
2. **In scope?** Does the affected host, path, account, and technique match the written authorization?
3. **Real impact?** Does the behavior violate a security boundary rather than merely look unusual?
4. **Not self-inflicted?** Could the test account's legitimate permissions explain the result?
5. **Evidence captured?** Is there a concise request/response pair, screenshot, or equivalent artifact that demonstrates the behavior?
6. **Severity defensible?** Is the rating justified using CVSS or a documented risk methodology?
7. **PoC safe and repeatable?** Can the proof be reproduced within scope without exposing secrets, harming data, or causing service disruption?

## Verdict

- **All seven yes:** promote to the findings report with evidence and remediation.
- **A fixable no:** keep investigating and state exactly what evidence is missing.
- **A structural no:** close the lead with a concise reason and preserve the ledger entry.

Never include live credentials, session tokens, customer data, or private engagement details in public commits.
