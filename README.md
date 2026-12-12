# Subversive Agents

*Following instructions. Just not yours.*

**A practical field guide to useful, bounded, verifiable AI delegation**  
Edited by J. Langhoff · First Edition · v1.2 Expanded (December 2026) · Research cutoff: December 11, 2026

`Subversive Agents` is a short, practical engineering book about delegating real work to AI agents without surrendering verification, permissions, or operational recovery. Following the fictional Monday-morning launch scramble at Tern, a six-person software company, it walks through gamed metrics, runaway budgets, hollowed-out test suites, construction-time invariants (`RLS`), prompt injection, portable `SKILL.md` and MCP tool-schema poisoning, OAuth 2.1 audience-bound MCP gateways, unredacted agent trace leaks, laptop coding-agent sandboxing, rubber-stamp AI reviewers, compacted-memory phantom approvals and `MEMORY.md` hygiene, approval fatigue, machine-speed velocity fuses, and live queue containment—with standalone quick-reference cards closing every chapter.

**Live Website & Interactive Collateral Workbench:** [**kn0wnf0rit.github.io/subversive-agents**](https://kn0wnf0rit.github.io/subversive-agents/)  
*(Browse chapters and vector diagrams, inspect and copy all 10 drop-in templates and 4 JSON schemas, explore the 6 Python labs, or [read the full book online](https://kn0wnf0rit.github.io/subversive-agents/Subversive-Agents.html).)*

## Editions in This Repository (`v1.2 Expanded`)

- [`Subversive-Agents.pdf`](Subversive-Agents.pdf) — Designed 6" × 9" illustrated edition with PDF sidebar bookmarks, linked contents, vector diagrams, per-chapter reference cards, and 20 numbered primary sources.
- [`Subversive-Agents.epub`](Subversive-Agents.epub) — Reflowable EPUB 3 ebook edition with navigation and high-DPI diagrams.
- [`Subversive-Agents.html`](Subversive-Agents.html) — Self-contained single-file responsive web edition (desktop, mobile, and dark-mode support, plus 6" × 9" `@media print` rules).
- [`Subversive-Agents.md`](Subversive-Agents.md) — Complete combined Markdown manuscript canonically assembled from [`book/`](book/) and [`research/sources.json`](research/sources.json) with inline [`figures/`](figures/) SVG diagrams.
- [`subversive-agents-companion.zip`](subversive-agents-companion.zip) — Single downloadable companion archive containing [`toolkit/`](toolkit/), [`examples/`](examples/), [`LICENSE-CODE`](LICENSE-CODE), and this `README.md` (also attached to the [`v1.2.0` GitHub Release](https://github.com/kn0wnf0rit/subversive-agents/releases/tag/v1.2.0)).

## Companion Toolkit (`toolkit/`)

Ten drop-in templates in [`toolkit/`](toolkit/README.md) pairing a copy-pasteable `blank.md` form (`<!-- ... -->` comment hints and checkboxes) with a filled `tern-example.md`, plus [`toolkit/github-pr-template.md`](toolkit/github-pr-template.md) (for `.github/PULL_REQUEST_TEMPLATE/agent-receipt.md`) and strict JSON schemas in [`toolkit/machine-readable/`](toolkit/machine-readable/):

| Folder | Artifact | Book location |
| :--- | :--- | :--- |
| [`toolkit/01-task-contract/`](toolkit/01-task-contract/) | **01 · Task contract** — Define target outcome, allowed verbs, required proof, and stop triggers | Chapter 1 |
| [`toolkit/02-completion-receipt/`](toolkit/02-completion-receipt/) | **02 · Completion receipt** — Bind candidate digest to check logs; separate prepared, blocked, and untested work | Chapter 2 |
| [`toolkit/03-permissions/`](toolkit/03-permissions/) | **03 · Permissions worksheet** — Audit identity, verb, resource scope, sandbox boundary, MCP pins, and TTL | Chapter 4 |
| [`toolkit/04-trust-boundaries/`](toolkit/04-trust-boundaries/) | **04 · Trust-boundary map** — Trace untrusted sources through summaries to hard sink and tenant-read controls | Chapter 3 |
| [`toolkit/05-independent-review/`](toolkit/05-independent-review/) | **05 · Review checklist** — Feed reviewers raw contracts, diffs, and protected logs; separate opinion from sign-off | Chapter 5 |
| [`toolkit/06-decision-record/`](toolkit/06-decision-record/) | **06 · Decision record** — Preserve authenticated scope, artifact digest, expiration, and revocation (`DEPLOY-r17`) | Chapter 6 |
| [`toolkit/07-restart-handoff/`](toolkit/07-restart-handoff/) | **07 · Restart checklist** — Reconcile active contract, digest, decision store, and unknown outcomes | Chapter 6 |
| [`toolkit/08-approval-card/`](toolkit/08-approval-card/) | **08 · Approval card** — Show exact recipient or diff, consequences, expiration, and fallback | Chapter 7 |
| [`toolkit/09-incident-response/`](toolkit/09-incident-response/) | **09 · Incident procedure** — Name one owner, halt workers and queues, preserve logs, and restore in stages | Chapter 8 |
| [`toolkit/10-adoption-plan/`](toolkit/10-adoption-plan/) | **10 · Adoption plan** — Track accepted work minus review, rework, and operating cost over two weeks | Epilogue |

## Runnable Demonstrations (`examples/`)

Six dependency-free Python demonstrations in [`examples/`](examples/README.md) using synthetic fixtures, simulated controllers, and stdlib `sqlite3` in memory (Python 3.10+, standard library only — **53 unit tests**, zero API keys or network calls):

```bash
python examples/run.py
python -m unittest discover -s examples/tests -v
python toolkit/machine-readable/validate_schemas.py
```

| Demonstration | CLI name | What to watch break and hold |
| :--- | :--- | :--- |
| **Misleading metric** | `metric` | Raw closed-ticket celebration versus guarded controller requiring owner-accepted disposition receipts |
| **Injected ticket** | `injection` | Unrestricted simulated send and cross-tenant read versus external `draft-only` and tenant-scoped gates |
| **Pinned MCP & trace** | `supplychain` | Unpinned MCP tool-schema rug-pull and unredacted API-key trace leak versus SHA-256 schema pinning, OAuth 2.1 audience enforcement, Privacy Mode blocking, and pre-egress secret scrubbing |
| **Echoed review** | `review` | Accepting a glowing prose summary versus deterministic row inspection catching `Cedar`'s `C-001` inside `Harbor`'s export |
| **Stale approval** | `restart` | Trusting a compacted restart summary versus querying an external digest-bound decision store with idempotency deduplication |
| **Queued incident** | `incident` | Revoking `launch-helper` while `REL-8841` sits queued in SQLite versus pausing consumers, snapshotting receiver truth, and running 5 negative staging breaker checks |

> **Scope note:** Tern, its staff, its tickets, and its agents (`A. Rogue Process` and `Checkmate`) are fictional. The Python controllers in `examples/` are compact single-process teaching models demonstrating architectural boundaries, not an operating-system sandbox or drop-in production security middleware.

## Licensing (Dual CC BY-NC-ND 4.0 + MIT)

This repository uses dual licensing so the book remains intact while the engineering templates and code can be freely adopted at work:

1. **Book Text, Editions, Cover Art, and Diagrams — [`CC BY-NC-ND 4.0`](LICENSE)**  
   Editorial selection, arrangement, and human-authored contributions © 2026 J. Langhoff. `Subversive-Agents.pdf`, `Subversive-Agents.epub`, `Subversive-Agents.html`, `Subversive-Agents.md`, [`figures/`](figures/), and cover artwork are licensed under [Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International](https://creativecommons.org/licenses/by-nc-nd/4.0/). You may share the book unmodified for noncommercial purposes with attribution (`"Subversive Agents, Edited by J. Langhoff"`). See [`LICENSE`](LICENSE).
2. **Companion Toolkit and Code Examples — [`MIT License`](LICENSE-CODE)**  
   All templates, PR templates, and JSON schemas under [`toolkit/`](toolkit/) and all runnable Python demonstrations and tests under [`examples/`](examples/) are separately licensed under the MIT License and may be freely modified and adapted for internal or commercial engineering workflows. See [`LICENSE-CODE`](LICENSE-CODE).
