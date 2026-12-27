# AI summary residual extraction and selection fixes

## Behavior and ownership

The raw Ollama client, pure guardrail, bounded execution and domain consumer split remains intact. Four files changed relative to the preceding final-review snapshot: source extraction, prompt/transparency policy and their specs. Twenty regression cases were added.

The extractor now preserves complete contrasted current-law/proposal sentences; supports enacted-law-number article suffixes; removes standalone additive connectives; preserves leading list markers during splitting and avoids joining nominal subheadings to policy text; prefers valid reason-section proposals over individual main-content clauses, falling back when the reason contains only background; and rejects amendment conjugations while preserving the noun `개정해설서`. The selection prompt prioritizes policy coverage and factual conditions before brevity.

## Evidence

- Known cases: actual 21/23 -> 23/23 returns. Notices 2210175 and 2209470 no longer lack candidates. Notice 2218243 includes both consultation and committee formation; 2200301 includes price-support introduction; 2202184 no longer prepends a subheading. These development outputs predate the last conjugation-only filter fix.
- First fresh random 30: a conjugation escape in 2201154 led to an extra filter fix. This set was reclassified as diagnostic, with original outputs and frozen hashes retained. It is not final holdout evidence.
- A separate final 30 excluded all 156 earlier IDs. Seed `b0d4b9b5430e6ade6c8475a0bc7ba5ac`, population 20,769. Actual local `exaone3.5:2.4b`: 25/30 before and after; all 25 final outputs are normalized source substrings, with zero metadiscourse guard flags. Five no-candidate inputs were blocked before model calls. No tuning followed the final holdout.
- Full backend: 139 suites / 1,871 tests plus vendor 3 passed. Lint, API/native compiler checks including scripts, build passed. Two selected temporary-SQLite consumer integration cases passed; twelve were filtered, not full E2E.
- Copy proof: 144 baseline tests -> 164 modified -> 144 after rollback, all 11 suites. Four restored hashes match the snapshot. Initial localhost EPERM was resolved by rerunning the isolated snapshot with local binding permitted; no assertions were weakened.
- Read-only DB RNG replay verified 60 distinct fresh random reasons and 23 known inputs; 17 final source/test hashes frozen; existing lockfile unchanged.

## Remaining limits

Final holdout no-candidate IDs: 2215908 (bill-introduction subject), 2203332 (citation without `안`), 2216295 and 2201221 (amendment wording blocked), 2210063 (bare article citation plus unsupported ending). The reason-section preference can choose a vague overview (2207119) instead of a concrete detail. Multiple independent proposal sentences can still omit policy axes (2200199, 2208167, 2200689). Mean final length 126.5 -> 127.6 characters, max unchanged at 234: this is not a general brevity improvement. Source corruption is not guessed away. Source fidelity is not global factual accuracy or comprehensive policy coverage.

## Artifacts

`_workspace/summary-remaining-fixes/REPORT.md`, `VERIFICATION.txt`, `audit.json`, `guard-audit.json`, generated JSON/logs, original/final hashes and copy-only rollback contain the evidence. Actual workspace remains modified. No DB/cache rewrite, dependency installation, commit or deployment occurred. This supersedes the remaining-case status in [final-review.md](final-review.md), not its historical measurements.

## Behavior-preserving follow-up

[Safe-refactor](safe-refactor.md) reorganizes style/source stages and consumer duplication without changing the measured policy. Exact parity covers 698 DB inputs including this final holdout, and saved actual responses retain 25 accepted / 5 blocked. Earlier source hashes are historical; the current structure has its own frozen hashes and copy-only rollback evidence.
