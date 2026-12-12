# Notification policy cognitive-complexity refactor

## Scope and measured limit

Only the private implementation in `backend/src/modules/notification/change-notification-policy.ts` was refactored. No project override or Biome config was found: hard limit 15, extracted/touched target 10. The public entry point and policy version 5 remain unchanged.

## Before and after

| Function | Before | After |
| --- | ---: | ---: |
| `decide` | 72 | 6 |
| `semanticEvents` | 70 | 4 |
| `sameObservedPunctuationLoss` | 24 | 1 |

## Extracted private functions

| Function | Score |
| --- | ---: |
| `damagedLawQuotePositions` | 4 |
| `isObservedSeparatorAt` | 3 |
| `matchesPunctuationLoss` | 9 |
| `decideBoolean` | 4 |
| `decideNoticeNumber` | 4 |
| `decideCommittee` | 3 |
| `decideProposalReason` | 7 |
| `decideSessionDifference` | 2 |
| `decideTypedValue` | 8 |
| `decideDeletionTimestamp` | 5 |
| `decideTitle` | 2 |
| `decideLifecycle` | 3 |
| `decideIdentifier` | 1 |
| `decideDisplayText` | 2 |
| `appendExplicitSemanticEvent` | 9 |
| `appendDoneSemanticEvent` | 4 |
| `appendTargetSemanticEvent` | 2 |
| `appendDetailSemanticEvents` | 7 |
| `appendLifecycleSemanticEvents` | 8 |
| `classifySnapshotConsultation` | 4 |
| `appendConsultationSemanticEvents` | 9 |

All extracted functions are at most 9. `snapshotConflict` remains unchanged at 11 (already below the hard limit); the unchanged public evaluator remains 9.

## Structural changes

- Split field comparison into the existing field responsibilities, retaining the switch, case order, result literals and validation order.
- Split punctuation matching into paired-quote detection, separator context and one-direction matching; retain short-circuit order and exact glyph/regex sets.
- Split semantic event accumulation into explicit type, detail, lifecycle and consultation stages. Preserve Set insertion order and event priority; flatten only the consultation guards.
- No database, sender, queue, shutdown, source gate, API or dependency-manifest changes. No scoring-driven changes outside the policy file.

## Behaviour lock

- AST audit: literal/regex multiset and public exports/signatures identical; all 14 previously under-limit functions unchanged.
- Full local history replay: 55,362 events / 333,592 details, 31,869 non-creation decisions exactly equal, including reasons, field/event ordering and policy version. Eligible deliver/suppress remain 26,875/3,852.
- Original and refactored pure policy both pass the same 216 tests.
- Full backend regression: 131 suites / 2,034 tests pass; source assertions were not changed.
- All E2E discovery: 8 suites / 51 tests pass; 2 existing opt-in suites / 7 live Ollama/Web Push assertions remain unrun.
- Build, whole-backend ESLint, both isolated strict compilers and guideline/diff checks pass.
- No new suspected functional bug was identified in this refactor. Existing conservative handling is preserved rather than repaired.

## Scorer and reproduction

`node /Users/doyeonkim/.agents/skills/cognitive-complexity/scripts/score.mjs --threshold 15 --explain backend/src/modules/notification/change-notification-policy.ts`

Raw scorer tables and all increments: `_workspace/notification-policy-refactor-20261212/before.md` and `after.md`. Exact command/output/rollback evidence: `VERIFICATION.txt` in the same directory. Original source hash and independent-copy rollback are preserved there.

The scorer dependency was missing and installed once via the skill-prescribed npm ci in the external skill directory; project package manifests were not changed.
