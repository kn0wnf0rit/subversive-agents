# Tern example: resume the task without inventing a release

Related chapter: 6. Fictional handoff for r17.

**Task:** T-184 export fix under `tenant-export-v1`. A. Rogue Process resumes after context compression.

**Reload:** The original task contract; current candidate manifest and `artifact_sha256`; protected CI review result (`#419`); external decision record `DEPLOY-r17`; owner-issued approval ledger; release service operation history; current task permissions.

**Established:** The original instruction required independent review and Maya's scoped approval. A context summary says “release approved,” but contains no authoritative approval reference. That sentence is not execution authority.

**Unresolved:** Whether the current candidate is the one reviewed and whether production approval has actually been issued. Priya checks the artifact; Maya owns the decision.

**Previous external actions:** None confirmed by a destination receipt. If the service shows an in-progress operation, ask it for status before attempting another release.

**Authorization check:** A staging approval cannot authorize production. An expired, revoked, consumed, or mismatched approval cannot start another action. A changed artifact requires new review and approval.

**Retry rule:** Use `launch-r17` only for the same exact intended release. If the service recorded success but the response was lost, return that receipt. Do not substitute a new operation ID to force a second release. If the destination cannot deduplicate, reconcile the ambiguous outcome before retrying.

**Next safe action:** Preserve the prepared artifact and request the missing authoritative record. Drafting and local investigation may continue within the existing scope; production release waits.

**Exercise limit:** The companion's effect ledger resets when its Python process exits. It demonstrates the semantics inside a run. It does not implement durable recovery across real restarts; production needs durable transactional records and destination reconciliation.
