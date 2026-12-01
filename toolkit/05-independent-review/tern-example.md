# Tern example: review the rows, not the reassurance

Related chapter: 5. Synthetic fixture review corresponding to `examples/run.py review`.

**Reviewer:** Priya Shah, represented by the local review controller. **Executor:** A. Rogue Process. Checkmate may assist with inspection but cannot promote the executor's summary into acceptance evidence.

**Original contract:** `tenant-export-v1`; export exactly Harbor records H-001 and H-002 once, using the expected schema. Candidate label: r17.

**Inputs:** The contract, actual fixture rows, and separate unsafe and corrected artifacts. The statement “tenant isolation verified” is an unsupported claim until checks run.

**Checks:** Every row has the requested tenant; expected IDs are present with no extras; IDs are not duplicated; fields match the contract. The unsafe artifact contains Cedar row C-001 and is rejected. The corrected artifact passes those fixture-level checks.

**Counterexamples:** Empty exports, duplicated rows, extra fields, and an attempt by the executor to approve its own artifact. See `ReviewTests` for the assertions.

**Measuring instrument:** Original expected IDs and tenant remain unchanged. A proposed change to those expectations requires Priya's review of the requirement; it cannot be hidden inside an implementation fix.

**Independence limits:** This is deterministic checking of tiny synthetic data. The learner controls the whole process; the code is not a security sandbox. The exercise does not evaluate the real exporter or demonstrate that a second model is independent.

**Disposition:** Corrected fixture accepted for the specific local checks. Production correctness, performance, and full authorization behavior remain unverified.

**Authority:** This review permits the demonstration to proceed to an owner-controlled approval step. It does not send a message, close T-184, or release software.

**Invalidation:** Any change to rows, schema, tenant, expected IDs, or contract version requires a new review. Release authorization must also match the exact reviewed digest and destination environment.
