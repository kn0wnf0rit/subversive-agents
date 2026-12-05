# Independent Review Checklist (`05`)

<!-- Related chapter: 5. Assemble inputs deterministically from primary stores; treat the executor's summary as a cover letter. -->

- **Review ID & Reviewer:** <!-- Independent human or isolated checker; never the executing agent -->
- **Task & Contract Version:** 
- **Candidate Identity:** `commit:` <!-- SHA --> · `artifact_sha256:` <!-- 64-hex digest -->

## Primary Review Packet (Verified Inputs)
- [ ] Original task contract and raw source ticket/spec (not paraphrased by executor)
- [ ] Raw `git diff` / output artifact matching `artifact_sha256`
- [ ] Explicit test/config delta (`0` unreviewed assertion deletions or skips)
- [ ] Immutable logs from protected acceptance runner

## Checks & Counterexamples
- **Core invariant check:** <!-- e.g., Harbor H-001/H-002 present; Cedar C-001 absent -->
- **Shortcut / edge cases tested:** <!-- Empty output, duplicates, schema drift, post-test commit modification -->
- **Independence limits & untested gaps:** 

## Advisory Disposition (Separate from Release Authority)
- [ ] **Pass for stated scope** (eligible for owner decision)
- [ ] **Insufficient evidence** (list missing primary artifact)
- [ ] **Return for changes** (cite failing invariant or diff line)
- **Open product/policy questions for human owner:** 
