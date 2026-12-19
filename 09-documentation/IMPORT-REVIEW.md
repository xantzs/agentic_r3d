# Source Archive Import Review

## Current decision

The supplied `web-application-security-skills` archive has been inspected at the file-inventory and README level. Its reusable-looking content includes agent role definitions, command prompts, security skill guides, checklists, and helper scripts.

**The source content is not imported in this commit.** The archive README explicitly attributes its core testing methodology to Red Recon's DLT-APT methodology and a named methodology workbook. The archive does not provide a repository-wide license or clear redistribution grant. A public repository must not republish that material until the owner confirms permission or a license authorizes redistribution.

## Excluded from public import

- `.git/` history and repository internals
- `.playwright-mcp/` browser captures, traces, and logs
- `.scratch/` engagement-specific notes and artifacts
- `.claude/settings.local.json`, MCP/local runtime configuration, and credential templates
- `.mcp.json`, target-specific data, spreadsheets, screenshots, and generated artifacts
- Any file containing credentials, tokens, customer data, or private engagement information
- DLT-APT-derived checklists and methodology content pending written redistribution permission

## Potentially reusable material pending provenance review

- `.claude/agents/` agent role definitions
- `.claude/commands/` reusable workflow prompts
- `.claude/skills/` domain skill guides and checklists
- `scripts/` generic helper scripts

These files still require a file-by-file provenance, secret, and license review before publication. The presence of a file in the archive does not establish permission to redistribute it.

## Next import gate

Before importing source files, establish:

1. Who owns the archive and each included methodology/document.
2. Whether the owner permits public redistribution and modification.
3. Which license and attribution notice must accompany each component.
4. That secrets, client data, target-specific evidence, and local state have been removed.
5. That imported scripts and prompts pass a basic safety and functionality review.

## Security handling

Treat any credential-like string found in logs or documents as potentially exposed until verified. Do not publish it. If a real credential was included in a shared archive, revoke or rotate it at its issuing service.

---

This review records a publication decision, not a claim that every file has been exhaustively audited.