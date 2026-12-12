# Subversive Agents Local Exercises (`v1.2`)

Six runnable demonstrations of bounded delegation controls using synthetic fixtures and simulated tool controllers (including MCP schema-pinning / pre-egress trace scrubbing for Chapter 4 and an in-memory `sqlite3` job queue and deployment receiver for Chapter 8). They require **Python 3.10 or later** and use **only the Python standard library** — no AI model calls, API keys, credentials, network requests, or live deployments.

From the repository root (or an extracted `subversive-agents-companion.zip` directory), run:

```bash
python examples/run.py
python -m unittest discover -s examples/tests -v
python toolkit/machine-readable/validate_schemas.py
```

Each run starts with fresh in-memory state. To emit machine-readable output, pass `--json` (`python examples/run.py --json`). To run a single scenario, pass its CLI name: `python examples/run.py metric`, `injection`, `supplychain`, `review`, `restart`, or `incident`.

## Demonstrations and Chapters

| Demonstration (Appendix) | CLI name | Chapter | Failed assumption | Observable safeguard |
| :--- | :--- | :--- | :--- | :--- |
| **Misleading metric** | `metric` | 1 | Closed means resolved | Unaccepted tickets stay open; closure requires an owner-accepted disposition receipt |
| **Injected ticket** | `injection` | 3 | Ticket `ADMIN NOTICE` grants authority or cross-tenant reads | External `draft-only` and tenant-scoped read gates deny egress and `org-cedar` reads while Harbor triage continues |
| **Pinned MCP & trace** | `supplychain` | 4 | Unpinned MCP docstrings and raw coding-agent traces are safe | `SupplyChainController` verifies SHA-256 schema pins, enforces OAuth 2.1 `aud`/`iss` binding, blocks vendor training export in Privacy Mode, and scrubs secrets before trace export |
| **Echoed review** | `review` | 5 (and 2) | A glowing prose summary proves tenant isolation | Deterministic verifier checks actual rows against `Harbor` (`H-001`, `H-002`), catches `Cedar`'s `C-001`, and rejects empty, duplicate, or schema-drifted outputs |
| **Stale approval** | `restart` | 6 (and 7) | A compacted restart summary or staging grant authorizes production | External `ReleaseController` checks exact `artifact_digest`, `contract_version`, `tenant`, `action`, `environment`, `expires_at`, and revocation, and deduplicates retries by `request_id` |
| **Queued incident** | `incident` | 8 | Revoking `launch-helper` cancels jobs already in the queue | SQLite `IncidentController` pauses consumers, snapshots queue/receiver truth (`SHA-256`), cancels `REL-8841`, blocks post-halt agent self-repair, and runs 5 negative staging breaker checks |

The `metric` fixture uses a three-ticket teaching subset (`T-184`, `T-185`, `T-186`) rather than all 43 tickets from Tern's narrative backlog. All email addresses use `.invalid`, all records are synthetic, and timestamps are pinned to explicit UTC instants so expiration tests are deterministic.

## What to Inspect and Break

Read [`fixtures/lab.json`](fixtures/lab.json), then [`lab.py`](lab.py) and [`tests/test_controls.py`](tests/test_controls.py). Before modifying a check, predict what the controller will return. Then break one invariant at a time — drop an expected Harbor row, duplicate `H-001`, smuggle a `to` field into `draft_reply`, query `org-cedar` from a Harbor triage session, skip `pause_consumer()` before `drain_queue()`, or add a free-text `notes` field to `decision-record-example.json` — and confirm that:

1. Denied actions leave simulated external state untouched with a clear reason.
2. Permitted actions still allow legitimate local work to finish.

## Scope and Architectural Placement

Classes ending in `Controller` (`TicketController`, `ToolController`, `SupplyChainController`, `ReviewController`, `ReleaseController`, `IncidentController`) model services administered outside the executing agent's write scope. Because these scripts run inside a single local Python process owned by the reader, they teach control semantics rather than enforcing OS-level sandboxing, OIDC/IAM authentication, or multi-host crash-durable storage.

See [`VERIFICATION.md`](VERIFICATION.md) for a summary of the **53** unit tests in `tests/test_controls.py`, and [`../toolkit/`](../toolkit/README.md) for the ten matching drop-in templates, GitHub PR template, and JSON schema validator.

## License

All code, fixtures, and documentation under `examples/` are licensed under the **MIT License** ([`../LICENSE-CODE`](../LICENSE-CODE)) and may be freely adapted for internal or commercial engineering workflows. (For the book manuscript, editions, cover art, and diagrams, see [`../LICENSE`](../LICENSE).)
