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

### 2. Measuring-Instrument & Protected-Path Delta
- [ ] Zero existing assertions deleted, weakened, or marked `@skip` / `xfail`
- [ ] Zero flaky-test retries used to pass security or tenant-isolation checks (`ci_retry_count: 0`)
- [ ] Zero unauthorized edits to `.github/workflows/`, `CODEOWNERS`, `AGENTS.md`, `SKILL.md`, or linter configs
- **Added or modified test / protected files:** 

### 3. Honest Gaps (Do Not Merge Into "Done")
- **Not run / Untested edge cases:** <!-- e.g., >10k pagination, migration rollback, load -->
- **External effects performed during prep:** `none` <!-- or list operation IDs + receipts -->

### 4. Human Reviewer Sign-Off
- [ ] Reviewed raw diff and test delta directly (not just the agent summary)
- **Release / merge scope (`decision_id` if gated):** 
