# Frontend SEO and public HTML cache release

## Scope and signed source

The release includes frontend SEO PR #252 and public HTML cache PR #253. Backend PR #274 was inspected read-only and remains OPEN/HOLD; it is excluded from this release. The existing backend observation root PR #118 and other worktree changes are preserved separately at the user's request.

- Frontend release: `frontend-v4.2.7`, merge `72ffa5658ddedd1a258674b7e5786d801e862559`.
- Two parents: previous main `9d92937d0be670a01befb5e8a5eff5803fd77eba`, reviewed integration head `ea6ab42b622fd56081980629967ae92b4225746e`.
- The integration preserves original signed cache commit `2c4f7768f57754ad356a2bc54d0e0d9b55f7dcad` and SEO commit `61f9dd5d5b3b6e6f15dc763707c1c5509d711a3f`. All exclusive source blobs match their reviewed originals. Only the two manifest/lockfile version conflicts resolve to 4.2.7.
- MCP release: [frontend-mcp-v0.7.5](https://github.com/vientofactory/lawcast-frontend-mcp/releases/tag/frontend-mcp-v0.7.5), merge `55cb3afc0ac5f5883d819b1c9a5b3008278857e7`.
- Authored, integration and merge commits plus annotated release tags verify against maintainer primary `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1` and signing subkey `04B8807C90356AD507038C9B5833CA6C4D52602A`. Remote merge/tag objects match the verified local objects. No authored history is rewritten.

## Quality and deployment evidence

The integration and final main merge trees separately pass lint, type checks, build and the complete commit hook: 139 unit tests and 26 E2E suites / 2,074 cases, including eight real-backend cases at `https://lawcast-backend.viento.me/api`. The root guideline checker passes. npm 11.13.0 installation synchronizes the manifests and lockfile.

[Integration CI attempt 2](https://github.com/vientofactory/LawCast-Frontend/actions/runs/50626429217/attempts/2) passes all 31 jobs. Attempt 1 fails one Firefox list-to-detail URL assertion at its original five-second limit. Original evidence is retained; no source, assertion or timeout changes are made. Twenty isolated repetitions and the complete rerun pass. The initial timing failure remains unexplained. The original configuration records trace only on retry while the required runner uses zero retries, so the original failed run has a screenshot/context but no trace. The diagnostic repetitions explicitly record traces.

[Production deployment Actions](https://github.com/vientofactory/LawCast-Frontend/actions/runs/50634842354) succeeds for the exact release SHA. Pages Production deployment `23905cc3-2f08-41bd-913e-7709e1b0c044` reports success and commit `72ffa5658ddedd1a258674b7e5786d801e862559`; its immutable URL is https://23905cc3.lawcast-frontend.pages.dev. Production secret binding names/types remain unchanged and no runtime configuration is written. Cache Rules remain version 48, including the removal of only the forced HTML HTTP 200 TTL.

[Main-push full regression CI](https://github.com/vientofactory/LawCast-Frontend/actions/runs/50634842491) also completes successfully for the exact release SHA, with every job successful. The production deployment and this complete regression run are separate checks.

## Paired real GET observations

The same URL list and NRT Cloudflare colo are used before and after deployment. Each phase makes 30 GETs without a user session or cookie jar. The public probe query is fixed as `lc_cache_probe=frontend-v4.2.7-integrated`; it is reused, not changed between repetitions. Bare URLs are also sampled. Authorization and Cookie values are synthetic fixtures, not credentials or an authenticated user session.

| Sample | Before | After anonymous sequence | Synthetic Authorization / Cookie | Browser Cache-Control |
| --- | --- | --- | --- | --- |
| `/` | BYPASS | MISS, HIT Age 1, then HIT Age 5 after private probes | DYNAMIC / DYNAMIC, no Age | `private, no-store` after release |
| `/legal` | BYPASS | MISS, HIT Age 1, then HIT Age 4 | DYNAMIC / DYNAMIC, no Age | `private, no-store` after release |
| `/notices/2224110` | BYPASS | MISS, HIT Age 1, then HIT Age 4 | DYNAMIC / DYNAMIC, no Age | `private, no-store` after release |
| `/sitemap.xml` | bare MISS, repeated HIT | bare EXPIRED, repeated HIT Age 1/2/5 | DYNAMIC / DYNAMIC, no Age | Existing public max-age/s-maxage about 3,599 seconds |
| `/__data.json?x-sveltekit-invalidated=11` | DYNAMIC | DYNAMIC throughout | DYNAMIC / DYNAMIC, no Age | `private, no-store` |

Both phases have zero HTTP errors: all 60 paired responses are HTTP 200. All ten synthetic private probes after deployment bypass shared cache. The nine controlled anonymous HTML probe requests produce six HITs; all six warmed repetitions HIT. This is **not an aggregate production hit ratio**: one colo, deliberately warmed URLs and a small sequential sample do not establish normal traffic reuse, other colos or authenticated-user behavior. HTML includes Cloudflare's per-request JSD ray after cache lookup, so raw response hashes differ even on HIT; no challenge, WAF or cache rule is changed to force equality.

Public SSR verification confirms one title/canonical per page, WebSite without obsolete SearchAction on home, WebPage/Legislation plus BreadcrumbList on detail, and nonblank matching standard/OG/Twitter descriptions. The sitemap parses as a sitemap index.

## Operational follow-up

1. Verify targeted invalidation for corrections/deletions before increasing TTL. Refresh/verify the origin representation first; purge the changed HTML and meaningful revision/query variants, then check refill. Never restore the forced 200 TTL, which could override error/private storage policy.
2. Coordinate sitemap origin snapshots and changed index/chunks before CDN invalidation. Purging only the CDN can refill an old instance snapshot; query changes do not distinguish sitemap cache keys.
3. Keep HTML TTL at 300 seconds until freshness objectives and invalidation are proven. Then compare path/colo hit ratios, origin requests and correction latency over comparable periods of at least 48 hours. Assess home separately from detail.
4. The tracked whole-workspace check still reports existing dirty/inaccessible/uninitialized worktrees. No reset, clean, stash, worktree deletion or backend feature promotion is used to hide them. Production deployment/GET success is distinct from final workspace reconciliation and root-pointer PR completion.

## Invalidation and TTL follow-up (2026-12-20)

Two exact query-bearing test URLs were warmed to HIT at NRT, while separate synthetic Authorization reads verified the current uncached response. Their public metadata/main-text digests matched the warmed content. Cloudflare accepted a files-only purge of those two keys with `success: true`, but subsequent GETs retained HIT and the original increasing Age (about 67 seconds); the untouched control retained HIT too. An independent single-file purge of bare `/legal` was also acknowledged but its next GET, about four seconds later, retained HIT Age 43. All 28 controlled GETs in these two experiments were HTTP 200. No source correction/deletion, user session, broad purge or cache setting change occurred. These are **failed eviction-verification results**, not successful correction propagation. The exact underlying cause is unconfirmed; API acknowledgement alone must not be treated as proof of invalidation.

Read-only routing checks found no Worker routes, active legacy Page Rules, request-transform entrypoint or origin-rules entrypoint affecting the test. Zone analytics separately corroborated HIT with `originResponseStatus: 0`. De-identified reproduction feedback was sent to Cloudflare only after explicit user approval. Full local diagnostics are retained without exporting domain, zone/account IDs, tokens or conversations through that feedback.

A second-colo follow-up retained a single KIX connection for 90 seconds after an acknowledged URL purge: the target remained HIT with Age increasing to 113, while the control stayed HIT. This rules out only the short observed propagation window; it does not identify the internal cause.

**Verified operational alternative:** a narrowly scoped **path-prefix purge** worked. Purging only `/legal` produced MISS then HIT for both its bare and query URLs at KIX, while an unrelated `/license` control retained HIT. A separate held-connection test at NRT purged only the selected notice path prefix: both latest and `rev=1` query keys changed from existing HIT (Age 46/44) to MISS then HIT (Age 1); the unrelated legal control remained HIT (Age 63/64). No whole-zone/whole-host purge, source data change or TTL override was used. Prefix operations include descendant and query variants and must be scoped/reviewed for every affected representation and any similarly prefixed IDs. This is a tested alternative for these two public paths, not evidence that single-file purge is repaired or that all origin snapshot generations have been refreshed.

Two diagnostic attempts are intentionally not counted as positive evidence: the 305-second natural-expiry check changed from NRT to KIX, and the first notice prefix check changed from KIX to NRT. Their original results are retained. The later held-connection notice prefix check preserves one colo throughout and passes without weakening the same-colo or control assertions.

The local root's pending notes were preserved verbatim in signed checkpoint `bff5a8147f8b46bfbc4cc97983e430938cddd395`, then reconciled with the release branch in signed integration `4a53a5200852b491fa81e1f5f4c44a7853fe90a1`. The original backend feature source remains in its branch, open PR and a separate linked worktree at `3f93b57ca5838ceeee3b83c6c239622a2019760d`; only the primary root checkout returns to the already-released backend SHA. No backend feature promotion, reset, clean, stash or worktree deletion is used. Root PR #119 carries this preserved history, release pointers and operational evidence.

The origin snapshot sample contains 23,707 entries, generated at `2026-12-20T14:07:58.813Z`; at measurement it is about 34 minutes old. The index has the expected 48 notice chunks; sampled first/last chunks match the served snapshot (500/207 entries). This is not a full-corpus/database-truth comparison, an actual deletion test or a guarantee across all worker instances.

**Origin ownership matters:** the unchanged released backend sitemap service has a one-hour fresh snapshot window and can retain the last good generation for up to 24 hours on failures. The frontend additionally retains a snapshot promise for five minutes and generated XML for up to one hour. `cachedSitemap` decreases the advertised remaining XML TTL instead of renewing a full hour on every request. A CDN-only purge or shorter edge TTL cannot guarantee an immediate correction/deletion while those origin generations remain old. Coordinated origin generation publication/invalidation is still unimplemented; no backend code or PR is changed here.

A category-aggregated GraphQL query avoids a prior path-query 10,000-group truncation. It filters the application host, eyeball HTML HTTP 200 and excludes the earlier release-probe User-Agent, but is not a human-only or eligible-cookie cohort. The 24-hour pre-release window estimates home 642 responses, numeric detail 28,361 and legal 7, predominantly BYPASS. The approximately 21-minute post-release window has only home 6 (MISS 2, EXPIRED 4), detail 5 (MISS 4, DYNAMIC 1), legal 0 and no observed fresh HIT. Sampling applies; before/after windows differ and other bots/probes are not completely classified. These are not evidence for increasing TTL or a causal release comparison.

**Decision: retain HTML 300 seconds and the existing XML policy.** The complete before/after Cache Rules objects are identical, version 48. Do not reintroduce status-200 TTL overrides that bypass origin opt-outs. Before any extension, resolve and retest precise invalidation, agree correction freshness objectives and collect comparable path/colo windows for at least 48 hours. The current short warm-control success does not establish operational cache efficiency or a deletion SLA.

## Rollback

The previous frontend production source is `9d92937d0be670a01befb5e8a5eff5803fd77eba` / 4.2.5. Restore its behavior through a new-version signed feature PR, full gate and maintainer-signed --no-ff merge. Preserve existing tags and deployment protections. Do not automatically restore forced HTML HTTP 200 TTL. If private content is ever cached, prioritize the affected path's cache bypass and targeted invalidation; CDN purge cannot recall browser/PWA offline copies. No DB migration is introduced.

## Related evidence

- [SEO implementation and independent review](../107-rich-results-metadata/implementation.md)
- [Earlier cache strategy](../84-ssr-cache-strategy/release.md)
- [Publication procedure](../../docs/publication-guidelines.md)
