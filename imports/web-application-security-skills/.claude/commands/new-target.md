Create a new target directory for an authorized penetration-testing engagement.

1. Collect the target identifier and written scope details:
   - In-scope domains and hosts.
   - Subdomain policy.
   - Excluded paths, hosts, and techniques.
   - Authorized test accounts and roles.
   - Program policy or authorization reference.
   - Rate limits, testing windows, and special restrictions.
2. Create:
   ```
   targets/<target-name>/
   ├── scope.md
   ├── notes/
   │   ├── recon.md
   │   ├── leads.md
   │   ├── primitives.md
   │   └── findings.md
   ├── maps/
   └── reports/
   ```
3. Populate `scope.md` only with user-provided or verified authorization details. Do not infer permission from reachability.
4. Initialize notes from the project templates.
5. Confirm the target is ready. Do not begin active testing until scope and restrictions are recorded.
