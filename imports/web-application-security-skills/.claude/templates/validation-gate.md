# Validation Gate — 7 Questions

# A lead in `notes/leads.md` is promoted to a `FIND-NNN` entry in
# `notes/findings.md` only when every question below is answered "yes",
# with the evidence noted. Run by the `validator` agent, or inline by the
# confirming agent when `validator` isn't spawned separately. This gate does
# NOT replace the "PoC or GTFO" evidentiary standard already in CLAUDE.md —
# it's the checklist that proves that standard was actually met before the
# finding is written up.

## The 7 Questions

1. **Reproducible?** Can the exact request/action be re-run and produce the
   same result twice, not just once by chance? Note the two (or more)
   reproductions.
2. **In scope?** Does the affected host/path match `scope.md`'s include
   patterns and avoid its exclude patterns? Cite the matching line.
3. **Real impact, not theoretical?** Does the behavior actually violate a
   security boundary (data exposure, privilege escalation, integrity
   bypass) rather than being merely unusual or a style nitpick?
4. **Not self-inflicted?** Did the test account's own permissions
   legitimately allow this, making it not actually a bypass? (e.g. an admin
   account reading its own data is not a finding.)
5. **Evidence captured?** Is there a curl-through-Burp request/response
   pair (or screenshot for a confirmed client-side vuln) that an operator
   could hand to the client as-is?
6. **Severity defensible?** Can the severity rating be justified against a
   recognized scale (CVSS, OWASP Risk Rating) rather than guessed?
7. **PoC curl-through-Burp exists?** Per CLAUDE.md's *Security Testing
   Rules* and *PoC → Burp Repeater + Organizer Protocol* — the exact
   command exists, was sent via `-x http://127.0.0.1:8080`, and appears in
   Burp proxy history.

## Gate Verdict

- **All 7 = yes** → promote. Write the full evidence block to
  `notes/findings.md` (CLAUDE.md template), create the Burp Repeater tab,
  send to Organizer per the mutating-finding caveat, fill in the
  `Burp Organizer Collection:` / `Status:` / `Note:` fields per CLAUDE.md's
  *Organizer Collection, Status & Notes Convention* (Status = `Done`),
  update the lead's `State` to `reported` with the resulting `FIND-NNN`.
- **Any = no** → do not promote yet. If the "no" is fixable (e.g. missing
  reproduction), keep the lead at `investigating` (Organizer status
  `In progress` once the operator applies it) and note what's missing.
  If the "no" is structural (e.g. genuinely not in scope, or turned out to
  be self-inflicted), set `State` to `killed` (Organizer status `Ignored`)
  with the reason.

## Fast-Track Note — Quick Wins

Findings that qualify as *Quick Wins* under CLAUDE.md's
*Low-Hanging-Fruit-First Priority* (headers, cookie flags, exposed
metadata, etc.) are usually confirmable in minutes and don't need a
separate `investigating` period — but they still get a gate row. The gate
for a quick win is typically a fast "yes" on all 7 because the evidence is
already a single request/response pair; it is not skipped, just fast.
