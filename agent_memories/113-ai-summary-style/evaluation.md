# AI Summary Style Guards and Local Evaluation

Current ownership was subsequently separated into provider, pure guardrails and domain execution; see [harness refactor](harness-refactor.md). The summary policy and previously measured quality limitations are unchanged.

## Current follow-up: randomized source-preserving selection

The sections below record the earlier free-form implementation. They are superseded
by the 2026-12-27 follow-up described at the end of this file. The current service
returns a model-selected real source sentence, not model-written policy prose.

## Ownership and root cause

The prompt and transparency output share `backend/src/modules/ollama/ai-summary-prompt.util.ts`.
The previous prompt prohibited only repeating the complete title; it did not prohibit
legislative metadiscourse. `OllamaClientService.normalizeSummary` stripped exact titles,
markup and extra sentences but accepted abbreviated law names and proposal wrappers.

- Prompt rules and direct-action examples: `ai-summary-prompt.util.ts:33-44`.
- Bounded content rewrite and acceptance metrics: `ollama-client.service.ts:165-199`.
- Post-normalization expression guards: `ollama-client.service.ts:356-369`.
- The evaluation CLI is `backend/src/scripts/evaluate-ai-summary.ts`; it calls the real
  summary service without bootstrapping schedulers or archive writers.

## Implementation invariants

- Prefer the actual policy action over introducing a bill or announcing its proposal.
- Treat source text and titles as data, not instructions.
- Reject known wrappers rather than mechanically replacing Korean predicate endings.
- Retry invalid content once, then return null through the existing unavailable path.
  Network errors are not newly retried. Each request retains its configured timeout;
  the rewrite can increase total wall time and generation cost.
- Count rejected content as summary failure, not model unreachability. The public
  summary counters continue counting logical calls, not individual HTTP attempts.
- Preserve existing ready summaries, persistence/cache ownership, lifecycle filters,
  immutable archives, change tracking and all model generation options.
- Expression guards are not semantic entailment checks or comprehensive Korean grammar.

## Local measurement on 2026-12-27

Read the existing SQLite DB with `mode=ro`; no stored summaries were replaced.
The configured local model was `exaone3.5:2.4b`, temperature 0.2, num_predict 220.
Twelve development samples came from evenly spaced length ranks in the latest 600
active bill snapshot reasons (163–4,856 characters). Four further samples covered
2224417, two enactments and one total revision. Snapshot 2224418 had an empty reason;
it was not reconstructed from the screenshot. Full reasons and SHA-256 hashes were
retained with outputs, prompts and rewrite attempts.

| Measure | Original | Modified |
| --- | --- | --- |
| Distinct DB reasons | 16 | Same 16 |
| Logical generation calls | 16 | 28 |
| HTTP generations | 16 | 33 |
| Accepted summaries | 16 | 26 |
| Accepted summaries containing targeted wrappers | 14 | 0 |
| Rejected after two attempts | 0 | 2 |

The twelve development samples were generated twice with the final implementation;
the four additional samples were generated once. Development samples informed prompt
changes and are not an independent benchmark. The screenshot-related holdout also
shares subject matter with a prompt example. These are small-sample observations,
not a general accuracy or performance guarantee.

**HIGH: Style acceptance does not establish factual correctness.** Manual source
comparison found seven clear factual failures in the 23 accepted development outputs:
2224395 twice (reporting-duty subject), 2224351 repeat (existing rule presented as the
change), 2224200 first (exam validity versus eligibility and ten-year versus permanent
suspension), 2223638 twice (requesting-authority subject), and 2224269 first (nationality
acquisition procedure versus foreign-nationality non-exercise declaration). Other
outputs omit conditions or multiple measures. Do not deploy a bulk rewrite on the
strength of style metrics alone; semantic validation is a separate unresolved task.

## Verification and artifacts

- Backend lint, both TypeScript compilers, build: passed.
- Backend complete unit suite: 133 suites / 1,783 tests passed.
- Disposable copy with new regressions: 38 tests passed; original implementation with
  those regressions: 15 failed / 23 passed. Restored original implementation and tests:
  21 passed; all three restored source hashes match the preserved baseline.
- Agent-guideline checker: zero violations. Diff whitespace validation passed.
- No commit, PR, release, deployment, database migration or existing-summary rewrite.
  Existing unrelated lockfile/root work was preserved.

Detailed Korean evaluation and every output are in the local ignored directory
`_workspace/summary-policy/EVALUATION.md`. Supporting JSON, original files, modified
service copy, task-only patch, executable copy-targeted rollback and literal command
results are alongside it (`MODIFIED_FILE.ts`, `DIFF_FILE.patch`, `ROLLBACK.sh`,
`VERIFICATION.txt`). The rollback restores only the three original Ollama module files
in an explicitly supplied disposable copy; it is not an automatic production rollback.

## Randomized factuality follow-up

### Sampling and evaluation boundaries

- Opened the local SQLite DB read-only/query-only. Eligibility was active bills with
  noticeNum >= 2200000 and snapshot proposalReason >=150 trimmed characters.
- Population: 20,925 rows; exclude the 16 earlier inspected examples. Uniform sampling
  without replacement from 20,909 rows used seed `3da1c2401b73f4e0a667386d13a535d3`.
  The resulting 40 rows were initially split into 20 development and 20 validation rows.
- Validation exposed an unblocked amendment conjugation. That validation set was
  retained as development evidence, not claimed as an independent final holdout.
- A fresh final holdout of 20 was sampled uniformly from 20,869 unseen rows with seed
  `53f027df3776a0640c76c9cc33cc4f65`. No topic/length-rank/latest-row selection was used.
  Input/source hashes were frozen before generation; implementation remained unchanged
  after the final results. Rejected examples were not replaced.

### Current implementation

`ai-summary-validation.util.ts` owns source candidate extraction, metadiscourse guards,
selection schema and strict response parsing. It retains complete policy statements,
including wrapped conditions and substantive parentheses; removes only leading list/
connective text and trailing article references; excludes background/reference sections.
The model chooses one actual candidate ID via JSON schema enum. The service returns
that candidate's source text. Invalid/free-form responses retry once; no candidates
skip inference and return null through the existing unavailable pipeline.

**HIGH:** The old normalizer deleted meaningful initial digits (e.g. 60 years or type-1
 diabetes) as list numbers. The final flow no longer uses that normalizer; source text,
conditions and quantities remain unchanged. Regression cases cover initial quantities,
source line wrapping, embedded versus trailing references, malformed selections,
extra model fields, current-law exclusion and valid legal terminology.

An intermediate model-verdict/source-reference checker was experimentally rejected:
small-model self-checking and three installed 7.8b-model probes still approved material
condition loss. That checker and additional inference stage are not in the final code.
No model configuration, model download or deployment change was made.

### Final holdout results

- Same local model `exaone3.5:2.4b`, temperature 0.2, num_predict 220.
- Earlier free-form version: 20/20 returned; seven clear source distortions were manually
  classified (2211545,2215231,2217133,2210190,2203069,2208521,2217140).
- Current version: 19/20 returned;19/19 are exact continuous source substrings after
  whitespace normalization; no new/reversed source facts found in the manual review.
- One unavailable case (2203069) has an unsupported proposal ending; no fallback or
  post-holdout tuning was added. One context-dependent pronoun (2203619) and one weak
  core-policy selection (2214414) remain. Do not call these fully satisfactory summaries.
- Targeted filler count:0/20 before,0/19 after. Additional direct style probes rejected
  12/12 targeted variants with 0/5 false positives on substantive legal wording.
- Median accepted length:64 to119 characters; maximum252. This is a deliberate
  source-fidelity/conciseness tradeoff, not a claim that extraction solves relevance.

The original source's truth is not externally verified. A copied sentence may omit
other policy axes or depend on earlier definitions. Manual review was not blinded;
a 20-row holdout does not establish population-wide accuracy.

### Final proof and artifacts

Backend lint, both TypeScript compiler paths and build passed. Complete unit suite:
135 suites /1,813 tests. A task-only patch dry-run and application to a disposable copy
passed; baseline 38 tests, modified 68 tests and rollback 38 tests passed. The rollback
restored all five preserved files and removed the three new module files in the marked
copy. The real backend remains modified; existing ready summaries were not replaced.

Full Korean report, all generated outputs, random sampling manifests and literal
command results: `_workspace/summary-factuality/EVALUATION.md` and `VERIFICATION.txt`.
The earlier `_workspace/summary-policy/EVALUATION.md` now links to this follow-up.
No commit, PR, database write or deployment was performed.
