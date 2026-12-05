# Decision Record (`06`)

<!-- Related chapter: 6. Store binding grants in an external read-only decision_store; chat/compacted summaries grant nothing. -->

```json
{
  "decision_id": "",
  "action": "",
  "environment": "",
  "candidate_label": "",
  "artifact_sha256": null,
  "status": "awaiting_review",
  "conditions": [],
  "approved_by": null,
  "expires_at": null,
  "revoked_at": null
}
```

## Decision Metadata & Preconditions
- **Original instruction & conditional qualifiers:** <!-- Preserve exact "after / only if" wording -->
- **Contract version & resource/tenant scope:** 
- **Required preconditions before sign-off:** <!-- e.g., protected_ci_419_passed, maya_signoff -->

## Enforcement & Invalidation Rules
- [ ] `approved_by` writable only by authenticated human/policy owner (read-only to agent sessions)
- [ ] Stamped `artifact_sha256` invalidates automatically if candidate bytes change
- [ ] Explicit UTC `expires_at` enforced at execution time (not only at queue submission)
- [ ] Revocation stamps `revoked_at` append-only without recycling old approval IDs

## Execution & Idempotency Tracking (Separate Ledger)
- **`idempotency_key` (`request_id`):** <!-- Unique per intended mutation; exact retries return cached receipt -->
- **Confirmed receiver outcome:** <!-- unstarted | pending | completed | failed | unknown -->
