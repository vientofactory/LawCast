# Rate-limit correction and measured frontend traffic

## Candidate and invariants

Implemented locally on 2026-12-08 after the [investigation](findings.md).

- Backend branch: `codex/rate-limit-window`, baseline `ee583591feb6196a7cdb2f0e10721e6d92b69ff3`.
- Frontend branch: `codex/rate-limit-experience`, baseline `0f3642791a8bd8b1079301e6685dd32c11e22be2`.
- No authored commits, push, merge, release or production changes for this correction.
- Preserve IP attribution, read/write and discussion-scope separation, process-local serialization, failure behavior and numeric limits.
- Shared `backend/src/utils/fixed-window-rate-limit.ts` owns fixed UTC minute accounting for both services. Keys gain `:window:<epoch-minute>`; stored count TTL ends at the same boundary, and cooldown is its remaining seconds rounded up. Cache reads crossing a boundary are re-evaluated. Old keys expire naturally; rollout starts a fresh budget under the new key format.
- Fixed-window limits deliberately allow a budget on each side of a minute boundary; this is not a sliding-window guarantee. Cross-process Redis admission was not newly made atomic; the existing single-process queue guarantee is preserved.
- Standard 60/minute, expensive 30/minute, discussion reads 300/minute/scope and writes 10/minute remain unchanged.

## Test isolation

`frontend/scripts/isolate-playwright.ts` snapshots source and dependencies into a disposable directory. It excludes developer environment files, Git metadata and generated/build/report outputs. Clone-on-write copies fall back to normal copies where unsupported; they are not hardlinks. Relative dependency symlinks are preserved.

`run-playwright.ts` runs the configured matrix there and writes reports back to the original report directory. It cleans up on normal success/failure and retains nonzero propagation. The unit fixture proves distinct dependency inodes, preserved relative links, credential exclusion, independent generated env and cleanup. The tracked frontend hook remains active.

Consumer-suite execution confirmed unchanged hashes for original `.svelte-kit/generated/*env*` files. This isolates the canonical matrix runner; direct manually invoked Playwright commands still require their own isolated checkout. Abrupt host termination can leave temporary directories.

## Home request reduction

`HomeChangeExample.svelte` uses the existing reader with `maxAge=Infinity`: initial read only, plus explicit user retry. Existing countdown ticking, abort/disposal, failure containment, exact event matching and live urgent/discussion readers are retained. Markup and CSS are unchanged.

## Actual measurements

Actual Nest AppModule read paths used a copy of the local 6.3 GB SQLite database and a dedicated Redis instance on port16379. Collection/sync startup and cron jobs were disabled only in the temporary profiling bootstrap; no fake API payloads were substituted. Frontend mock mode was off, no distinct-IP test flag was enabled, and requests shared the normal local peer bucket. Headless Chromium used three documents verified visible.

| Scenario | Before | After |
| --- | ---: | ---: |
| Three home tabs, 125 seconds: total API requests | 54 | 42 |
| Same interval: illustrative example requests | 18 | 6 |
| Same interval: HTTP429 | 0 | 0 |

The home count drops 22.2%; example requests drop 66.7%. The steady decorative polling cost drops from six requests/minute across three tabs to zero after initial load.

Afterward, the candidate exercised list -> discovered detail -> back, five successive keyword searches and three list pages. Total58 requests, no HTTP errors/429. Peak rolling60s counts: expensive9/30, standard8/60, discussion reads7/300. Discussion aggregation is conservative across scopes. These are bounded local measurements, not production percentiles.

**Decision:** retain numerical limits; measured expensive usage peaks at30% of its budget. Fix accounting and remove unnecessary polling instead of increasing ceilings. Shared-IP deployments or substantially heavier workflows need their own measurements before further adjustment.

The first before-profile navigation attempt hit an input/hydration timing race and was discarded. Its fully completed125-second home phase was retained, bounded before the first archive request. The after-profile used a normal one-second dwell before entering search and completed the full flow. Original attempt logs/raw rows remain available; no failed-navigation requests are included in the before-home comparison.

A separate real HTTP burst used a distinct test identity against the same copied-data backend:31 simultaneous expensive reads returned30 HTTP200 and one429. Actual `Retry-After` was19 seconds and matched JSON. Waiting that duration plus150ms restored HTTP200. The dedicated Redis adapter check also verified stable window expiry,15-second cooldown and a fresh counter at the next boundary using controlled timestamps.

## Verification

- Backend lint, TypeScript6 and7, CI script checks and build: exit0.
- Entire backend Jest:129 suites,1721 tests passed; vendor prerequisite3 passed. Initial sandboxed run failed local socket binding; rerun with local networking passed. No tests were skipped or assertions removed.
- New elapsed-window regression:12 failures on original code; candidate12 passed. Focused total30 passed, including original IP/scope/concurrency cases and Keyv memory adapter/boundary checks.
- Real Redis16379 + Keyv6 + cache-manager + CacheService: passed. Controlled times use a contemporary epoch because Redis expires epoch1970 values immediately.
- Frontend lint, Svelte check, TypeScript6/7, test-source checks and78 unit tests: exit0.
- Isolated home behavior/landing:24 browser cases passed, including once-per-visit, active urgent polling, empty/error/429/retry and light/dark phone/desktop landing coverage. The new once-per-visit assertion failed on the original poller.
- Isolated entire consumer/proxy suite:102 browser cases passed, no retries/skips. Original dev env hashes remained identical.
- Root agent guideline checker:0 violations.
- Independent-copy rollback:12 paths restored (seven original hashes, five added files removed); original16 tests passed. Candidate source remains changed and matches its archive.

## Publication status

The complete frontend `test:e2e:all` matrix was not rerun for this uncommitted correction. Project design CLI reports a stale bundled snapshot (exit2) after the exact source change. Complete-source MCP review reports0 errors and one existing custom-CSS review; CSS itself is unchanged, and behavior/landing browser checks above passed. Snapshot/review refresh and a fresh complete matrix on the exact staged source remain mandatory before a frontend commit. No review approval, hook or gate was bypassed.

## Artifacts

All under `/private/tmp/lawcast-rate-limit-fix/`:

- `MODIFIED_FILE.tar.gz`, `DIFF_FILE.diff`, `VERIFICATION.txt`, executable `ROLLBACK.sh`.
- `BASELINE.tar.gz` preserves the original initial snapshot hash `59e7d257bf4abb12fcd29cb1d82870c0e96d4cc1c731de4bb78007b37c1935f7`.
- `BASELINE_SOURCE.tar.gz`, `HASHES.json` preserve all seven original file hashes and twelve candidate hashes.
- `CHECK.sh`, `BASELINE_FINAL.log`, `MODIFIED_FINAL.log`, `ROLLBACK_FINAL.log` record exact reproducible commands/results.
- `before-home.json`, `before-aborted-raw.json`, `after.json`, `PROFILE.ts`, profile logs and screenshots preserve the measurement trail.
- `HTTP_BURST.log`, `REDIS_ADAPTER.log`, `BACKEND_TEST_FINAL.log`, `FRONTEND_QUALITY.log`, `FRONTEND_BEHAVIOR.log`, `CONSUMERS.log`, `DEV_ENV_BEFORE.txt`, `DEV_ENV_AFTER.txt` contain verification evidence.

Only the profiling servers/Redis were stopped afterward; developer services and original data were not changed.

## Publication follow-up

The subsequently authorized signed publication and PR235 repair are recorded in [publication and CI](publication-and-ci.md). This document retains the earlier local-validation checkpoint; the follow-up records the fresh complete commit gates and actual PR heads.
