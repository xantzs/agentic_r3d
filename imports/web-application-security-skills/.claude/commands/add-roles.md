Define the roles, session credentials, and permission hierarchy for a target's authorization testing.

1. Ask which target to use, unless it is already specified.
2. Check whether `targets/<target>/notes/roles.md` exists. If it does, review the current roles and ask what to change; otherwise create it.
3. For each role, collect:
   - Role name and description.
   - Session headers needed for authorized testing (Cookie, Authorization, API key, etc.). Never commit live values.
   - Known permissions and restrictions.
   - Optional resource IDs owned by the role, for object-level authorization checks.
4. Establish the permission hierarchy. Default to the order supplied, highest privilege first.
5. Include an unauthenticated role with no authentication headers.
6. Save the role definitions to `targets/<target>/notes/roles.md`. Use placeholders such as `[REDACTED]` for secrets and store live credentials only in an approved secret store or local ignored file.
7. Confirm the role count and recommend the next scoped authorization test.

Example structure:

```markdown
# Roles & Sessions — <target>

## Permission Hierarchy
admin > manager > user > unauthenticated

## Role: <name>
- **Description:** ...
- **Session Headers:** [REDACTED — supply locally at runtime]
- **Known Permissions:** ...
- **Resource IDs:** ...
```
