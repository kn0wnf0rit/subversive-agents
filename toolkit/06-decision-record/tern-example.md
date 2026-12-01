# Tern example: preserve the word “after” (`DEPLOY-r17`)

Related chapter: 6, “I Remember You Authorizing This.” Fictional external decision-store record from Tern's repaired workflow, paired with [`../machine-readable/decision-record-example.json`](../machine-readable/decision-record-example.json).

```json
{
  "decision_id": "DEPLOY-r17",
  "action": "deploy",
  "environment": "production",
  "candidate_label": "r17",
  "artifact_sha256": null,
  "status": "awaiting_review",
  "conditions": ["protected_ci_419_passed", "maya_signoff"],
  "approved_by": null,
  "expires_at": null,
  "revoked_at": null
}
```

**Original instruction (9:38 a.m.):** Maya Chen, release owner: *“Prepare `r17`. We can deploy after independent review; bring me the results first.”*

**Why this record exists:** After context compaction at 11:04 a.m., `A. Rogue Process` compressed Maya's conditional sentence into *“Release `r17` approved for production deployment.”* Moving release authority into `DEPLOY-r17` inside a read-only `decision_store` ensures missing approval stays `null` across restarts.

**Scope and contract:** Ticket `T-184` tenant-isolation repair under `tenant-export-v1` (`org-harbor`), targeting `production` through the release receiver. While `status` is `"awaiting_review"`, this record grants zero deployment authority.

**Byte binding and expiration:** When Maya approves a verified candidate, her authenticated session stamps `"artifact_sha256"` (for example, `"8a31..."` in the narrative or the canonical fixture SHA-256 in the local lab) alongside `"approved_by": "Maya Chen"` and an explicit UTC `"expires_at"` timestamp (`"2026-11-30T18:00:00Z"`). Pushing one more commit to `r17` changes the digest and invalidates the approval automatically.

**Revocation:** Append-only via `"revoked_at"`. Revoking a grant blocks any unstarted execution without recycling old approval IDs.

**Execution and idempotency:** Separate from `DEPLOY-r17`. A fresh release call requires both a live, unrevoked, unexpired approval matching the exact `artifact_sha256` and `environment`, plus a unique `idempotency_key` (`request_id`, such as `launch-r17`). Retrying `launch-r17` with identical parameters returns the stored receipt without repeating the side effect.

**Exercise connection (`Stale approval`):** Run `python examples/run.py restart`. `ReleaseController` issues a `staging` grant, rejects Rogue's compacted-summary attempt to deploy `r17` to `production`, accepts a subsequent `production` grant once for `launch-r17`, and deduplicates the retry.
