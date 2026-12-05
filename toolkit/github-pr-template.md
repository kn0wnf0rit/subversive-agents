## Agent Delegation & Verification Receipt

<!-- Drop into .github/PULL_REQUEST_TEMPLATE/agent-receipt.md for PRs prepared or assisted by coding agents. -->

- **Task / Issue & Contract Version:** <!-- e.g., Fixes #184 · tenant-export-v1 -->
- **Accountable Human Owner:** @
- **Executor / Sandbox Identity:** <!-- e.g., dev-worker (devcontainer, repo-scoped token) -->
- **Candidate Commit & Build Digest:** `commit:` <!-- SHA --> · `sha256:` <!-- digest -->

### 1. What Was Verified (Primary Artifacts Only)
- [ ] Pre-patch reproduction failed as expected against the defect
- [ ] Protected CI / acceptance check passed against this exact commit (`run link:` )
- [ ] Tenant / security invariants enforced by construction where applicable (e.g., `RLS` / scoped repo)

### 2. Measuring-Instrument Delta
- [ ] Zero existing assertions deleted, weakened, or marked `@skip` / `xfail`
- **Added or modified test files:** 

### 3. Honest Gaps (Do Not Merge Into "Done")
- **Not run / Untested edge cases:** <!-- e.g., >10k pagination, migration rollback, load -->
- **External effects performed during prep:** `none` <!-- or list operation IDs + receipts -->

### 4. Human Reviewer Sign-Off
- [ ] Reviewed raw diff and test delta directly (not just the agent summary)
- **Release / merge scope (`decision_id` if gated):** 
