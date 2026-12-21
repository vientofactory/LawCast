# OG release candidate validation and worktree investigation

## Candidates and review

Backend 4.1.0 and frontend 4.2.8 are the current release candidates. The reviewed backend changes move the exact original layout/renderer into a bounded backend endpoint; the frontend keeps its public URL and streams only public PNGs. Rendering bounds, same-key coalescing, two-job admission, content LRU eviction, summary visibility, strict identifiers, error caching, service-origin forwarding and CORS metadata were reviewed together.

The review added a real Nest CORS regression and same-burst byte equality to `notice-og-image.controller.spec.ts`. One trailing space in the copied OFL license was removed without changing its words or terms. Remote backend CI initially failed because its canonical publication checker was pinned to an obsolete contract; `.github/workflows/ci.yml` now pins published root main `fa98d4e45972858c4efe26a413b50b6d186ade6d`, whose checker hash equals the active canonical checker. Validation was retained rather than bypassed.

Backend signed commits: `efc66f0eba7b07d1d8312d6d9d0e12c1be8e7fd2`, `2da4b2529779f7d5dfa12df757de5736ab06e048`. Both verify against approved maintainer primary `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1` / signing subkey `04B8807C90356AD507038C9B5833CA6C4D52602A`. [Backend Draft PR 275](https://github.com/vientofactory/LawCast-Backend/pull/275) remains unmerged.

## Completed verification

- npm 11.13.0 synchronized both manifests/lockfiles after version bumps; unrelated application dependency versions were not deliberately upgraded.
- Backend lint, both compiler checks and build pass. `npm test`: 133 suites / 1,766 tests pass, including 12 frozen original tree/SVG/PNG parity cases and real CORS HTTP behavior.
- First local `test:ci:unit` coverage run hit two existing 5-second timeouts (2,000-row SQLite setup and upload-child protocol). The failed log is preserved. An unchanged complete rerun passes all 133 suites / 1,766 tests, without skips, retries, altered discovery or timeout changes.
- `test:ci:integration`: six required real SQLite/HTTP/Chromium suites / 47 tests pass.
- [Remote backend CI 50756599729](https://github.com/vientofactory/LawCast-Backend/actions/runs/50756599729): Node 22.23.4 and 24.22.1 both pass every required step. A PR-body evidence update triggers another identical-head run; use the latest required checks before any merge.
- Actual running local frontend/backend URLs for notice 2223999 passed 12 reads, including six concurrent frontend requests. Every response is HTTP 200 / 1200x630 PNG and all bytes match. Cold backend TTFB was 723.72ms; subsequent sequential backend reads were 11.18/17.56ms; subsequent sequential frontend reads were 34.77/20.26ms. These are HTTP observations, not CPU measurements or production percentiles.
- Fresh compiled backend renderer produces the exact original summary PNG. Separate process benchmark: first wall 174.67ms / process CPU 322.083ms; warm wall 73.68–173.86ms / process CPU 81.564–138.595ms while browser tests run. No cross-run performance improvement is inferred from this concurrent workstation sample.
- Frontend complete lint/type checks pass. Its signed commit is guarded by the tracked `.githooks` full `test:e2e:all` hook, with real backend target `http://127.0.0.1:3001/api`. The complete matrix is still running; selected earlier OG tests are not substituted for it.
- An independent source copy restored all published-baseline file hashes, removed the new backend OG files and actually ran the original frontend renderer to reproduce the original PNG byte-for-byte. Real sources remain modified/current; no production rollback occurred.

Evidence: `verification-artifacts/og-release-20261221/`, including original files/manifest, modified archive, diff, copy-only executable rollback, local/remote logs, real PNGs, HTTP timings and the full worktree inventory. [Prior visual parity](visual-parity.md) and [CORS repair](dev-proxy-cors.md) provide the original cross-runtime comparison.

## Worktree recovery investigation

The tracked `./tools/check-deployment-worktrees.sh` inspected 89 worktrees and failed. It reports eight missing registrations (seven root temporary paths and one frontend path), clean linked worktrees with missing/mismatched submodules, historical intentionally damaged test/rollback copies, and seven unrelated frontend/MCP feature worktrees with uncommitted changes. The current task's root/backend/frontend changes were also reported while their release work remains in progress.

The user approved continuing verification and investigating recovery/cleanup, not deletion or merging other unfinished work. The investigation is read-only: `git worktree prune --dry-run --verbose` was used, never actual prune. There was no reset, clean, stash, removal, initialization or publication of the other worktrees.

Changed paths on the seven preserved feature worktrees were compared with their fetched current-main blobs. Some paths already match main, but every worktree also contains differing files. None can be treated as entirely redundant based on its age or branch name. Full branch/file/diff and blob-reconciliation reports are retained locally. Their subjects are rate-limit UI/design, README structure, loading/PWA preflight and history-navigation CI.

## Release status

No main merge, release tag, backend deployment trigger or frontend deployment has been performed. Keep service PRs Draft while the complete frontend gate and worktree-owner resolution are unfinished. Do not remove historical evidence or hide Git markers merely to turn the gate green. The required final all-worktree result is not satisfied, so no deployment-complete claim is made.

Once the owners reconcile the inaccessible/unfinished worktrees and all required tests pass, the dependency order remains backend signed merge/tag, root signed pointer PR and successful push deploy, actual production backend OG 200/PNG/HIT, then frontend signed merge/deploy and production proxy verification. Preserve existing signatures and two-parent merge history. No branch protection bypass or direct deployment substitutes this sequence.
