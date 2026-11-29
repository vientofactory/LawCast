# Sitemap Edge Cache Release

## Evidence and ownership

Investigation: November 27, 2026 JST. The prior 24-hour Cloudflare window contains two sitemap HTTP 503 responses (index and chunk 0, November 27 at 01:42 JST). Both were origin/edge 503 and cache DYNAMIC. The Pages invocation dataset contains 22,644 successful invocations, six client disconnections, zero invocation errors and no `exceededCpu` outcome. Aggregate CPU p50 is 6.472 ms and p99 is 67.412 ms, after converting microseconds. These aggregate values do not establish the failed requests' CPU use. The historical 503 exception remains unattributed; do not describe CPU-limit termination as proven.

`frontend/src/lib/server/sitemap.ts` already coalesces validated complete metadata snapshots and caches XML in a bounded isolate-local Map. HTTP `Cache-Control` alone did not enable edge storage: six baseline public sitemap probes returned DYNAMIC. There was no sitemap rule in the seven-rule request-cache ruleset.

**Runtime evidence takes precedence over generic Workers assumptions.** Initial reading of the [Workers cache reference](https://developers.cloudflare.com/workers/reference/how-the-cache-works/) suggested a Cache API layer would be necessary. Applying only the narrow cache rule, while the previous production code/deployment was still unchanged, directly produced outer `CF-Cache-Status: MISS` followed by `HIT` and an increasing `Age`. A second agent independently reproduced this for the index, main and chunk 0. Therefore this deployed Pages path supports outer caching through Cache Rules; adding `caches.default` is unnecessary. That provisional implementation was removed before committing. Its interrupted full-gate run is retained separately and is not final release proof.

## Final implementation

- The zone owns shared caching: successful anonymous sitemap XML is eligible for up to one hour through the origin's existing `s-maxage` policy. Real `CF-Cache-Status` and `Age`, not merely response directives, verify storage.
- Notice XML escapes the invariant origin once per chunk rather than 500 times. Positive safe-integer IDs remain validated and modification timestamps retain their existing behavior.
- A warm memory generation now advertises only its remaining TTL. It cannot renew an old generation for another full hour at the edge/browser. The complete generation expires after the existing one-hour bound.
- No extra cache tier, runtime binding, backend endpoint, snapshot format, refresh fallback, protection change or frontend credential flow was introduced. Existing complete-snapshot validation, bounded transport retries and concurrent generation coalescing remain unchanged.

## Production cache rule

Added exactly one rule, `c9976a93d4884a0bbc720b3652fec0f4`, to ruleset `511d814cdaa047b4b331cd92edc02220` (version 45 to 46). Cloudflare returned success, and the original seven rule objects are exactly equivalent after filtering out the new rule. A separate GET confirms version 46 and eight rules.

The rule matches anonymous GET/HEAD on `law.viento.me` only, for `/sitemap.xml`, `/main.xml` and `/sitemap_chunk_*.xml`. It precedes the unchanged private bypass. Both browser and edge TTL respect the origin, preserving its decreasing TTL of at most 3600 seconds. Explicit status ranges 100–199 and 201–599 use TTL -1 (no-store), so errors/redirects are not eligible for storage. It neither expands HTML/API caching nor changes production bindings. Cookie and Authorization requests remain bypassed by the existing policy.

## Local proof and rollback

- Original native workerd sitemap suite: four passed. Final full staged-source gate passed all 23 Playwright commands: 1,366 passed and 97 existing conditional skips; Node unit tests: 44 passed. Final native and Node sitemap suites each pass five cases, including all 46 fixture chunks/22,740 unique IDs, canonical query reuse and HEAD. Real-backend integration passes all eight desktop/touch cases against the declared production API. The provisional Cache API suite is not proof for the final code.
- Four new strict-TypeScript Node tests cover residual one-hour TTL/regeneration, a single origin escape with unchanged XML/lastmod, concurrent coalescing and readable response bodies, failure non-storage/recovery and origin isolation. Modified source: four passed. Baseline and separate-copy rollback: two passed/two failed. The two regression differences are 500 origin escapes versus one, and a renewed 3600-second warm TTL versus the correct remaining 1800 seconds.
- Lint, both TypeScript compilers, Svelte check and repository guideline checker passed. Actual npm 11.13.0 install updates only frontend 3.3.3 version metadata in the package/lockfile.
- Signed commit `bf2d5a4b4bdb9162519385bcbff98bc6932bed87` uses the unchanged tracked full-matrix pre-commit hook, restarted from the beginning after the final simplification. PR [223](https://github.com/vientofactory/LawCast-Frontend/pull/223) passed remote validation and merged; final deployment proof follows below. Real-backend integration targets `https://lawcast-backend.viento.me/api`, not mock data. Deployment/release success is recorded only after observed completion.

Evidence stays in ignored `_workspace/sitemap-cpu-cache-20261127/`: original hashes, `MODIFIED_FILE`, `DIFF_FILE`, `VERIFICATION.txt`, executable `ROLLBACK.sh`, native/unit/gate logs and Cloudflare evidence. `ROLLBACK.sh` accepts an explicit separate destination; its copy test restores all six original source/metadata hashes and all seven original rules. It does not perform a live rollback. Operational rollback is deletion of only the new rule and rollback to the previous canonical Pages deployment, with a targeted sitemap purge if required; do not overwrite the whole ruleset or runtime secrets.

## Release and production verification

Rule-only production verification already passes every one of the 46 public chunks: 22,911 unique notice IDs exactly match the actual backend snapshot; last chunk has 411 URLs. All 48 repeated index/child requests are HIT, Cookie/Authorization each bypass, both invalid-chunk requests remain uncached HTTP404/no-store, and HEAD returns HTTP200/HIT. No HTTP5xx occurs in this finite probe set. Final release, Pages deployment and repeated postdeployment verification will be recorded only after observed completion.


### Deployed frontend 3.3.3

Frontend PR223 merged as `45cb19ae00cbf1ef492fe43d85e8a54630df55b2`; release `frontend-v3.3.3` matches. The feature signature is GitHub-verified. PR workflow45913842190 passed every check. Actual main-push Pages deploy45915482974 passed; canonical deployment `0eb66ff2-e4f6-435a-8b21-07a34b6ea97a` is successful, main/clean/exact release SHA, created November27 at09:15 JST. All nine encrypted binding names/types remain present, with no runtime-binding write.

Postdeployment probes repeat all46 chunks/22,911 IDs/last411,48 repeated cache HITs, private bypass and uncached404 checks successfully, with no5xx in this finite set. A separate uncached HTML read shows frontend3.3.3; every notice ID matches the real backend snapshot generated at23:39:52.308Z. Canonical cache entries from before deployment retain valid Age; a fresh release-specific query key separately proves new response MISS then HIT, age0. No blanket purge was needed.

Frontend main regression45915482956 encountered an external Microsoft APT repository HTTP403 before the native sitemap tests started (apt exit100). The original log is retained; the failed job will be retried unchanged after the rest of the workflow finishes. Do not relabel this as a sitemap assertion failure or claim final main regression success yet. Root pointer PR79 and final post-merge push proof remain pending.


### Root alignment

Root pointer-only PR79 passed CI45915634979 and merged as `45ff602c1d87373c343d17679f2fc6f8c821ea83`. The frontend gitlink exactly equals frontend-v3.3.3/main/dev; backend and semantic-search pointers are unchanged. Both service submodules remain clean on dev, with actual npm11.13.0 installs leaving lockfiles unchanged. Root main push45916122698 is still being watched; the PR's skipped deploy jobs are not described as deployment proof. The separate main frontend regression infrastructure retry remains pending completion of its running workflow.


Root actual main push [45916122698](https://github.com/vientofactory/LawCast/actions/runs/45916122698) completed successfully, including CI gate and both deploy workflows (backend16s, semantic-search26s). This is independent of the earlier PR's skipped deployment jobs. Frontend main attempt1 finished, allowing an unchanged failed-job-only rerun (attempt2) for the external APT403; its outcome remains pending.


### Final completion

Frontend main regression [45915482956](https://github.com/vientofactory/LawCast-Frontend/actions/runs/45915482956) attempt2 is successful after the unchanged failed-job retry. No source, assertion, skip, browser-install integrity check or workflow was changed; the initial external APT403 log remains preserved. Root feature commit has a good maintainer PGP signature and GitHub verification=true.

The final production sweep again passes index200,47 children, all46 chunks200,22,911 unique notices, last411,48 repeated HITs, private bypass2, uncached404s2 and HEAD200; no5xx occurs in this finite sweep. The final control-plane GET confirms canonical Pages release SHA, all nine encrypted binding names/types, ruleset46 and exact preservation of all seven old rules. Source and evidence hashes match the modified implementation; separate-copy rollback retains baseline behavior only in its fixture. All four named artifacts were reopened after their final update. Frontend/backend are clean on dev and every submodule matches the root release pointer; only these local agent notes remain uncommitted outside the pointer-only PR.
