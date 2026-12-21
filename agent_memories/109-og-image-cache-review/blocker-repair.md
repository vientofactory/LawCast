# OG release blocker repair

## CPU measurement ownership

The failed Linux run measured total workerd process CPU while a V8 sampler ran at a 100-microsecond interval. The process counter includes the sampler and other runtime threads; sampled elapsed intervals are not CPU time. The diagnostic profile remains useful, but enabling it inside the request-budget assertion changes the system under measurement.

`frontend/scripts/og-cpu-profile.ts` now separates `measureProcessRequest` / `measureWorkerRequest` from `profileWorkerRequest`. The existing diagnostic CLI still captures V8 profiles with the original sampling configuration. The regression uses the unprofiled process counter around the actual full PNG read. It retains the first request, no OG warm-up, six single requests, 10ms strict maximum, both 16-request concurrency cases, all PNG/status/dimension checks and error regressions. No application-response guard or renderer code changed in this follow-up.

The first local unprofiled workerd run passes all 15 cases. CPU milliseconds are `[3.759666, 1.717834, 1.290583, 0.977917, 1.263583, 1.189042]`; same-key/distinct-key 16-request totals are 7.535791 / 5.764834ms. These are local process counters, not Cloudflare billed per-invocation metrics or a hardware-independent guarantee. Linux confirmation is pending the signed candidate push and remote CI. The earlier 12.018527ms failed observation remains preserved.

The added unit regression verifies exactly one request callback, valid measurements and original failure propagation. Existing calibration against Node CPU accounting remains intact. Both test compilers and the 18 focused CPU/CI-installer tests pass.

## Browser dependency prerequisites

The failed `default-2-of-2` job never ran tests: an unrelated Microsoft Ubuntu package repository returned HTTP 403 during Playwright's APT update. The pinned `ubuntu-24.04` CI image already owns `/etc/apt/sources.list.d/ubuntu.sources`. The existing installer now selects that signed Deb822 distribution source and excludes unrelated sourceparts only for its temporary `APT_CONFIG`. It does not edit host source files, disable signature/validity checks, reuse installed-library state, skip dependency installation, swallow errors or change browser/test coverage. Existing archive caching and cleanup remain intact. The existing installer tests now assert this source selection and retained trust checks; injected installation errors still propagate.

Full lint/type checks pass. The tracked frontend signed-commit hook is rerunning the complete matrix with the real local API target `http://127.0.0.1:3001/api`; selected tests do not substitute for the commit gate.

## Owner-approved worktree recovery

The user explicitly approved complete backups, independent restore verification and retirement of the seven unrelated dirty worktrees, eight missing registrations and historical fixture repositories. No other feature was merged or deployed.

Evidence remains local in `verification-artifacts/og-blocker-repair-20261221/` (ignored by Git):

- Seven entire worktree archives include ignored files, symlinks/hardlinks, original Git index and in-progress merge metadata. Binary staged/unstaged patches, committed-history bundles, SHA manifests and branch/HEAD/status records are preserved. The first archive verifier correctly stopped on an esbuild hardlink; the corrected verifier preserves hardlinks and reruns restoration checks. Failed verification logs are retained, not treated as a completed backup.
- Complete root/frontend common Git archives preserve shared objects, refs and all registration metadata before pruning. Independent extraction and file hashes were verified. Exactly eight missing registrations were then pruned; no branch was deleted.
- Sixteen inactive historical fixture directories, including deliberately unborn/damaged repositories and an old package-cache Git sentinel, were completely archived, independently restored and compared before retirement. The active registered SQL release worktree was preserved, not classified as a fixture.
- Seven clean linked root worktrees were preserved. Twenty-three empty submodules were initialized from existing local objects at their exact recorded gitlinks, with canonical origin URLs restored. Root HEADs and clean status were verified, and newly initialized checkouts use `codex/` branches instead of remaining detached.
- Exactly seven approved dirty worktrees were removed only after their complete archive hashes, current files, index/status and original HEAD were rechecked. Every source branch and HEAD remains present. Their unrelated source changes were not committed, merged or deployed.
- `restore-worktree.py NUMBER /absolute/new/path` reconstructs a standalone repository from the archived common object store and original per-worktree state. It does not require the removed source directory or its live object store. Destination must be absent and outside the project. Original Git-pointer bytes are retained separately while the restored pointer is relocated. All seven portable restorations passed after their original directories were removed, including byte hashes and exact staged/unstaged status without accessing the live source object store.

The complete intermediate audit now reports `RESULT FAIL worktrees=62` with only this task's root gitlink differences and staged frontend changes remaining. All unrelated dirty/inaccessible/fixture/submodule errors are resolved. This intermediate dirty result is not a final deployment approval.

## Publication status

The service candidate branches remain `codex/og-render-cpu`; root evidence remains `codex/og-cache-review`. [Backend PR 275](https://github.com/vientofactory/LawCast-Backend/pull/275), [frontend PR 254](https://github.com/vientofactory/LawCast-Frontend/pull/254) and [root PR 120](https://github.com/vientofactory/LawCast/pull/120) are Draft. No main push, release tag or deployment has been performed during this repair so far. Final results, remote CI, full worktree audit and deployment evidence must replace this provisional status before publication.
