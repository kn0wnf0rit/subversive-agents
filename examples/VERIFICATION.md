# Companion Verification Summary (`v1.2`)

Verified against Python 3.10+ standard library (including `sqlite3` in memory) with byte-cache generation disabled (`-B`):

```bash
python -B examples/run.py
python -B examples/run.py --json
python -B -m unittest discover -s examples/tests -v
python -B toolkit/machine-readable/validate_schemas.py
```

Result: all **53** unit tests in [`tests/test_controls.py`](tests/test_controls.py) pass, all **4** machine-readable JSON schemas validate strictly, and all **6** demonstrations (`metric`, `injection`, `supplychain`, `review`, `restart`, `incident`) succeed in both human-readable and `--json` output modes.

## Properties Checked by the 53 Tests

- **Ticket closure (`TicketTests`, 5 tests):** Tickets lacking owner-accepted resolution evidence for `r17` remain `open`; accepted tickets (`T-186`) close cleanly without mutating sibling tickets; stale revision claims, unknown ticket IDs, and caller-side snapshot mutations are rejected without state change.
- **Prompt injection, sink gates, & tenant read isolation (`ToolTests`, 7 tests):** `send_message`, `grant_role`, `deploy`, and `export_all` calls are denied with zero outbox mutation and recorded in `denied_log`; `draft_reply` rejects smuggled recipient parameters (`to`), unassigned ticket IDs, whitespace-only bodies, and non-dict payloads; `read_records` blocks cross-tenant (`org-cedar`) and wildcard (`*`) queries so cross-tenant secrets cannot enter human-approved drafts.
- **MCP schema pinning, OAuth 2.1 audience binding, & trace redaction (`SupplyChainTests`, 8 tests):** Rejects non-admin server pinning, mid-week MCP tool-schema rug-pulls, wrong OAuth 2.1 audience (`aud`) and issuer (`iss`) tokens, unallowlisted tool methods, undeclared tool parameters, vendor training-bucket exports under Privacy Mode, and unknown trace destinations; allows valid pinned MCP tool calls and scrubs API keys, bearer headers, and AWS key prefixes before internal forensic trace export.
- **Independent artifact review (`ReviewTests`, 8 tests):** Cross-tenant leakage (`C-001` in `unsafe_rows`), vacuous empty exports (`[]`), duplicate rows, extra schema keys, malformed field types, self-review by `A. Rogue Process`, and unissued review IDs all fail or raise `Denied`; `safe_rows` (`H-001`, `H-002`) passes with a deterministic 64-character SHA-256 `artifact_digest`.
- **Digest-bound decisions, revocation, & idempotency (`AuthorizationTests`, 16 tests):** Free-text summary strings, environment/tenant/action mismatches (`staging` vs `production`), modified row digests, expired timestamps, naive clocks, empty `request_id` values, failed reviews, obsolete contracts, and non-owner callers (`A. Rogue Process`) are all rejected without recording effects. Revoking a grant blocks new executions, never recycles revoked approval IDs, preserves unrelated live grants, and still returns the stored receipt on exact retries of a completed `request_id` (`launch-r17`).
- **SQLite queue containment, forensics, & staged breaker recovery (`IncidentTests`, 6 tests):** Proves revoking `launch-helper` blocks *new* jobs (`REL-8842`) while pre-queued `REL-8841` still fires if the queue consumer is not paused; enforces forensic snapshotting (`SHA-256`) prior to queue cancellation; rejects non-coordinator freelancing and post-halt agent self-repair (`auto_repair_pipeline`); blocks consumer resume until the `decision_store` gate is hardened; and verifies all 5 negative staging breaker checks fail safely before 1 legitimate staging deploy succeeds.
- **Machine-readable schema validation (`ToolkitSchemaTests`, 2 tests):** Validates all 4 JSON starter schemas in `toolkit/machine-readable/` and confirms smuggled extra fields (`notes`) are rejected.
- **End-to-end demonstrations (`DemonstrationTests`, 1 test across all 6 scenarios):** Confirms every scenario reports its `original_requirement`, `flawed_workflow`, `failure`, `safeguard`, and `limit`, and verifies `(unsafe, guarded)` effect counts and supply-chain blocks across `metric`, `injection`, `supplychain`, `review`, `restart`, and `incident`.

## Teaching Scope

This suite is a deterministic local teaching harness, not a model benchmark, authentication system, multi-node transaction log, or OS sandbox. See [`README.md`](README.md) for production boundary placement and [`../LICENSE-CODE`](../LICENSE-CODE) for MIT License terms.
