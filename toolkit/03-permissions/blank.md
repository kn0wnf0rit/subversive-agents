# Permissions Worksheet (`03`)

<!-- Related chapter: 4. Audit effective credentials, inherited env vars, bash tools, and MCP servers. -->

- **Workflow & Accountable Owner:** 
- **Executor Identity:** <!-- Distinct service/sandbox principal, never a human's personal PAT or keyring -->
- **Host / Sandbox Boundary:** <!-- e.g., devcontainer / microVM / OS seatbelt mounting repo working tree only -->

## Effective Capability Matrix

| Identity / Tool | Allowed Verbs | Resource & Tenant Scope | Enforcement Point | TTL / Spend Cap |
| :--- | :--- | :--- | :--- | :--- |
| | | | | |
| | | | | |

## Explicitly Unavailable Capabilities
<!-- Actions that must return 403 Denied before mutating state: e.g., prod deploy, customer send, IAM admin, unscoped SQL -->
- 

## Supply Chain, Subprocesses, & Secrets
- [ ] Raw long-lived secrets excluded from sandbox `env` (brokered or short-lived scoped tokens only)
- [ ] Third-party MCP servers / plugins pinned by exact version or digest; tool schemas audited
- [ ] Network egress restricted to allowlisted hosts (metadata/LAN admin ports blocked)
- **Kill switch & queue halt owner:** <!-- Who revokes token AND pauses queued jobs/retries? -->

## Verification Checks
- [ ] **Positive check (useful work):** <!-- Permitted local task completes without pop-up spam -->
- [ ] **Negative check (enforced curb):** <!-- Out-of-scope call returns 403 with zero state change + audit log -->
