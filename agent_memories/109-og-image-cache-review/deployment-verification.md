# OG production deployment verification

## Published releases

| Component | Version | Verified release commit | Publication |
| --- | --- | --- | --- |
| Backend | 4.1.0 | `f82fae654381f3165cef335335e09736c0a3b2e2` | [PR275](https://github.com/vientofactory/LawCast-Backend/pull/275), [signed release](https://github.com/vientofactory/LawCast-Backend/releases/tag/backend-v4.1.0) |
| Frontend | 4.2.8 | `e16db82ca3a9dab71196c10fb601f09df5274233` | [PR254](https://github.com/vientofactory/LawCast-Frontend/pull/254), [signed release](https://github.com/vientofactory/LawCast-Frontend/releases/tag/frontend-v4.2.8) |

Both authored feature histories and original signatures are retained. Release merges have exactly two parents; annotated tags and merges verify against primary `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1` / signing subkey `04B8807C90356AD507038C9B5833CA6C4D52602A`. Remote commit/tag object readbacks match the verified local objects. Backend/frontend `dev` were fast-forwarded and npm11.13.0 installation leaves source/lockfiles clean.

## Actual deployment sequence

1. [Root PR120](https://github.com/vientofactory/LawCast/pull/120), signed merge `1f380d5fe00fdac85ea3fa605f3bc9c0c8dbcad0`, advanced the published backend pointer. [Actual push/deploy50784953610](https://github.com/vientofactory/LawCast/actions/runs/50784953610) succeeds; production version/health are4.1.0/healthy and the new API returns real PNGs.
2. Before frontend publication, the authenticated service origin's blanket no-store was independently reproduced with real Caddy2.11.9. [Root PR121](https://github.com/vientofactory/LawCast/pull/121), signed merge `dfaa9965c96369f9075673900aacb4d53c79d594`, fixes only authenticated numeric OG GET/HEAD cache ownership. [Actual push/deploy50795285101](https://github.com/vientofactory/LawCast/actions/runs/50795285101) validates and reloads the configuration, then verifies a discovered real1200x630 PNG/single public cache policy, normal API no-store and unauthenticated403 over verified loopback TLS. Authentication, secret values, TLS, firewall, other services and frontend opt-out checks remain unchanged.
3. Frontend's exact merged tree repeats its entire hook before main push. [Actual Pages push/deploy50806576306](https://github.com/vientofactory/LawCast-Frontend/actions/runs/50806576306) succeeds. Production deployment `7abce100-7e81-4d94-86d1-6ace08510102` reports branchmain, exact release SHA and successful stage. Existing project ID, script name, Git-disconnected source and nine runtime binding names are preserved.
4. [Exact frontend main CI50806576305](https://github.com/vientofactory/LawCast-Frontend/actions/runs/50806576305) also passes the complete Linux matrix. The final root pointer records this already-published frontend release together with these notes; its own push-run evidence and final inventory are retained in the PR and local verification directory.

The local root `main` branch is used by another clean linked worktree. Signed integration objects were prepared on separate `codex/` branches from the exact remote main, checked for exact first/second parents and normal-pushed to remote main. The other worktree and its local main were not disturbed; no force push, branch-protection bypass or platform-signature substitute was used.

## Regression and CPU proof

- Backend exact merged tree: lint, TypeScript6/7 checks, build, 133 suites/1,766 tests and six real SQLite/HTTP/Chromium integration suites/47 tests pass. [Exact main Node22/24 CI50781922389](https://github.com/vientofactory/LawCast-Backend/actions/runs/50781922389) passes.
- Frontend feature and merged-tree hooks each pass all28 configurations, 2,102 Playwright cases and176 pure tests; zero skipped/flaky/unexpected cases. Real integration target is `http://127.0.0.1:3001/api`.
- Whole-runtime OS CPU is measured without the diagnostic V8 sampler, retaining the first OG request, no OG warm-up and strict10ms bound. Exact merged-tree macOS samples are `[2.871583,1.511500,1.235417,1.283291,1.238750,0.999625]`ms. Exact main Linux samples are `[6.995525,2.469529,2.131708,1.772779,2.318125,1.796853]`ms. Original failed instrumented12.018527ms observation is preserved; instrumentation was corrected rather than its threshold relaxed.
- Same-key/distinct-key16-request bursts remain covered separately as aggregate CPU, not per-invocation maxima. Backend coalescing, two-job admission, content LRU, visibility, failures and original12 tree/SVG/PNG byte goldens remain intact.
- Origin changes pass all48 operations tests and nine cache-policy tests, including real pinned Caddy public/private/404/503/auth/HEAD/write/header cases and command-double rollback fault injection. Original cache contract fails both GET/HEAD subtests; modified contract passes. Rollback restores all original hashes and the original failure behavior in an independent copy.

These CPU values are local process accounting, not HTTP latency or Cloudflare billed CPU. No universal hardware SLA or definitive attribution of earlier1102 outcomes is inferred. No paid Worker or new billing resource was introduced.

## Production HTTP and visual checks

Only the two exact frontend/backend notice2223999 image URLs were purged; there was no hostname/prefix/zone-wide purge. Fourteen subsequent reads include:

- Frontend first MISS/200, subsequent HIT and six concurrent frontend HITs.
- Public backend MISS/200 then HIT; all ten successful responses are1200x630 PNGs and byte-identical SHA256 `f5fa9e755ed3e78f5c1d1ae1647942a81a4a7f50d21aacc189971bcebfc442c7`.
- Two reads each of frontend/backend missing-notice9999999 return404/BYPASS/private no-store/max-age0, never a cached error.

The actual production PNG was opened visually. Original renderer parity is exact for the frozen12-case corpus, not claimed for arbitrary unbounded/malformed inputs. The initially reported localhost5173/3001 notice2223999 URLs also return200/1200x630 PNG with matching local-pair SHA256 `f89051a7ad71e102fcee079c49149ec12fd959c8a1d18070f895401d0fd0de2e`; local and production archives are not assumed identical.

Cloudflare request rulesv50/response rulesv7 are unchanged during this repair. Existing global non-200 error guard and private/cookie/Vary boundaries remain active.

## Worktree preservation and evidence

The owner approved full backup/restore-verified retirement. Seven unrelated dirty worktrees retain their original branches, heads, ignored files, index, merge state, binary patches and bundles in private local archives. All seven portable standalone restorations reproduce exact hashes and staged/unstaged status after original-path removal without live-source objects. Eight missing registrations and16 inactive historical fixtures were backed up/restored before retirement. Seven clean root worktrees were preserved, with23 empty modules initialized at exact original gitlinks on `codex/` branches. No unrelated feature was merged or deployed.

Every completed pre-release/root-merge inventory returns `RESULT CLEAN worktrees=62`, exit0. The complete final inventory is required after pointer reconciliation; no checker exclusions or weakened assertions were added.

Local evidence lives in `verification-artifacts/og-release-20261221/`, `og-blocker-repair-20261221/` and `og-origin-contract-20261221/`: original/modified manifests, real PNGs/headers, full reports, signatures, deployment readbacks, exact URL purge, executable copy-only rollback and portable worktree restoration. Final aggregate source/evidence is recorded separately without private runtime secrets or ignored worktree backups in the source archive.
