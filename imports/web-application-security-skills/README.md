# Curated Web Application Security Skills

This directory contains reusable, framework-neutral security assessment skills,
agents, templates, and helper scripts curated from a supplied archive.

## Contents

- `.claude/skills/` — domain-specific security review workflows.
- `.claude/agents/` — application mapping and independent finding validation.
- `.claude/commands/` — target setup and scoped assessment commands.
- `.claude/templates/` — lead tracking and finding validation templates.
- `scripts/` — scope filtering, target scaffolding, proxy-browser launch, and
  bounded session-timeout checking.

## Use responsibly

Use only for systems covered by written authorization, a CTF/competition scope,
or an explicitly assigned internal assessment. Confirm scope and exclusions
before active testing. Prefer dedicated test accounts and synthetic data.
Avoid destructive actions, denial of service, brute force, and testing third
parties outside the written scope.

## Curation notes

This is a curated import, not a byte-for-byte mirror of the source archive.
Organization-specific methodology/checklists, engagement artifacts, logs,
browser traces, local settings, credential templates, cache files, and
unreviewed token-related material are intentionally excluded. Some skills
have been rewritten to remove organization-specific dependencies and to make
the workflow portable across agent frameworks.

Scripts should be reviewed and tested in the user's environment before use.
Do not commit live credentials, cookies, API keys, private keys, customer data,
or personal data.
