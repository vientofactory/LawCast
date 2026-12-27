# Backend summary behavior-preserving refactor

## Scope and structure

Reviewed all 18 tracked and 12 untracked initial backend change paths. Kept the unrelated pre-existing lockfile hash intact. The current refactor changes five original files and adds one style utility: three production and three test paths.

- Moved metadiscourse rule ownership to `backend/src/modules/ai-summary/ai-summary-style.util.ts`, compiling rules once. Preserved the existing export from `ai-summary-source.util.ts`.
- Named pure segmentation, cleanup, eligibility and section-selection steps without changing regexes, ids, ordering, source text or section preference.
- Consolidated retry/default consumer result assembly and resolved-source inference/response logging in `SummaryGenerationService`. Kept source precedence and distinct exception boundaries unchanged. In particular, no-content-id chain lookup errors still propagate while content-id chain errors become unavailable; this is characterization, not a new failure-handling policy.
- Existing raw client, bounded domain executor, pure output guard, health projection, module DI, public transparency and evaluation CLI already fit their ownership; retained them rather than creating interfaces/services or churning imports.

## Proof

- Frozen baseline related tests: 11 suites / 164 tests passed. Nine added characterization cases passed before and after product changes: identical 2 suites / 94 tests. Final related tests: 11 / 173.
- Read-only DB corpus: 186 prior reasons + 512 genuinely random new reasons, population 20,739, seed `3195a840f0b10484a107ca2dd1a1837d`. RNG replay and all input hashes verified.
- Exact old/new source candidate ids/text/order, complete prepared prompt/schema, retry prompt and output decisions matched on 698 inputs. Saved actual provider responses from the preceding final 30 retained 25 accepted / 5 blocked. Existing backend Jest and both compilers in strict mode passed the 700-test comparison before and after. No fresh model inference.
- Full backend: 139 suites / 1,880 tests plus vendor 3 passed. Lint, API/native checks including scripts and build passed. Two selected temporary-SQLite consumer tests passed, twelve filtered; not full E2E.
- Copy patch/rollback: 173 modified -> 164 restored tests, all 11 suites passed. All 371 snapshot source hashes restored; extracted style utility removed. Real workspace stays refactored. All 372 final source hashes frozen.
- Initial comparison harness errors in null fixture expectation and regex discovery were fixed before production changes, preserving the original failed log. No production assertions or runtime paths were weakened.

## Unchanged limits

This is safe-refactor, not a quality feature change. The preceding final holdout's five input blocks and abstraction/multiple-policy-axis/length limitations remain exactly as measured in [remaining-fixes.md](remaining-fixes.md). Source/response equivalence on the corpus is not a proof for all inputs or improved model factual accuracy.

No DB/cache rewrite, dependency installation, commit or deployment. Detailed Korean report, immutable snapshots, exact commands/hashes and copy-only rollback are under `_workspace/summary-safe-refactor/REPORT.md`, `VERIFICATION.txt`, `audit.json`, `CONTRACT.md` and associated logs.

## Publication review on current main

The source changes were applied unchanged to backend main `216aed03ac3751b4f5bbf223a5115351fa950594` in an isolated worktree, preserving unrelated local work and dependency updates. Patch version 4.2.1 changes only package/lock version metadata. Published source commit: `3c6b5d2adb7c39411966de461539252dd01188a8`; [backend PR 277](https://github.com/vientofactory/LawCast-Backend/pull/277) targets main.

Pinned npm 11.13.0 installation, lint, dual compiler checks and build passed on that tree. CI unit runner: 141 suites / 1,923 tests; full deterministic integration runner: 6 suites / 47 tests with real local Chromium, temporary SQLite and HTTP fixtures; neither runner skipped cases. The exact 700-test source/prompt/schema/response comparison also passed against the publication tree. The first isolated unit run lacked the CI-pinned sibling semantic contract; after checking out `4c0e9bbb2b4acec156230d2ae997ed11b07e97bd`, the entire unit suite passed without changing assertions.

The backend commit was signed and verified against approved primary fingerprint `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1` and signing subkey `04B8807C90356AD507038C9B5833CA6C4D52602A`. Remote checks are tracked on the PR for this exact head. This documentation PR does not advance submodule pointers, merge main or deploy services. Earlier model-quality and behavior limits are unchanged.
