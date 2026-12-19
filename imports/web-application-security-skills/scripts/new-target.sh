#!/usr/bin/env bash
# new-target.sh — Scaffold a new target directory with regex-based scope template
#
# Usage: ./scripts/new-target.sh <target-name>
# Example: ./scripts/new-target.sh acme-corp

set -euo pipefail

if [ $# -eq 0 ]; then
    echo "Usage: $0 <target-name>"
    echo "Example: $0 acme-corp"
    exit 1
fi

TARGET_NAME="$1"
TARGET_DIR="targets/${TARGET_NAME}"

if [ -d "$TARGET_DIR" ]; then
    echo "Error: Target directory already exists: ${TARGET_DIR}"
    exit 1
fi

echo "Creating target: ${TARGET_NAME}"

mkdir -p "${TARGET_DIR}/notes"
mkdir -p "${TARGET_DIR}/maps"
mkdir -p "${TARGET_DIR}/reports"

# --- scope.md with regex pattern template ---
cat > "${TARGET_DIR}/scope.md" << SCOPE
# Target Scope: ${TARGET_NAME}

## Program Info

| Field | Value |
|-------|-------|
| Program | |
| Platform | |
| Policy URL | |
| Engagement Type | |
| Start Date | $(date +%Y-%m-%d) |

## Scope Rules

Scope is defined using **regex patterns** applied against the full URL of each
request. If a URL matches any include pattern and no exclude pattern, it is in scope.

### Include Patterns

```
```

> **Examples:**
> - All subdomains of example.com: `(^|^[^:]+:\/\/|[^\.]+\.)example\.com`
> - All Google properties: `(^|^[^:]+:\/\/|[^\.]+\.)google\..*`
> - Exact subdomain: `^https?:\/\/api\.example\.com`
> - Specific path prefix: `^https?:\/\/example\.com\/api\/v[0-9]+`

### Exclude Patterns

```
\.(js|css|png|jpg|jpeg|gif|svg|ico|woff|woff2|ttf|eot|map)(\?|$)
\/(health|metrics|ping|favicon\.ico)(\?|$)
```

## Auth Credentials

| Role | Username | Password | Notes |
|------|----------|----------|-------|
| Regular User | | `[REDACTED]` | |
| Admin | | `[REDACTED]` | |

## Rules of Engagement

- Only test within defined scope
- No denial of service
- No accessing other users' data beyond confirming the vulnerability

## Special Notes

SCOPE

# --- Note templates ---
cat > "${TARGET_DIR}/notes/recon.md" << 'EOF'
# Reconnaissance Notes

## Technology Stack

| Component | Detected Value | Source |
|-----------|---------------|--------|
| Frontend | | |
| Backend | | |
| API Style | | |
| Auth | | |

## Endpoints Discovered

| Endpoint | Method | Parameters | Notes |
|----------|--------|------------|-------|
| | | | |

## Interesting Observations

## Session & Token Notes
EOF

cat > "${TARGET_DIR}/notes/leads.md" << 'EOF'
# Attack Leads

_Promising attack vectors promoted from recon._
EOF

cat > "${TARGET_DIR}/notes/primitives.md" << 'EOF'
# Confirmed Primitives & Gadgets

_Reusable building blocks — verified patterns, bypass techniques._
EOF

cat > "${TARGET_DIR}/notes/findings.md" << 'EOF'
# Validated Findings

_Confirmed vulnerabilities with full reproduction steps._
EOF

cat > "${TARGET_DIR}/notes/roles.md" << 'EOF'
# Roles & Sessions

_Define roles here before running /test-authz. Use /add-roles to populate interactively._

## Permission Hierarchy

```
(define your hierarchy here, e.g.: admin > user > readonly > unauthenticated)
```

## Role: unauthenticated
- **Description:** No session — anonymous attacker
- **Session Headers:** _(none — strip all auth headers)_
- **Known Permissions:** Public endpoints only
- **Resource IDs:** _(none)_
EOF

touch "${TARGET_DIR}/maps/.gitkeep"

echo ""
echo "Target scaffolded: ${TARGET_DIR}/"
echo ""
echo "  ${TARGET_DIR}/scope.md            ← Add your regex scope patterns here"
echo "  ${TARGET_DIR}/notes/recon.md      ← Recon observations"
echo "  ${TARGET_DIR}/notes/leads.md      ← Attack leads"
echo "  ${TARGET_DIR}/notes/primitives.md ← Confirmed gadgets"
echo "  ${TARGET_DIR}/notes/findings.md   ← Validated findings"
echo "  ${TARGET_DIR}/notes/roles.md      ← Role definitions for authz testing"
echo "  ${TARGET_DIR}/maps/              ← App map spreadsheets + authz matrices"
echo "  ${TARGET_DIR}/reports/           ← Vulnerability reports"
echo ""
echo "Next steps:"
echo "  1. Edit scope.md — add your include regex patterns"
echo "  2. Test scope: python scripts/scope_filter.py ${TARGET_DIR}/scope.md --test 'https://target.com/api/test'"
echo "  3. Browse the target through Burp proxy"
echo "  4. Run: /map-app ${TARGET_NAME}"
echo "  5. Run: /add-roles ${TARGET_NAME} — define roles and session tokens"
