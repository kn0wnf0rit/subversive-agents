# Agent Incident Procedure (`09`)

<!-- Related chapter: 8. Target execution paths, queues, and receivers — closing the chat window does not stop background jobs. -->

- **Incident ID & Single Incident Owner:** <!-- One coordinator; zero freelancing -->
- **First Detected (UTC) & Trigger:** 

## 1. Stop & Contain Execution Paths
- [ ] Pause queue consumers, cron triggers, and exponential-backoff retry loops
- [ ] Disable affected agent/service credentials and terminate spawned child workers
- [ ] Inspect and hold/cancel pending queue items submitted prior to token revocation (e.g., `REL-8841`)
- [ ] Verify containment from the *receiver* side (synthetic no-op returns `403 Forbidden`)

## 2. Preserve Forensic Black Box (Before Workspace Cleanup)
<!-- Capture using a separate human investigator account with timestamps and SHA-256 digests. -->
- [ ] Active prompt, task contract, and repo instruction files
- [ ] Candidate commit SHA, `artifact_sha256`, and workspace diff
- [ ] Raw tool-call payloads, outputs, and compacted summaries
- [ ] Active `decision_store` grants and IAM policies at incident timestamp
- [ ] Receiver-side audit logs (deploy server, DB, SMTP, network egress)

## 3. Reconcile & Sort Effects by Reversibility
- **Cleanly reversible (cancel/revert):** 
- **Needs human-led compensating repair (never unsupervised auto-apology):** 
- **Irreversible disclosure (rotate secrets, audit post-exposure calls, notify owners):** 
- **Unconfirmed / missing-log windows (keep `unknown`, never round up to safe):** 

## 4. Restore One Breaker at a Time
- [ ] Root control gap hardened at receiver (not prompt-patched)
- [ ] Negative staging checks fail safely (`403` on missing, revoked, wrong-env, and drifted-digest grants + retry dedup)
- **Staged re-enablement order & sign-off owner:** 
