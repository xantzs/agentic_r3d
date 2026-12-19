# Helper Scripts

These utilities support authorized web-application assessment workflows.

| Script | Purpose |
|---|---|
| `scope_filter.py` | Apply include/exclude regular expressions from a scope document to URLs. |
| `new-target.sh` | Create a target workspace scaffold and empty notes. |
| `launch-chrome-proxied.sh` | Launch a persistent Chrome profile through a local proxy. |
| `session_timeout_tester.py` | Perform low-frequency session idle-timeout checks and write CSV evidence. |
| `../extract_docx_text.py` | Extract paragraphs and tables from DOCX files using the Python standard library. |

## Safety

- Review each script before execution.
- Use only targets and accounts covered by written authorization.
- Keep secrets out of command history and source files.
- Use a test environment and synthetic data where possible.
- Do not run concurrency or load tests against production unless explicitly authorized.
- The original `burp_app_mapper.py` was not imported because its implementation is tightly coupled to an organization-specific assessment workbook and deliverable format. A portable replacement should be designed separately rather than publishing that internal workflow as-is.

These scripts are provided as starting points; validate dependencies and behavior in your environment.
