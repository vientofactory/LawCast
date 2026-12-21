# OG release candidate validation and worktree investigation

> Historical release-candidate record. The [blocker repair](blocker-repair.md) records subsequent CPU accounting corrections and owner-approved backup/restore-verified worktree recovery.

## Candidates and review

Backend 4.1.0 and frontend 4.2.8 are the current release candidates. The reviewed backend changes move the exact original layout/renderer into a bounded backend endpoint; the frontend keeps its public URL and streams only public PNGs. Rendering bounds, same-key coalescing, two-job admission, content LRU eviction, summary visibility, strict identifiers, error caching, service-origin forwarding and CORS metadata were reviewed together.

The review added a real Nest CORS regression and same-burst byte equality to `notice-og-image.controller.spec.ts`. One trailing space in the copied OFL license was removed without changing its words or terms. Remote backend CI initially failed because its canonical publication checker was pinned to an obsolete contract; `.github/workflows/ci.yml` now pins published root main `fa98d4e45972858c4efe26a413b50b6d186ade6d`, whose checker hash equals the active canonical checker. Validation was retained rather than bypassed.

Backend signed commits: `efc66f0eba7b07d1d8312d6d9d0e12c1be8e7fd2`, `2da4b2529779f7d5dfa12df757de5736ab06e048`. Both verify against approved maintainer primary `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1` / signing subkey `04B8807C90356AD507038C9B5833CA6C4D52602A`. [Backend Draft PR 275](https://github.com/vientofactory/LawCast-Backend/pull/275) remains unmerged.

## Completed verification

- npm 11.13.0 synchronized both manifests/lockfiles after version bumps; unrelated application dependency versions were not deliberately upgraded.
- Backend lint, both compiler checks and build pass. `npm test`: 133 suites / 1,766 tests pass, including 12 frozen original tree/SVG/PNG parity cases and real CORS HTTP behavior.
- First local `test:ci:unit` coverage run hit two existing 5-second timeouts (2,000-row SQLite setup and upload-child protocol). The failed log is preserved. An unchanged complete rerun passes all 133 suites / 1,766 tests, without skips, retries, altered discovery or timeout changes.
- `test:ci:integration`: six required real SQLite/HTTP/Chromium suites / 47 tests pass.
- [Remote backend CI 50758787511](https://github.com/vientofactory/LawCast-Backend/actions/runs/50758787511): Node 22.23.4 and 24.22.1 both pass every required step. A PR-body evidence update triggers another identical-head run; use the latest required checks before any merge.
- Actual running local frontend/backend URLs for notice 2223999 passed 12 reads, including six concurrent frontend requests. Every response is HTTP 200 / 1200x630 PNG and all bytes match. Cold backend TTFB was 723.72ms; subsequent sequential backend reads were 11.18/17.56ms; subsequent sequential frontend reads were 34.77/20.26ms. These are HTTP observations, not CPU measurements or production percentiles.
- Fresh compiled backend renderer produces the exact original summary PNG. Separate process benchmark: first wall 174.67ms / process CPU 322.083ms; warm wall 73.68–173.86ms / process CPU 81.564–138.595ms while browser tests run. No cross-run performance improvement is inferred from this concurrent workstation sample.
- Frontend complete lint/type checks pass. Its signed commit is guarded by the tracked `.githooks` full `test:e2e:all` hook, with real backend target `http://127.0.0.1:3001/api`. The full hook completed: 28 configurations, 2,102 Playwright cases and 175 pure tests pass, with no skipped, flaky or unexpected cases. Signed frontend commit `eec66ae211bcb80d4984e4c8550cabfaf16e05a0` is published in [Draft PR 254](https://github.com/vientofactory/LawCast-Frontend/pull/254). Local first/warm workerd process CPU values were 8.061584 / 3.976750–4.664917ms; these are not deployed per-invocation billing counters.
- An independent source copy restored all published-baseline file hashes, removed the new backend OG files and actually ran the original frontend renderer to reproduce the original PNG byte-for-byte. Real sources remain modified/current; no production rollback occurred.

Evidence: `verification-artifacts/og-release-20261221/`, including original files/manifest, modified archive, diff, copy-only executable rollback, local/remote logs, real PNGs, HTTP timings and the full worktree inventory. [Prior visual parity](visual-parity.md) and [CORS repair](dev-proxy-cors.md) provide the original cross-runtime comparison.

## Worktree recovery investigation

The tracked `./tools/check-deployment-worktrees.sh` inspected 89 worktrees and failed. It reports eight missing registrations (seven root temporary paths and one frontend path), nine root paths with uninitialized submodules (30 entries, no mismatches or conflicts), historical intentionally damaged test/rollback copies, and seven unrelated frontend/MCP feature worktrees with uncommitted changes. The current task's root/backend/frontend changes were also reported while their release work remains in progress.

The user approved continuing verification and investigating recovery/cleanup, not deletion or merging other unfinished work. The investigation is read-only: `git worktree prune --dry-run --verbose` was used, never actual prune. There was no reset, clean, stash, removal, initialization or publication of the other worktrees.

Changed paths on the seven preserved feature worktrees were compared with their fetched current-main blobs. Some paths already match main, but every worktree also contains differing files. None can be treated as entirely redundant based on its age or branch name. Full branch/file/diff and blob-reconciliation reports are retained locally. Their subjects are rate-limit UI/design, README structure, loading/PWA preflight and history-navigation CI.

## Remote frontend regressions

[Frontend CI 50766221897](https://github.com/vientofactory/LawCast-Frontend/actions/runs/50766221897) did not reproduce the complete local pass. The completed `og-cloudflare` job has 14 passing cases and one first-request CPU failure: **12.018527ms**, above the unchanged strict 10ms bound. Aggregate same-key/distinct-key 16-request process CPU was 24.992646 / 16.625954ms. The failure is retained; no threshold relaxation, warm-up, skip or favorable rerun replaces it. This candidate does not establish a universally sub-10ms cold request.

The retained V8 sample profile attributes 21.685ms of sampled elapsed non-idle time to generated `_worker.js:29476`, the public-response header guard callback. This is diagnostic wall sampling, not a 21.685ms CPU measurement or proof that the small regular expression is the bottleneck. OS process CPU includes debugger/sampling/runtime threads. A root-cause optimization needs separation of instrumentation and cold framework cost before source changes; no speculative replacement was applied.

The independent `default-2-of-2` job failed before test discovery because Microsoft's Ubuntu APT repository returned HTTP 403 and `playwright install-deps` exited 100. Browser dependencies were not installed, so this job is not test coverage. Other jobs were still running when the failed-job evidence was retrieved. Original logs and the complete OG artifact/profile are under the local verification directory.

[Root candidate CI 50764884260](https://github.com/vientofactory/LawCast/actions/runs/50764884260) passes at `7c6c12e`; backend/frontend Node 22/24 build checks and the newly connected nine-policy-test deployment-tools job pass. Deploy jobs are skipped on this PR run, not executed deployments. Root [Draft PR 120](https://github.com/vientofactory/LawCast/pull/120) deliberately excludes unmerged candidate service gitlinks.

The final full worktree audit returns exit 1 / `RESULT FAIL worktrees=89`; complete path/HEAD/result output is `worktrees-final.log`. Eight missing registrations, seven unrelated dirty service worktrees and historical fixture/uninitialized-submodule errors remain preserved. Actual cleanup still needs owner resolution/approval.

## Release status

No main merge, release tag, backend deployment trigger or frontend deployment has been performed. Keep service PRs Draft while the remote frontend CPU regression and worktree-owner resolution are unfinished. Do not remove historical evidence or hide Git markers merely to turn the gate green. The required final all-worktree result is not satisfied, so no deployment-complete claim is made.

Once the owners reconcile the inaccessible/unfinished worktrees and all required tests pass, the dependency order remains backend signed merge/tag, root signed pointer PR and successful push deploy, actual production backend OG 200/PNG/HIT, then frontend signed merge/deploy and production proxy verification. Preserve existing signatures and two-parent merge history. No branch protection bypass or direct deployment substitutes this sequence.
