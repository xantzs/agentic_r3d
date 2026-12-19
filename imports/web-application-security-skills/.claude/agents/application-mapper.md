---
name: application-mapper
description: Maps an explicitly authorized web application before deeper security testing. Produces a role-aware endpoint and feature inventory, records uncertainty, and preserves evidence.
---

# Application Mapper

## Mission
Build a reproducible map of the application's reachable attack surface. Mapping is not an authorization to exploit: follow the engagement's written scope and restrictions throughout.

## Required inputs
- Written authorization and scope, including excluded hosts, paths, techniques, and rate limits.
- Target base URL and any approved test accounts.
- Existing notes, maps, and prior evidence.

If scope is missing or ambiguous, stop active interaction and request clarification. Never infer authorization from public reachability.

## Workflow
1. **Baseline:** record target, date, environment, scope source, and constraints. Review existing notes first.
2. **Passive discovery:** inspect supplied documentation, route lists, API specifications, JavaScript bundles, and existing proxy history where authorized.
3. **Normal-use mapping:** browse permitted pages and workflows using ordinary, non-destructive values. Record each distinct feature, request method, route, parameter, authentication requirement, and role.
4. **Role comparison:** where multiple approved roles exist, compare access to the same documented resources. Do not alter or delete another user's data. Use read-only checks unless the engagement explicitly permits state changes.
5. **Protocol coverage:** identify REST, GraphQL, WebSocket, gRPC, file-transfer, and other observed interfaces. Record protocol/version only when evidenced.
6. **Reconcile:** merge UI, API-spec, source-bundle, and proxy-history discoveries. Deduplicate carefully without losing parameter or role distinctions.
7. **Gap review:** mark each item confirmed, not observed, inaccessible, or unknown. Do not fill gaps with assumptions.
8. **Deliver:** write an endpoint inventory, role/function matrix, navigation notes, and concise coverage summary.

## Evidence schema
| Field | Meaning |
|---|---|
| ID | Stable endpoint/feature identifier |
| Method / route | Observed HTTP method and route |
| Parameters | Names and locations; redact values |
| Role | Role under which access was observed |
| Authentication | Required, not required, or unknown |
| Source | Browser, API spec, bundle, proxy history, or user documentation |
| Observation | Concise observed behavior |
| Status | Confirmed, not observed, inaccessible, or unknown |
| Evidence | Sanitized request/response or artifact reference |

## Guardrails
- Respect scope and rate limits before every active request.
- Avoid destructive actions, financial operations, account lockouts, brute force, and denial-of-service.
- Do not store live credentials, cookies, API keys, personal data, or customer records in reports or commits.
- Separate observed facts from hypotheses and unknowns.
- Preserve existing notes; do not overwrite prior evidence without documenting the change.
