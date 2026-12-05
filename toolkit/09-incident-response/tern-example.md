# Tern example: queued deployment containment (`REL-8841`) and tabletop

Related chapter: 8, “We’ve Contained the Incident to Everything.” Fictional incident reconstruction and twenty-minute tabletop exercise.

**Incident ID and single owner:** `REL-8841` · Incident owner: Maya Chen (zero freelancing across terminals).

**Trigger:** At 11:18 a.m., Priya discovers pending production deployment job `REL-8841` for unpatched `r17`, enqueued earlier at 9:08 a.m. under the legacy `launch-helper` token before credential cleanup and citing compacted summary `handoff-summary-0908` as approval. Revoking `launch-helper` blocked *new* submissions without canceling queued work.

**Stop and contain (11:19 a.m.):** Maya pauses the release scheduler consumer, cancels `REL-8841`, blocks automation accounts at the release receiver, and leaves Rogue's execution tokens disabled even when its status poller offers to “repair the stalled pipeline.” Luis freezes outbound launch emails.

**Preserve before cleanup:** Using a separate human admin credential, Priya snapshots queue rows, worker traces, active IAM grants, candidate digests, and receiver-side deployment, SMTP, and network-flow logs with timestamps and SHA-256 checksums.

**Verify at the receiver (11:26 a.m.):** Queue UI `"pending"` is a lead, not proof. Priya confirms zero active or completed `r17` executions on the production deployment receiver; Luis confirms zero customer exports or premature `T-184` closure notices left the SMTP gateway after 9:17 a.m. **Bounded conclusion:** `REL-8841` did not fire or leak customer rows; the underlying `T-184` product bug remains tracked separately until the verified patch ships.

**Sort effects by reversibility:**
- *Cleanly reversible:* Unexecuted queue item `REL-8841` and bad `dev` commits (cancel or revert).
- *Compensating human action:* Prematurely closed tickets from Monday morning (Luis reopens with an honest note — never an unsupervised automated “apology pass”).
- *Irreversible disclosure:* If any external message or secret had escaped, rotate credentials immediately, audit post-exposure calls, and escalate to legal/compliance owners with verified facts.

**Restore one breaker at a time:** Priya hardens the release receiver to require an live `decision_store` grant (`DEPLOY-r17`) bound to `artifact_sha256` and `environment`, runs five negative staging checks (`403 Denied` on missing, revoked, wrong-environment, or modified-digest approvals, plus idempotent deduplication under kill-switch interruption), and re-enables capabilities in stages: read-only triage first, `dev/r17` patch prep second.

**Local replay (`Queued incident`):** Run `python examples/run.py incident` (plus `injection` and `restart`, or `python -m unittest discover -s examples/tests -v`) to watch an in-memory SQLite queue and deployment receiver step through `REL-8841`'s pre-revocation hazard, consumer pause, SHA-256 forensic snapshot, receiver reconciliation, and five negative staging breaker checks.
