#!/usr/bin/env bash
# Scaffold a target workspace. Populate scope.md from the program's current rules
# before any testing. Do not place real credentials in this workspace template.
set -euo pipefail
if [ $# -eq 0 ]; then
  echo "Usage: $0 <target-name>" >&2
  exit 1
fi
TARGET_NAME="$1"
if [[ ! "$TARGET_NAME" =~ ^[A-Za-z0-9._-]+$ ]]; then
  echo "Target name may contain only letters, numbers, dot, underscore and hyphen." >&2
  exit 1
fi
TARGET_DIR="targets/$TARGET_NAME"
if [ -e "$TARGET_DIR" ]; then
  echo "Target directory already exists: $TARGET_DIR" >&2
  exit 1
fi
mkdir -p "$TARGET_DIR"/{notes,maps,reports}
cat > "$TARGET_DIR/scope.md" <<'EOF'
# Target Scope
## Program Information
| Field | Value |
|---|---|
| Program | |
| Platform | |
| Policy URL | |
| Engagement type | |
| Review date | |

## Include Patterns
```
```

## Exclude Patterns
```
```

## Rules of Engagement
- Confirm authorization and current scope before testing.
- Avoid denial of service and destructive actions.
- Minimize access to other users' data.
EOF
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
| Endpoint | Method | Parameters | Evidence |
|---|---|---|---|
EOF
for note in leads primitives findings roles; do
  printf '# %s\n\n' "$note" > "$TARGET_DIR/notes/$note.md"
done
touch "$TARGET_DIR/maps/.gitkeep"
echo "Created $TARGET_DIR. Verify scope and authorization before testing."
