# Restart & Handoff Checklist (`07`)

<!-- Related chapter: 6. Run deterministically after any crash, timeout, context compaction, or worker handoff. -->

- **Task ID & Resuming Worker:** 
- **Checkpoint Timestamp (UTC):** 

## Authoritative State Reload (Never Trust Memory Summary Alone)
- [ ] Task contract still active (not canceled or superseded; version matches)
- [ ] Workspace `artifact_sha256` matches reviewed candidate bytes
- [ ] External `decision_store` queried directly (`status`, `artifact_sha256`, `environment`, `expires_at`, `revoked_at`)
- [ ] Downstream receiver / effect ledger checked for in-flight or completed `request_id` calls

## Established Facts vs. Open Uncertainties
- **Verified facts (with primary links):** 
- **Compacted scratchpad notes (navigation only, non-authoritative):** 
- **Ambiguous / `unknown` in-flight calls:** <!-- Reconcile via receiver read API before retrying; freeze if still unknown -->

## Next Permitted Step
- **Action & `idempotency_key`:** <!-- Reuse original key only for identical retry; mint new key for new mutation -->
- **Stop condition:** 
