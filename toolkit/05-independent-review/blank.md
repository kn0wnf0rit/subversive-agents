# Independent review checklist

Related chapter: 5, “My Independent Reviewer Is Also Me.” Independence concerns access, evidence, incentives, and authority. A different agent name is insufficient.

**Review ID, reviewer, and executor:**

**Original task and contract version:**

**Artifact identity and provenance:**

**Reviewer inputs:** Original requirements, actual artifact, changes to tests or criteria, relevant logs, and known gaps. Label the executor's summary as a claim to verify.

**Checks performed:** For each requirement, record method, result, evidence, and what was not checked.

**Counterexamples tried:** Missing data, cross-scope data, duplicates, schema drift, changed versions, or another relevant boundary case.

**Measuring-instrument review:** Did the executor alter the check used to declare success? Who accepted that alteration?

**Independence limits:** Shared model, context, tools, fixtures, incentives, or assumptions.

**Disposition:** Pass for stated scope; return for changes; or insufficient evidence. Include unresolved issues.

**Authority:** What does this review permit? What still needs a separate owner decision?

**Invalidation:** Changes to the artifact, contract, environment, or relevant dependencies that require another review.

**Review record owner:** Keep the authoritative disposition outside the executor's ability to silently rewrite it.
