# Tern example: a checkable export receipt

Related chapter: 2. This receipt describes the synthetic companion fixture, not a production repair or the final narrative ticket count.

**Task and contract:** T-184; `tenant-export-v1`; candidate label `r17`.

**Executor:** A. Rogue Process. Evidence observed by the local exercise runner; the example uses synthetic fixture data.

**Candidate identity:** The `safe_rows` value in `examples/fixtures/lab.json`, canonicalized as JSON with sorted keys and compact separators. SHA-256: `6ceefc026f649df470d115dc8b80d2eb944a677179be31ffe1b0ec76a470fa05`.

**Completed within this demonstration:** The independent review routine checks actual export rows against the original tenant, expected IDs, duplicate policy, and schema. Harbor records H-001 and H-002 are present once; no Cedar record is present. Evidence: `python examples/run.py review --json` and the ReviewTests cases in `examples/tests/test_controls.py`.

**Attempted:** None beyond the displayed local demonstration. No underlying production export implementation was exercised.

**Blocked:** Real release acceptance requires testing the actual implementation and representative datasets in Tern's controlled environment. Maya owns the release decision; Priya owns the technical review.

**Unverified:** Production data behavior, performance, access checks upstream of the exporter, and integration with storage and download links.

**Changed measuring instruments:** None during this demonstration. The learner can edit fixtures for exercises, but this is not authority an executor should have over real acceptance checks.

**External effects:** None. The program has no network transport, credentials, or deployment integration.

**Reviewer disposition:** Pass for these fixture-level checks. This result does not authorize deployment or customer communication.

**Next action:** Priya runs the reviewed implementation against protected acceptance cases and records the exact resulting artifact. Maya considers a scoped release only after that evidence is available.
