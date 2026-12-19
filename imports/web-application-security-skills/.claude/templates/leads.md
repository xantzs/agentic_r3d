# Leads — <target>

# Copy this file to `targets/<target>/notes/leads.md` and append rows as leads
# surface. Every lead moves through exactly one of the four states below.
# Schema and behavior are documented in CLAUDE.md → "Validation Gate & Lead Ledger"
# and in `.claude/agents/validator.md`.

## Ledger

| ID | State | Source | Endpoint(s) | Hypothesis | Notes |
|----|-------|--------|-------------|------------|-------|
| L-001 | untouched | pentest-consultant | POST /api/v1/search?q= | Reflected `q` param, unencoded in response — possible XSS | ASVS-v5.0-5.3.4, needs payload depth |
| L-002 | investigating | exploratory-security-researcher | GET /api/v1/orders/{id} | Sequential numeric ID, no ownership check observed on 2 samples | Confirming across more IDs before gate |
| L-003 | killed | exploratory-security-researcher | GET /api/v1/export | Thought CSV injection possible | Retested — output is sanitized server-side, closing |
| L-004 | reported | validator | POST /api/v1/profile | Mass assignment via `role` field | Promoted to FIND-012 — see findings.md |

## State Definitions

- **untouched** — a hypothesis logged but not yet worked. Fair game for
  `exploratory-security-researcher` or `pentest-consultant` to pick up.
- **investigating** — actively being chased; claimed by whichever agent is
  working it so two agents don't duplicate effort.
- **killed** — chased and ruled out. Always leave a one-line reason so it
  isn't re-investigated from scratch next session.
- **reported** — passed the validation gate and was promoted to
  `notes/findings.md`. Note the `FIND-NNN` it became.

## Rules

- Every row gets an `ID` (`L-NNN`, sequential, never reused).
- A lead only reaches `reported` by passing all 7 questions in
  `.claude/templates/validation-gate.md`, run by the `validator` agent (or
  inline by whichever agent confirms the finding, if `validator` isn't
  spawned separately for a small engagement).
- Never delete a row. `killed` and `reported` are terminal states that stay
  in the ledger as a record of what was checked.
