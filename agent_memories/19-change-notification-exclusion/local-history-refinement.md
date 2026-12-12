# Local History Refinement of the Independent Notification Policy

## Evidence and scope

The existing local SQLite snapshot was read without remote access or writes.
The replay covers **55,362 events and 333,592 detail rows**, through event ID
`56971`. It includes 23,493 creation events to reconstruct each notice's state;
31,869 non-creation events are evaluated. The comparison uses the same pinned
input digest for the previous prototype and the refined policy:

`4cea13f37bc98e6c74c8ae477b67be2fd78a9bd84830ab81b5ec6381e43cbd46`

Events are ordered by notice number and chain height. The previous after-values
form the next before-state; changed fields use the event's authoritative
before-values. There were **zero conflicting baseline overlays** in this corpus.
No latest immutable archive row is substituted for a historical state.

The replay separates existing excluded backfill sources from eligible sources.
Historical run-level suppression and actual delivery receipts are not recovered,
so the counts below are policy outcomes, not delivered message counts. The
corpus is a local snapshot, not a fresh production export or an independently
labelled legal-significance dataset.

## Findings and bounded changes

### Exact committee label pairs

Only two repeatedly observed short/full pairs are treated as equivalent:

- `재정경제기획` and `재정경제기획위원회`.
- `기후위기 특별` and `기후위기 특별위원회`.

They account for 393 `committee` and 424 `contentCommittee` field projections.
The lookup is an explicit Map, not generic suffix stripping or a fuzzy alias
rule. It does not equate a ministry with a parliamentary committee, or equate
`기후에너지환경` with `기후에너지환경노동위원회`.

### Session structure

Real records include `제437회 국회(임시회)` and
`제22대(2024~2028) 제437회`. The parser now understands the assembly, term years,
session number and regular/extraordinary kind separately. A display-only
`국회` marker can be ignored when all actual components are the same.

Missing or added components are still delivered as `session_information_changed`;
explicit conflicts are substantive. No assembly or session kind is inferred
from the session number, current date or notice key. All 1,571 historical
session-information differences remain visible rather than being erased by
extracting only the session number.

### Retained ambiguous differences

The historical title changes often add or remove sponsor decorations. The corpus
did not establish the independent, stable identity contract needed to remove
that information confidently. No new title-decoration suppression was shipped.
Likewise, punctuation relocation across article-reference parentheses, institution
changes, proposer changes, actual period changes and proposal numeric differences
remain deliverable.

Lifecycle event direction now uses the same trimmed labels as field comparison,
avoiding a generic status change when a known state has surrounding whitespace.
The pure result is stamped `policyVersion: 2`, including incomplete-input fallback.

## Paired replay outcomes

For 30,727 events from eligible sources:

- Previous prototype: 27,488 deliver, 3,239 suppress.
- Refined prototype: 27,149 deliver, 3,578 suppress.
- **339 additional events** contain no remaining meaningful change.
- **89 mixed events remain deliverable**, with committee display noise removed.
- Together, **428 distinct events** have one or both committee fields projected
  out; the 817 field projections must not be counted as 817 suppressed events.

The paired audit validates every removed field against the two exact observed
label pairs. No other field is removed, no prior suppressed event is newly
allowed, and every previous semantic event remains present. Existing excluded
source outcomes are unchanged.

It also verifies that all previously substantive non-committee field decisions
remain visible and deliverable: proposal text 705, notice-ending state 21,243,
lifecycle 884, subject 924, proposer 13 and notice period 8. These are mechanical
field-decision counts, not assertions that each difference changes legal effect.

## Regression proof and implementation boundary

The prior prototype passes its original 137 tests. Against the final expanded
spec it fails 10 tests, confirming the refined behavior is actually exercised.
Tests cover both alias directions, unknown suffix pairs, ministry/committee
confusion, full versus partial session information, malformed/reversed terms,
assembly/kind conflicts, whitespace-separated numeric tokens, retained title
identity changes and normalized lifecycle direction.

The working policy remains independent. No append, dispatch, channel, hash,
canonicalization, database schema or production setting has been changed.
The existing source gates and delivery mechanisms are not duplicated here.

Reproduction artifacts are under
`_workspace/notification-policy-refinement-20261211/`:

- `replay.ts`: read-only, pinned, chain-context replay using the actual policy.
- `baseline-pinned.json` / `modified-replay.json`: aggregate counts, reasons,
  bounded metadata samples and per-event decisions; complete proposal bodies
  and proposer identities are not exported.
- `paired-audit.json`: same-input digest and field/event preservation assertions.
- `VERIFICATION.txt`: exact commands, final test/coverage/gate results, before/after
  hashes, the original-to-refined patch and independent-copy rollback proof.

Rollback restores the previous prototype and its spec rather than deleting them:
these were pre-existing uncommitted files at the beginning of this refinement.

Final validation: 164 independent tests passed; branch coverage 95.4%, line
coverage 99.44%. Both strict compilers, lint and build passed. The complete
backend regression passed 130 suites / 1,885 tests with local test socket access.
Generic suffix stripping fails one regression; lossy session-number-only parsing
fails ten. Independent-copy rollback reproduces every baseline corpus outcome
and restores the original uncommitted module/spec hashes, while the working
refinement stays in place.

Subsequent [delivery integration](delivery-integration.md) connects the policy and documents policy version 3, local receiver tests and shutdown-drain corrections.
