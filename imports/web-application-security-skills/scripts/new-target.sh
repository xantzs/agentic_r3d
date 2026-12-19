#!/usr/bin/env bash
# Scaffold an authorized assessment workspace. Never place live credentials here.
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage: $0 <target-name>" >&2
  exit 2
fi
TARGET_NAME="$1"
if [[ ! "$TARGET_NAME" =~ ^[a-zA-Z0-9][a-zA-Z0-9._-]{0,63}$ ]]; then
  echo "Invalid target name; use letters, numbers, dot, underscore, or hyphen." >&2
  exit 2
fi
TARGET_DIR="targets/$TARGET_NAME"
if [[ -e "$TARGET_DIR" ]]; then
  echo "Refusing to overwrite existing path: $TARGET_DIR" >&2
  exit 1
fi

mkdir -p "$TARGET_DIR"/{notes,maps,reports}
cat > "$TARGET_DIR/scope.md" <<'SCOPE'
# Target Scope

## Authorization
- Authorization / program reference:
- Policy URL:
- Start and end dates:
- Approved test accounts:
- Request rate / testing window:

## In-Scope Assets
Add exact authorized domains, hosts, and paths. Do not infer scope.

## Include Patterns

```regex
```

## Exclude Patterns

```regex
```

## Prohibited Actions
- Denial of service and load testing unless explicitly authorized.
- Destructive changes or access to unrelated users' data.
- Testing third-party services not explicitly included in scope.

## Credentials
Store secrets only in an approved secret manager or ignored local file.
Never commit passwords, cookies, API keys, or tokens.
SCOPE

cat > "$TARGET_DIR/notes/recon.md" <<'EOF'
# Reconnaissance Notes

## Technology Stack
| Component | Observed value | Evidence |
|---|---|---|
| Frontend | | |
| Backend | | |
| API style | | |
| Authentication | | |

## Endpoints
| Method | Route | Parameters | Role | Evidence |
|---|---|---|---|---|

## Observations
EOF
cat > "$TARGET_DIR/notes/leads.md" <<'EOF'
# Leads
| ID | State | Hypothesis | Evidence | Next step |
|---|---|---|---|---|
EOF
cat > "$TARGET_DIR/notes/primitives.md" <<'EOF'
# Confirmed Primitives
Record only independently reproduced, in-scope behaviors and reusable test observations.
EOF
cat > "$TARGET_DIR/notes/findings.md" <<'EOF'
# Validated Findings
Record confirmed impact, safe reproduction steps, sanitized evidence, severity rationale, and remediation.
EOF
cat > "$TARGET_DIR/notes/roles.md" <<'EOF'
# Roles & Sessions
Define approved test roles and permission hierarchy. Reference secrets by local variable names only.
EOF
touch "$TARGET_DIR/maps/.gitkeep"
echo "Created $TARGET_DIR. Complete scope.md before any active testing."
