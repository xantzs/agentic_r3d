# Leads — <target>

Copy this file to `targets/<target>/notes/leads.md`. Keep every lead as a ledger row.

## Ledger

| ID | State | Source | Endpoint(s) | Hypothesis | Notes |
|----|-------|--------|-------------|------------|-------|
| L-001 | untouched | agent | GET /example | Example hypothesis | Needs verification |

## State definitions

- **untouched** — hypothesis recorded, not yet investigated.
- **investigating** — active verification is underway.
- **killed** — investigated and ruled out; always record why.
- **reported** — passed validation and was promoted to a finding; include its FIND-NNN identifier.

## Rules

- Assign sequential IDs (`L-NNN`) and never reuse them.
- Do not delete historical rows.
- Promote a lead only after the validation gate passes.
- Record evidence and uncertainty; never present an unverified hypothesis as a confirmed vulnerability.
