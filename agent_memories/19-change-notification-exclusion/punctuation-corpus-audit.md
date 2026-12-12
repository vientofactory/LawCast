# Full-Corpus Punctuation Audit and Filter Refinement

## Read-only corpus census

The local DB contains 23,493 immutable archive records for 23,493 distinct
notice numbers and 55,362 change events / 333,592 detail rows. Every archive's
15 persisted text/metadata fields and every historical detail side were scanned.
The latest proposal text for each notice was reconstructed in chain order;
immutable archive text was not confused with the latest historical state.

The proposal Unicode inventory additionally enumerates every non-ASCII,
non-modern-Hangul character and unexpected ASCII control. This distinguishes
legitimate punctuation from characters that merely look unusual. In particular,
`ㆍ` is Unicode category Lo, not Punctuation; it is counted explicitly when
measuring punctuation-loss pairs.

| Finding | Immutable archive | Reconstructed latest history |
| --- | ---: | ---: |
| U+FF1F `？` | 55 occurrences / 14 proposals | 216 occurrences / 62 proposals |
| U+2592 `▒` | 122 occurrences / 78 proposals | 122 occurrences / 78 proposals |
| U+0001 | 2 occurrences / 2 proposals | 2 occurrences / 2 proposals |
| U+FFFD replacement character | 0 | 0 |

History contains 325 after-value `？` occurrences across 99 detail rows and
109 before-value occurrences across 37 detail rows. These are detail-side
measurements, not distinct bills/events or proof that every question mark is bad.
No other scanned archive field contained the initially investigated replacement
markers. Calendar separators and ordinary quote characters are not called corrupt.

## Observed character-loss correspondences

Alignment ignores headings/whitespace only for exploratory counting; production
policy and the independent paired audit apply stricter, separate guards.
Operation counts are local alignment operations, not suppression counts. Event
sets overlap across glyphs and must not be summed as distinct events.

| Before -> after | Operations | Distinct events |
| --- | ---: | ---: |
| `ㆍ` -> `？` | 122 | 40 |
| `？` -> `ㆍ` | 98 | 32 |
| `‧` -> `？` | 41 | 10 |
| `․` -> `？` | 27 | 11 |
| `⋅` -> `？` | 26 | 4 |
| `･` -> `？` | 4 | 3 |
| `·` -> `？` | 1 | 1 |
| `｢` / `｣` -> `？` | 9 each | 5 each |
| `⌜` / `⌟` -> `？` | 1 each | 1 each |
| `？` -> `｢` / `｣` | 1 each | 1 each |
| Empty -> `？` | 4 | 2 |

Examples include `출자ㆍ출연`, `심의‧조정`, `유포․재유포`,
`소재⋅부품`, `출산･양육`, `재학생·교직원` and paired law-title quotes.
The apparent loss mechanism is many-to-one: `？` does not identify its original
character, so replacing every question mark with a dot is incorrect.

`▒` is different: the archive contains `R▒D` 101 times, `M▒A` 15 times,
`O▒S`, `E▒C`, `T▒G`, `유▒주` once each, plus two space-delimited occurrences.
Existing nonempty historical pairs retain the same corruption; they do not
establish a clean counterpart. Checked stored HTML also contains `R▒D` in
several records. No blanket ampersand repair or shade deletion is justified.
The two U+0001 controls occur at the end of first-recorded proposals; neither
has a nonempty correction pair. Both marker classes remain conservative.

## Policy revision 5

Only `proposalReason` gains the new `observed_punctuation_loss` decision:

1. Existing input/body/length guards and exact numeric-token checks run first.
2. Texts must match exactly after an existing heading/layout normalization,
   except for aligned, observed glyph losses. No insertion/deletion or lexical
   substitution is accepted.
3. An observed separator may become U+FF1F only between Hangul characters.
   Dot operator `⋅` additionally requires at least two Hangul characters on
   either side, preserving single-character mathematical variables.
4. Law-title quote losses require the matching `｢...｣` or `⌜...⌟` pair,
   both damaged positions, and a preserved title ending in `법`, `법률` or
   `법률안`. Other quote families and partial/mismatched pairs remain visible.
5. Every difference in a comparison must follow the same loss direction;
   reverse restoration is accepted, mixed opposing damage is retained.
6. ASCII question marks, unrelated punctuation, numeric separators, math
   expressions, unknown markers, word changes and all other fields remain
   outside this equivalence rule.

This is a bounded evidence-based heuristic, not proof that arbitrary punctuation
changes are legally insignificant. Normal U+00B7 `·` and U+30FB `・` are not
added to the loss set because this corpus does not establish their U+FF1F loss.
The former v4 test retaining `본문 ‧ 조문` versus `본문 ？ 조문` is moved to
presentation cases under the explicit new rule; it is not deleted. Negative
punctuation controls remain and are expanded.

No archive/source text, detail values, event/hash chain, database schema, source
admission gate, queue or transport implementation was changed. Records remain
available; the change projects notification fields only.

## Whole-history paired outcome

Input digest remains
`4cea13f37bc98e6c74c8ae477b67be2fd78a9bd84830ab81b5ec6381e43cbd46`.

| Eligible source changes | Deliver | Suppress |
| --- | ---: | ---: |
| v4 | 26,921 | 3,806 |
| v5 | 26,875 | 3,852 |

- 46 additional events are suppressed; 56 mixed events remain deliverable.
- Exactly 102 proposal-field projections are removed; no other field is removed,
  no prior suppressed event revived, all numeric tokens remain unchanged.
- All-source non-creation outcome: **31,869 -> 28,011**, removing 3,858.
- Existing source exclusions remain 1,142 events. Creation events remain 23,493.
- These are replay decisions, not actual sent-message counts.
- An additional arithmetic guard retains event 51692's proposal projection;
  other metadata still makes that event deliverable. Aggregate send counts are
  unchanged versus the first pass, but its projected fields are not identical.

## Verification and limits

Original v4 passes 181 policy tests. New cases initially produce nine failing
regressions; final v5 passes 216 policy cases. Eleven new transport fixtures
cover all observed separator forms, both quote families/restoration, real amounts,
unknown question insertion, and mixed consultation endings.

All changed projections are independently verified in a Python audit, including
heading/number/quote/context bounds and preservation of previous suppressions.
Full backend regression, compiler/build/lint/guideline checks and copy-only
rollback results are recorded in
`_workspace/notification-policy-punctuation-20261212/VERIFICATION.txt`.
`scan.json`, `unicode-inventory.json`, `other-anomalies.json` and
`shade-evidence.json` preserve the read-only census. Complete raw bodies stay
local in ignored artifacts, never tracked in Git.

The census covers this local snapshot, not a new production export. It identifies
observed corruption patterns but does not repair missing original characters or
certify every semantic difference. Unknown/mixed/lexical changes remain visible.

Related: [manual sample audit](manual-sample-audit.md),
[delivery integration](delivery-integration.md).
