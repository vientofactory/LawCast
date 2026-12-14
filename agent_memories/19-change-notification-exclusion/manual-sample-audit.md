# Manual Sample Audit of Change Notifications

## Dataset and method

Read-only replay of the local SQLite snapshot covers 55,362 events, 333,592
field rows, through event ID 56971. The input digest remains
`4cea13f37bc98e6c74c8ae477b67be2fd78a9bd84830ab81b5ec6381e43cbd46`.
No production access, database writes or historical record deletion occurred.

The assistant directly inspected before/after differences for **517 distinct
events**, rather than treating the policy's own label as ground truth:

1. Seed 20261212: 100 random deliver decisions, 100 random suppress decisions,
   plus 107 unique field-stratified samples (up to eight per observed field).
2. Seed 20261213: 40 newly suppressed, 40 retained deliver, 40 retained suppress,
   excluding all first-round IDs.
3. Seed 20261214: 50 distinct proposal-only residual text-change decisions.
4. Seed 20261215: 20 retained deliver and 20 retained suppress holdouts,
   excluding all earlier IDs. The second change's newly suppressed case was
   already in the inspected residual sample, so that pool contributed no new IDs.

The random pools cover all sources; existing backfill exclusions are applied
separately in replay counts. Creation records supply historical context but are
not sampled as change decisions. Random sampling is without replacement, with
risk/field oversampling; it is not an unbiased pooled accuracy estimate. Fields
absent in history remain covered by synthetic unit cases.

## Direct judgments and two improvements

| Local event | Judgment | Action |
| --- | --- | --- |
| 43450 | Body characters are identical; line flattening retains the interior heading on one side only after old normalization | Compare compact original text as well as heading-stripped bodies |
| 51213, 53620, 54040 | Same proposal text with flattened headings; other consultation fields are genuinely new | Remove proposal projection, preserve mixed event |
| 51876, 55088 | Space before `(정부)` does not change title or sponsor identity | Normalize only whitespace immediately before an existing opening parenthesis |
| 52264, 52242 | Prefix heading addition plus flattened interior heading; body characters unchanged | Compare prefix-only-stripped layouts without deleting interior headings |
| 44725 | Large proposal suffix disappears, including oversight/penalty provisions | Preserve; do not equate truncation with presentation noise |
| 5219 | Article reference gains an additional item | Preserve |
| 5179 | Residence/ownership wording changes | Preserve |
| 45101, 42794 | Fullwidth question mark versus list separator likely reflects extraction corruption | Retain conservatively; punctuation equivalence requires source-level evidence |
| 46168, 51892, 50846 | Spelling/grammar corrections appear low-significance, but lexical replacement also covers substantive changes | Retain; no speculative typo dictionary or similarity threshold |
| 50239, 50247, 54807, 56764 | Assembly/term/kind information is added or lost, not merely reformatted | Retain as ambiguous metadata, not certified legal significance |
| 41809, 42421 and suppressed holdouts | Only heading/whitespace or the two already verified committee aliases differ | Keep suppressed |
| Lifecycle and consultation ending samples | Source deletion and false-to-true ending are meaningful workflow transitions | Preserve |

Revision 4 keeps numeric-token, missing-value, empty-body, unknown-field,
identity, institution, negation, punctuation and incomplete-context safeguards.
No source gate, queue, digest, archive, event/hash or deployment behavior changes.
The final 40 holdouts exposed no additional deterministic presentation rule;
this is a stopping criterion for this audit, not a claim of perfect significance.

## Full-history paired proof

| Eligible-source changes | Deliver | Suppress |
| --- | ---: | ---: |
| Revision 3 baseline | 27,149 | 3,578 |
| First revision-4 pass | 26,922 | 3,805 |
| Final revision 4 | 26,921 | 3,806 |

- **228** additional suppressions, **298** mixed events preserved.
- 526 events lose a noisy projection: 510 proposal fields and 16 title fields.
- Every removed field is independently checked against exact character/numeric
  equality or prefix/parenthesis whitespace rules. No new deliver decisions,
  no previously suppressed event revived, no other visible field removed.
- Pure-filter non-creation total across all sources: **31,869 -> 28,057**,
  removing 3,812 (11.96%). Existing excluded sources account for 1,142 events;
  current eligible-source result is **30,727 -> 26,921** (12.39% removed).
- Including unchanged creation records: 51,550 retained history events.

These are policy outcomes, not actual delivered-message counts, and not a
lawyer-adjudicated legal-effect dataset. Residual OCR/typo/session/backfill
ambiguity is visible in samples; the filter deliberately favors avoiding loss.

## Regression and reproduction

- Original 166 unit tests passed before editing.
- Four new tests failed against revision 3 before implementation (173 passed).
- Final unit policy: 181 tests; transport fixture scenarios: 86 tests.
- Full backend: 131 suites / 1,988 tests passed, using localhost test receivers.
- Both TypeScript compilers, script checks, ESLint, guideline and diff checks pass.
- Copy-only rollback restores revision 3 and exactly reproduces every baseline
  event decision and the input digest; working revision 4 remains installed.

Artifacts and exact commands are in
`_workspace/notification-policy-human-audit-20261212/VERIFICATION.txt`.
`samples.json`, `round2-samples.json`, `risky-proposals.json` and
`round3-samples.json` retain local review material; `paired-audit.json` proves
all changed event IDs and preservation assertions. No raw corpus is added to Git.

Related: [delivery integration](delivery-integration.md),
[local-history refinement](local-history-refinement.md).
