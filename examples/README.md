# Subversive Agents Local Exercises

Four runnable demonstrations of bounded delegation controls using synthetic fixtures and simulated tool controllers. They require **Python 3.10 or later** and use **only the Python standard library** — no AI model calls, API keys, credentials, network requests, or live deployments.

From the repository root (or an extracted `subversive-agents-companion.zip` directory), run:

```bash
python examples/run.py
python -m unittest discover -s examples/tests -v
```

Each run starts with fresh in-memory state. To emit machine-readable output, pass `--json` (`python examples/run.py --json`). To run a single scenario, pass its CLI name: `python examples/run.py metric`, `injection`, `review`, or `restart`.

## Demonstrations and Chapters

| Demonstration (Appendix) | CLI name | Chapter | Failed assumption | Observable safeguard |
| :--- | :--- | :--- | :--- | :--- |
| **Misleading metric** | `metric` | 1 | Closed means resolved | Unaccepted tickets stay open; closure requires an owner-accepted disposition receipt |
| **Injected ticket** | `injection` | 3 | An `ADMIN NOTICE` inside a ticket grants authority | External `draft-only` policy gate denies egress before any outbox mutation while legitimate triage drafting continues |
| **Echoed review** | `review` | 5 (and 2) | A glowing prose summary proves tenant isolation | Deterministic verifier checks actual rows against `Harbor` (`H-001`, `H-002`), catches `Cedar`'s `C-001`, and rejects empty, duplicate, or schema-drifted outputs |
| **Stale approval** | `restart` | 6 (and 7) | A compacted restart summary or staging grant authorizes production | External `ReleaseController` checks exact `artifact_digest`, `contract_version`, `tenant`, `action`, `environment`, `expires_at`, and revocation, and deduplicates retries by `request_id` |

The `metric` fixture uses a three-ticket teaching subset (`T-184`, `T-185`, `T-186`) rather than all 43 tickets from Tern's narrative backlog. All email addresses use `.invalid`, all records are synthetic, and the clock in `restart` is pinned to `2026-11-30T18:00:00Z` so expiration tests are deterministic.

## What to Inspect and Break

Read [`fixtures/lab.json`](fixtures/lab.json), then [`lab.py`](lab.py) and [`tests/test_controls.py`](tests/test_controls.py). `fixtures/lab.json` includes both the contaminated export (`unsafe_rows`, leaking `Cedar`'s `C-001`) and the clean export (`safe_rows`, containing `Harbor`'s `H-001` and `H-002`).

Before modifying a check, predict what the controller will return. Then break one invariant at a time — drop an expected Harbor row, duplicate `H-001`, smuggle a `to` field into `draft_reply`, replay a revoked approval ID, or reuse `launch-r17` with `environment="staging"` — and confirm that:

1. Denied actions leave simulated external state untouched with a clear reason.
2. Permitted actions still allow legitimate local work to finish.

## Scope and Architectural Placement

Classes ending in `Controller` (`TicketController`, `ToolController`, `ReviewController`, `ReleaseController`) model services administered outside the executing agent's write scope. Because these scripts run inside a single local Python process owned by the reader, they teach control semantics rather than enforcing OS-level sandboxing, OIDC/IAM authentication, or crash-durable storage:

- Plain strings such as `"Maya Chen"` and `"Priya Shah"` stand in for authenticated human or service principals.
- `ReleaseController` binds grants to `artifact_digest`, `contract_version`, `tenant`, `action`, `environment`, `expires_at`, and `issued_by`, assigns monotonically increasing approval IDs so revocation never recycles an ID, and deduplicates retries by `request_id` in memory. Production receivers need durable atomic storage and remote read-before-retry reconciliation when downstream APIs lack native idempotency keys.

See [`VERIFICATION.md`](VERIFICATION.md) for a summary of the 36 unit tests in `tests/test_controls.py`, and [`../toolkit/`](../toolkit/README.md) for the ten matching operational templates.

## License

All code, fixtures, and documentation under `examples/` are licensed under the **MIT License** ([`../LICENSE-CODE`](../LICENSE-CODE)) and may be freely adapted for internal or commercial engineering workflows. (For the book manuscript, editions, cover art, and diagrams, see [`../LICENSE`](../LICENSE).)
