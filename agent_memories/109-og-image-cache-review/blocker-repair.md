# OG release blocker repair

## CPU measurement ownership

The failed Linux run measured total workerd process CPU while a V8 sampler ran at a 100-microsecond interval. The process counter includes the sampler and other runtime threads; sampled elapsed intervals are not CPU time. The diagnostic profile remains useful, but enabling it inside the request-budget assertion changes the system under measurement.

`frontend/scripts/og-cpu-profile.ts` now separates `measureProcessRequest` / `measureWorkerRequest` from `profileWorkerRequest`. The existing diagnostic CLI still captures V8 profiles with the original sampling configuration. The regression uses the unprofiled process counter around the actual full PNG read. It retains the first request, no OG warm-up, six single requests, 10ms strict maximum, both 16-request concurrency cases, all PNG/status/dimension checks and error regressions. No application-response guard or renderer code changed in this follow-up.

The first local unprofiled workerd run passes all 15 cases. CPU milliseconds are `[3.759666, 1.717834, 1.290583, 0.977917, 1.263583, 1.189042]`; same-key/distinct-key 16-request totals are 7.535791 / 5.764834ms. These are local process counters, not Cloudflare billed per-invocation metrics or a hardware-independent guarantee. The complete Linux workflow at signed frontend head `ec059746cdeb7c97150b721ee0b500cc2f3cf832` passes: [CI 50778344292](https://github.com/vientofactory/LawCast-Frontend/actions/runs/50778344292). Its first/warm CPU values are 5.936773 / 1.676918–2.666464ms, all below the unchanged 10ms bound; 16-request same/distinct totals are 13.405070 / 11.841019ms. The earlier 12.018527ms failed observation remains preserved.

The added unit regression verifies exactly one request callback, valid measurements and original failure propagation. Existing calibration against Node CPU accounting remains intact. Both test compilers and the 18 focused CPU/CI-installer tests pass.

## Browser dependency prerequisites

The failed `default-2-of-2` job never ran tests: an unrelated Microsoft Ubuntu package repository returned HTTP 403 during Playwright's APT update. The pinned `ubuntu-24.04` CI image already owns `/etc/apt/sources.list.d/ubuntu.sources`. The existing installer now selects that signed Deb822 distribution source and excludes unrelated sourceparts only for its temporary `APT_CONFIG`. It does not edit host source files, disable signature/validity checks, reuse installed-library state, skip dependency installation, swallow errors or change browser/test coverage. Existing archive caching and cleanup remain intact. The existing installer tests now assert this source selection and retained trust checks; injected installation errors still propagate.

Full lint/type checks pass. The tracked frontend signed-commit hook completed the full matrix: 28 configurations, 2,102 Playwright cases and 176 pure tests pass with zero skipped/flaky/unexpected cases, including real local API target `http://127.0.0.1:3001/api`. Whole Linux CI also passes, including both APT-failed jobs. The signed commit is `ec059746cdeb7c97150b721ee0b500cc2f3cf832`.

## Owner-approved worktree recovery

The user explicitly approved complete backups, independent restore verification and retirement of the seven unrelated dirty worktrees, eight missing registrations and historical fixture repositories. No other feature was merged or deployed.

Evidence remains local in `verification-artifacts/og-blocker-repair-20261221/` (ignored by Git):

- Seven entire worktree archives include ignored files, symlinks/hardlinks, original Git index and in-progress merge metadata. Binary staged/unstaged patches, committed-history bundles, SHA manifests and branch/HEAD/status records are preserved. The first archive verifier correctly stopped on an esbuild hardlink; the corrected verifier preserves hardlinks and reruns restoration checks. Failed verification logs are retained, not treated as a completed backup.
- Complete root/frontend common Git archives preserve shared objects, refs and all registration metadata before pruning. Independent extraction and file hashes were verified. Exactly eight missing registrations were then pruned; no branch was deleted.
- Sixteen inactive historical fixture directories, including deliberately unborn/damaged repositories and an old package-cache Git sentinel, were completely archived, independently restored and compared before retirement. The active registered SQL release worktree was preserved, not classified as a fixture.
- Seven clean linked root worktrees were preserved. Twenty-three empty submodules were initialized from existing local objects at their exact recorded gitlinks, with canonical origin URLs restored. Root HEADs and clean status were verified, and newly initialized checkouts use `codex/` branches instead of remaining detached.
- Exactly seven approved dirty worktrees were removed only after their complete archive hashes, current files, index/status and original HEAD were rechecked. Every source branch and HEAD remains present. Their unrelated source changes were not committed, merged or deployed.
- `restore-worktree.py NUMBER /absolute/new/path` reconstructs a standalone repository from the archived common object store and original per-worktree state. It does not require the removed source directory or its live object store. Destination must be absent and outside the project. Original Git-pointer bytes are retained separately while the restored pointer is relocated. All seven portable restorations passed after their original directories were removed, including byte hashes and exact staged/unstaged status without accessing the live source object store.

The intermediate audit had only this task's changes remaining. After committing the frontend repair and temporarily returning both service checkouts to their published `dev` heads, the complete release preflight returns **`RESULT CLEAN worktrees=62`, exit 0**, with no exclusions or checker changes. Full output is `worktrees-pre-merge-clean.log`.

## Backend release preparation

[Backend PR 275](https://github.com/vientofactory/LawCast-Backend/pull/275) was integrated as maintainer-signed two-parent merge `f82fae654381f3165cef335335e09736c0a3b2e2`: base `bb6b2b4672d9a49f2667d7303cf30dd6231b69da`, reviewed head `2da4b2529779f7d5dfa12df757de5736ab06e048`. Original author signatures are preserved. Lint, both compilers, build, 133/1,766 unit tests and six/47 real integration tests pass on the exact merged tree. [Main CI 50781922389](https://github.com/vientofactory/LawCast-Backend/actions/runs/50781922389) passes on Node 22/24.

The initial push command hit zsh's colon variable modifier and failed refspec parsing before any remote update. The already-signed merge was preserved, remote base and both parents were rechecked, and the braced SHA refspec pushed normally. Remote SHA and merged PR state match the verified merge; no force push or history rewrite occurred.

## Publication status

Frontend PR 254 is ready with complete local and Linux validation, but remains unmerged until the backend deployment is verified. [Backend 4.1.0](https://github.com/vientofactory/LawCast-Backend/releases/tag/backend-v4.1.0) has a verified maintainer-signed annotated tag at the exact merge SHA; remote tag object readback matches. Backend `dev` is fast-forwarded to this published main and npm 11.13.0 installation leaves the lockfile/source unchanged. Root PR 120 records the released backend merge pointer with these notes. Production still reported backend4.0.4 / uncached OG404 before the root trigger. Frontend production remains original commit72ffa5658ddedd1a258674b7e5786d801e862559. Backend source merge/tag alone does not deploy; actual root push-run evidence and subsequent frontend merged-tree gate/deployment must be recorded before completion.
