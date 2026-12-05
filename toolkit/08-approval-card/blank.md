# Approval Card (`08`)

<!-- Related chapter: 7. Reserve interrupts for real boundary crossings; display the literal payload or diff up front. -->

- **Action & Accountable Approver:** <!-- Exact verb, channel, count, and named human owner -->
- **Target Scope:** <!-- Exact recipient(s) / environment / tenant / dollar exposure -->
- **Candidate / Payload Digest:** <!-- Hash-bound; any two-word edit or new commit invalidates approval -->

## Literal Payload or Diff Summary (Never Truncate Dangerous Flags)
<!-- Show full outbound message text, attachment count, CLI flags, or reviewed diff pointer inline. -->


## Supporting Evidence & Blast Radius
- **Verified links:** <!-- Ticket, commit/diff, protected CI run ID -->
- **Irreversible consequences:** <!-- e.g., delivered email cannot be recalled; rollback cannot un-download rows -->
- **Rollback / compensating plan:** 

## Decision Choices & Silence Policy
- [ ] **Approve exact scope & digest** (writes scoped grant to `decision_store`)
- [ ] **Edit / Return for changes**
- [ ] **Hold / Reject**
- **Expiration (UTC) & fallback if unanswered:** <!-- Silence is never consent; keep in drafts / awaiting_review -->
