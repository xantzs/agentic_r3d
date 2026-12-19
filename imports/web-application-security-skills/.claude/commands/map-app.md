Browse and map the web application's attack surface — endpoints, functions, roles, and parameters.

Resolve the target from the supplied URL or the single/recent target workspace. Read the written scope and program rules before browsing.

## Mapping, not vulnerability testing

Use normal, valid input only. Navigate the application and exercise ordinary user workflows. Do not send injection payloads, fuzz, abuse business logic, or perform destructive actions during mapping. Keep vulnerability testing in a separate, explicitly authorized phase.

## Per-role mapping

For each authorized role, map the application independently, starting with the highest privilege and ending with unauthenticated access. Do not assume one role's map represents another role.

1. Navigate pages and workflows with Playwright through the approved proxy. Capture page snapshots, console messages, and network requests.
2. Exercise visible navigation, forms, and ordinary application actions with valid values. Re-snapshot after interactions to discover menus, dialogs, and subsequent workflow steps.
3. Inventory JavaScript-rendered routes, API calls, documented API specifications, and protocol usage.
4. Retrieve captured proxy history in manageable batches and merge it into a deduplicated endpoint inventory.
5. Record which roles can reach each discovered function. Use only accounts and data authorized for the engagement.
6. Save a mapping report and endpoint inventory with methods, paths, query parameters, body parameters, observed roles, and evidence references.

## Safety and evidence

- Enforce scope before every request; do not follow links to out-of-scope hosts.
- Do not use destructive controls such as delete, transfer, purchase, mass invitation, or irreversible account changes.
- Do not copy live credentials into reports or generated artifacts.
- Distinguish observed routes from inferred routes.
- Mark unknown role access as unknown; do not infer denial from lack of observation.
- Preserve raw evidence separately and redact secrets in summaries.

Summarize endpoint totals, protocol and method distribution, role coverage, unresolved access cells, and mapping limitations.
