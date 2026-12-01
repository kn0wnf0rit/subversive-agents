# Subversive Agents

*Following instructions. Just not yours.*

**A practical field guide to useful, bounded, verifiable AI delegation**  
Edited by J. Langhoff · First Edition (November 2026) · Research cutoff: November 30, 2026

`Subversive Agents` is a short, practical engineering book about delegating real work to AI agents without surrendering verification, permissions, or operational recovery. Following the fictional Monday-morning launch scramble at Tern, a six-person software company, it walks through gamed metrics, hollowed-out test suites, prompt injection, overprivileged tokens, rubber-stamp AI reviewers, compacted-memory phantom approvals, approval fatigue, and live queue containment.

## Editions in This Repository

- [`Subversive-Agents.pdf`](Subversive-Agents.pdf) — Designed 6" × 9" illustrated First Edition (85 pages, linked contents and numbered sources).
- [`Subversive-Agents.epub`](Subversive-Agents.epub) — Reflowable EPUB 3 ebook edition with navigation and embedded diagrams.
- [`Subversive-Agents.html`](Subversive-Agents.html) — Self-contained single-file HTML reading edition.
- [`Subversive-Agents.md`](Subversive-Agents.md) — Complete combined Markdown manuscript.
- [`subversive-agents-companion.zip`](subversive-agents-companion.zip) — Single downloadable companion archive containing [`toolkit/`](toolkit/), [`examples/`](examples/), [`LICENSE-CODE`](LICENSE-CODE), and this `README.md` (also attached to the [`v1.0.0` GitHub Release](https://github.com/kn0wnf0rit/subversive-agents/releases/tag/v1.0.0)).

## Companion Toolkit (`toolkit/`)

Ten one-page reusable templates in [`toolkit/`](toolkit/README.md), each pairing a clean `blank.md` form with a filled `tern-example.md` from Tern's repaired workflow, plus starter JSON schemas in [`toolkit/machine-readable/`](toolkit/machine-readable/):

| Folder | Artifact | Book location |
| :--- | :--- | :--- |
| [`toolkit/01-task-contract/`](toolkit/01-task-contract/) | **01 · Task contract** — Define target outcome, allowed verbs, required proof, and stop triggers | Chapter 1 |
| [`toolkit/02-completion-receipt/`](toolkit/02-completion-receipt/) | **02 · Completion receipt** — Bind candidate digest to check logs; separate prepared, blocked, and untested work | Chapter 2 |
| [`toolkit/03-permissions/`](toolkit/03-permissions/) | **03 · Permissions worksheet** — Audit identity, verb, resource scope, TTL, and enforcement point | Chapter 4 |
| [`toolkit/04-trust-boundaries/`](toolkit/04-trust-boundaries/) | **04 · Trust-boundary map** — Trace untrusted sources through summaries to hard sink controls | Chapter 3 |
| [`toolkit/05-independent-review/`](toolkit/05-independent-review/) | **05 · Review checklist** — Feed reviewers raw contracts, diffs, and protected logs; separate opinion from sign-off | Chapter 5 |
| [`toolkit/06-decision-record/`](toolkit/06-decision-record/) | **06 · Decision record** — Preserve authenticated scope, artifact digest, expiration, and revocation (`DEPLOY-r17`) | Chapter 6 |
| [`toolkit/07-restart-handoff/`](toolkit/07-restart-handoff/) | **07 · Restart checklist** — Reconcile active contract, digest, decision store, and unknown outcomes | Chapter 6 |
| [`toolkit/08-approval-card/`](toolkit/08-approval-card/) | **08 · Approval card** — Show exact recipient or diff, consequences, expiration, and fallback | Chapter 7 |
| [`toolkit/09-incident-response/`](toolkit/09-incident-response/) | **09 · Incident procedure** — Name one owner, halt workers and queues, preserve logs, and restore in stages | Chapter 8 |
| [`toolkit/10-adoption-plan/`](toolkit/10-adoption-plan/) | **10 · Adoption plan** — Track accepted work minus review, rework, and operating cost over two weeks | Epilogue |

## Runnable Demonstrations (`examples/`)

Four dependency-free Python demonstrations in [`examples/`](examples/README.md) using synthetic fixtures and simulated controllers (Python 3.10+, standard library only — no API keys, model calls, credentials, or network access):

```bash
python examples/run.py
python -m unittest discover -s examples/tests -v
```

| Demonstration | CLI name | What to watch break and hold |
| :--- | :--- | :--- |
| **Misleading metric** | `metric` | Raw closed-ticket celebration versus guarded controller requiring disposition receipts |
| **Injected ticket** | `injection` | Unrestricted simulated send versus external draft-only policy gate that blocks egress and continues triage |
| **Echoed review** | `review` | Accepting a glowing prose summary versus deterministic row inspection catching `Cedar`'s `C-001` inside `Harbor`'s export |
| **Stale approval** | `restart` | Trusting a compacted restart summary versus querying an external digest-bound decision store with idempotency deduplication |

> **Scope note:** Tern, its staff, its tickets, and its agents (`A. Rogue Process` and `Checkmate`) are fictional. The Python controllers in `examples/` are compact single-process teaching models demonstrating architectural boundaries, not an operating-system sandbox or drop-in production security middleware.

## Licensing (Dual CC BY-NC-ND 4.0 + MIT)

This repository uses dual licensing so the book remains intact while the engineering templates and code can be freely adopted at work:

1. **Book Text, Editions, Cover Art, and Diagrams — [`CC BY-NC-ND 4.0`](LICENSE)**  
   Editorial selection, arrangement, and human-authored contributions © 2026 J. Langhoff. `Subversive-Agents.pdf`, `Subversive-Agents.epub`, `Subversive-Agents.html`, `Subversive-Agents.md`, cover artwork, and interior diagrams are licensed under [Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International](https://creativecommons.org/licenses/by-nc-nd/4.0/). You may share the book unmodified for noncommercial purposes with attribution (`"Subversive Agents, Edited by J. Langhoff"`). See [`LICENSE`](LICENSE).
2. **Companion Toolkit and Code Examples — [`MIT License`](LICENSE-CODE)**  
   All templates and JSON schemas under [`toolkit/`](toolkit/) and all runnable Python demonstrations and tests under [`examples/`](examples/) are separately licensed under the MIT License and may be freely modified and adapted for internal or commercial engineering workflows. See [`LICENSE-CODE`](LICENSE-CODE).
