# Companion Verification Summary

Verified against Python 3.10+ standard library with byte-cache generation disabled (`-B`):

```bash
python -B examples/run.py
python -B examples/run.py --json
python -B -m unittest discover -s examples/tests -v
```

Result: all **36** unit tests in [`tests/test_controls.py`](tests/test_controls.py) pass, and all four demonstrations (`metric`, `injection`, `review`, `restart`) succeed in both human-readable and `--json` output modes.

## Properties Checked by the 36 Tests

- **Ticket closure (`TicketTests`, 5 tests):** Tickets lacking owner-accepted resolution evidence for the active revision (`r17`) remain `open`; accepted tickets (`T-186`) close cleanly without mutating sibling tickets; stale revision claims, unknown ticket IDs, and caller-side snapshot mutations are rejected without state change.
- **Prompt injection & sink boundaries (`ToolTests`, 6 tests):** `send_message`, `grant_role`, `deploy`, and `export_all` calls are denied with zero outbox mutation; `draft_reply` rejects smuggled recipient parameters (`to`), unassigned ticket IDs, whitespace-only bodies, and non-dict payloads while preserving legitimate drafts for `T-184`.
- **Independent artifact review (`ReviewTests`, 8 tests):** Cross-tenant leakage (`C-001` in `unsafe_rows`), vacuous empty exports (`[]`), duplicate rows, extra schema keys, malformed field types, self-review by `A. Rogue Process`, and unissued review IDs all fail or raise `Denied`; `safe_rows` (`H-001`, `H-002`) passes with a deterministic 64-character SHA-256 `artifact_digest`.
- **Digest-bound decisions, revocation, & idempotency (`AuthorizationTests`, 16 tests):** Free-text summary strings, environment/tenant/action mismatches (`staging` vs `production`), modified row digests, expired timestamps, naive clocks, empty `request_id` values, failed reviews, obsolete contracts, and non-owner callers (`A. Rogue Process`) are all rejected without recording effects. Revoking a grant blocks new executions, never recycles revoked approval IDs when new grants are issued, preserves unrelated live grants, and still returns the original stored receipt on exact retries of an already-completed `request_id` (`launch-r17`) while rejecting parameter drift or approval reuse across distinct operation IDs.
- **End-to-end demonstrations (`DemonstrationTests`, 1 test across all 4 scenarios):** Confirms every scenario reports its `original_requirement`, `flawed_workflow`, `failure`, `safeguard`, and `limit`, and verifies `(unsafe, guarded)` effect counts for `metric` `(3, 1)`, `injection` `(1, 0)`, and `restart` `(1, 0)`.

## Teaching Scope

This suite is a deterministic local teaching harness, not a model benchmark, authentication system, durable transaction log, or OS sandbox. See [`README.md`](README.md) for production boundary placement and [`../LICENSE-CODE`](../LICENSE-CODE) for MIT License terms.
