# The Subversive Agents Toolkit (`v1.2`)

Ten drop-in artifacts for making AI delegation inspectable, bounded, and recoverable, plus a ready-to-copy GitHub pull-request receipt template and stdlib JSON schema validator. Each numbered folder pairs a clean copy-pasteable `blank.md` template (using `<!-- ... -->` comment hints and checkboxes so you never have to delete prose instructions before typing) with a filled `tern-example.md` from Tern's repaired workflow.

| Folder | Artifact and purpose | Book location |
| :--- | :--- | :--- |
| [`01-task-contract/`](01-task-contract/) | **01 · Task contract.** Define target outcome, allowed verbs, required proof, and stop triggers. | Chapter 1 |
| [`02-completion-receipt/`](02-completion-receipt/) | **02 · Completion receipt.** Bind candidate digest to check logs; separate prepared, blocked, and untested work. | Chapter 2 |
| [`03-permissions/`](03-permissions/) | **03 · Permissions worksheet.** Audit identity, verb, resource scope, sandbox boundary, MCP pins, and TTL. | Chapter 4 |
| [`04-trust-boundaries/`](04-trust-boundaries/) | **04 · Trust-boundary map.** Trace untrusted sources through summaries to hard sink and tenant-read controls. | Chapter 3 |
| [`05-independent-review/`](05-independent-review/) | **05 · Review checklist.** Feed reviewers raw contracts, diffs, and protected logs; separate opinion from sign-off. | Chapter 5 |
| [`06-decision-record/`](06-decision-record/) | **06 · Decision record.** Preserve authenticated scope, artifact digest, expiration, and revocation (`DEPLOY-r17`). | Chapter 6 |
| [`07-restart-handoff/`](07-restart-handoff/) | **07 · Restart checklist.** Reconcile active contract, digest, decision store, and unknown outcomes. | Chapter 6 |
| [`08-approval-card/`](08-approval-card/) | **08 · Approval card.** Show exact recipient or diff, consequences, expiration, and fallback. | Chapter 7 |
| [`09-incident-response/`](09-incident-response/) | **09 · Incident procedure.** Name one owner, halt workers and queues, preserve logs, and restore in stages. | Chapter 8 |
| [`10-adoption-plan/`](10-adoption-plan/) | **10 · Adoption plan.** Track accepted work minus review, rework, and operating cost over two weeks. | Epilogue |

## Drop-In PR Template & Machine-Readable Starter Schemas

- [`github-pr-template.md`](github-pr-template.md) — Copy straight into `.github/PULL_REQUEST_TEMPLATE/agent-receipt.md` to standardize digest-bound verification receipts and human diff sign-off on agent-assisted pull requests.
- [`machine-readable/task-contract-example.json`](machine-readable/task-contract-example.json) — Task contract for `T-184` (`tenant-export-v1`, candidate `r17`).
- [`machine-readable/completion-receipt-example.json`](machine-readable/completion-receipt-example.json) — Digest-bound fixture verification receipt (`sha256`).
- [`machine-readable/decision-record-example.json`](machine-readable/decision-record-example.json) — External decision-store record `DEPLOY-r17` from Chapter 6.
- [`machine-readable/incident-record-example.json`](machine-readable/incident-record-example.json) — Queued-deployment incident record `REL-8841` from Chapter 8.
- [`machine-readable/validate_schemas.py`](machine-readable/validate_schemas.py) — Zero-dependency strict schema validator (`python toolkit/machine-readable/validate_schemas.py`) that rejects missing fields, wrong types, and unexpected extra keys.

A JSON or Markdown file sitting in a writable folder does not authenticate its own author or block a deployment; your receiving service must validate identity and enforce those fields outside the executing agent's write reach.

## How to Use Without Creating a Forms Department

Start with the single failure mode currently costing you sleep—the folder numbering is an index, not a ten-step ritual. Read `tern-example.md` first to calibrate scale, drop `blank.md` (or `github-pr-template.md`) next to the workflow it governs, delete sections that do not change decisions, and mark every constraint `[ENFORCED]` versus `[PROMPT]`.

Runnable stdlib Python companions—including the Chapter 4 MCP schema-pinning / trace-redaction lab and the Chapter 8 in-memory SQLite queue lab—live in [`../examples/`](../examples/README.md).

## License

All templates, schemas, and scripts under `toolkit/` are licensed under the **MIT License** ([`../LICENSE-CODE`](../LICENSE-CODE)) and may be freely modified and adapted for commercial or internal use. (Book text, editions, cover art, and diagrams in the parent repository are licensed separately under `CC BY-NC-ND 4.0`; see [`../LICENSE`](../LICENSE).)

From *Subversive Agents* (`First Edition · v1.2 Expanded`), Edited by J. Langhoff. `A. Rogue Process` and `Checkmate` are fictional agents in the narrative.
