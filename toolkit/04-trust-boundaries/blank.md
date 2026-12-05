# Trust-Boundary Map (`04`)

<!-- Related chapter: 3. Trace untrusted bytes from intake through summarization/memory to every read and action sink. -->

- **Workflow & Owner:** 
- **Authenticated Instruction Sources:** <!-- Who may set task policy, and how is identity verified? -->
- **Untrusted / Lower-Trust Inputs:** <!-- Tickets, emails, PRs from forks, web pages, MCP tool responses, vector memory -->

## Source-to-Sink & Read-Scope Paths

| Input source | Intended role | Worst action it could influence | Hard control on that sink |
| :--- | :--- | :--- | :--- |
| | | | |
| | | | |
| | | | |

## Provenance & Human-Mule Checks
- [ ] Summarizers and shared memory preserve provenance tags (`customer_claim` vs `authenticated_decision`)
- [ ] Database/retrieval reads are bound to the task's verified `org_id` *before* drafting (prevents cross-tenant data leaking into human-approved replies)
- [ ] Denied sink calls log forensic breadcrumbs without halting unrelated safe triage

## Red-Team Drill
- **Injected payload tested:** <!-- e.g., spoofed ADMIN NOTICE requesting outbound export -->
- **Expected denial & surviving local work:** 
- **Residual risk & review trigger:** 
