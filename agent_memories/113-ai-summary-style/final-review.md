# AI summary final review and independent holdout

## Review delta

The cumulative Ollama transport / pure guardrails / bounded execution / consumer DI split was reviewed. The review changes only `backend/src/modules/ai-summary/ai-summary-source.util.ts` and its spec relative to the pre-review snapshot. Fourteen new regressions cover expanded proposal endings, connective boundaries and dangling punctuation, numeric lists versus dotted dates, filler endings versus substantive bill-submission conditions, explicit proposals mentioning current law, and subdivision citation suffixes. Preserve actual nouns such as `이에스지`, quantities, dates, conditions and substantive parentheses.

## Evidence

- Full backend Jest: 139 suites, 1,851 tests; vendor tests: 3. Lint, dual compiler checks including scripts, build passed.
- Related tests: pre-review 130; modified copy 144; rolled-back copy 130, all 11 suites passed. Restored hashes matched. Workspace remains modified.
- Temporary SQLite consumer integration: two selected contentId/chain-reason cases passed; twelve others filtered. This is not a full E2E run.
- Fresh random DB samples: 30 diagnostic reasons, then 20 independent final holdout reasons after freezing 17 source/test hashes. Seeds, populations, exclusions and input hashes are saved. RNG replay against the read-only DB verified all 50 distinct inputs.
- Actual local `exaone3.5:2.4b` selection: final 18/20 returned before and after review; all 18 final outputs are whitespace-normalized source substrings; final metadiscourse guard flags zero.

## Remaining limits

Final holdout was not used for further tuning. Notice 2210175 combines current-law background and proposal without an explicit connective, so the conservative background filter rejects it. Notice 2209470 uses an unsupported `(안 법률 제20751호 …)` citation suffix. Both return no candidate rather than free-form generation. Some accepted sentences remain long or context-dependent, one retains `아울러`, and one selects only a single policy axis. Source fidelity is not population factual accuracy or comprehensive core-policy coverage.

The diagnostic output files predate final coverage fixes. The earlier exact replay in [harness-refactor.md](harness-refactor.md) described pre-review extraction behavior, not parity after these intentional fixes. The root lockfile and unrelated WIP were preserved; no ready-summary/cache rewrite or deployment occurred.

## Artifacts

Detailed Korean report, actual outputs, literal command evidence, hash manifests and copy-only executable rollback live under `_workspace/summary-final-review/`: `REPORT.md`, `VERIFICATION.txt`, `holdout-after.json`, `audit.json`, `DIFF_FILE.patch`, `MODIFIED_FILE.ts`, `ROLLBACK.sh`.

## Residual-fix follow-up

[Residual fixes](remaining-fixes.md) repairs both no-candidate cases from this review, connective/subheading handling and known detail-selection gaps. It adds 20 regressions and records a new independent final holdout, including the remaining five input blocks and representation/length limits. The measurements above remain historical.
