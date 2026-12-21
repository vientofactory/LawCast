# Open Graph Image Cache Review and Improvement Plan

Follow-up: [P0 production rollout and measurements](rollout.md) applies the paired Cookie eligibility repair; the review below records the preceding v48 baseline.

## Decision and scope

Read-only production investigation on December 21, 2026, starting at 04:27 UTC. Application source, Cloudflare rules, bindings, deployment, WAF and cache invalidation were not changed. Only this review and its index entry are added on `codex/og-cache-review`.

**The dynamic OG endpoint is cached for anonymous requests. The reproduced gap is Cookie eligibility, not a completely missing edge cache.** A request containing only `cf_clearance` bypasses the image cache and reaches the renderer. First fix that narrow eligibility mismatch; retain the existing Pages architecture. Do not begin by adding R2, KV, a new Worker or another programmatic cache.

Local frontend HEAD and Pages Production both identify `72ffa5658ddedd1a258674b7e5786d801e862559` (frontend 4.2.7). Production deployment is `23905cc3-2f08-41bd-913e-7709e1b0c044`. The current request-cache ruleset is **version 48**, last updated December 19, not the historical version 47 described in earlier notes. Response-cache ruleset version 4 has no rules; development mode is off. The inspected production configuration has no KV/R2/Durable Object bindings.

Evidence is retained locally in ignored `verification-artifacts/og-cache-review-20261221/`: `live-config.json`, `trace-full.json`, `trace-summary.json`, `http-summary.json` and original response headers. No real visitor Cookie values or credentials were recorded. See [the preceding release and purge investigation](../108-public-html-cache-release/verification.md) before operational work.

## Current request and ownership model

```text
Detail SSR / SeoHead
  -> /notices/<num>/og.png (stable latest-image URL)
  -> custom-domain Cloudflare Cache Rules
       HIT: return PNG without running the Pages application
       MISS / EXPIRED / Cookie bypass:
         SvelteKit GET endpoint
         -> getNoticeDetail(num, {}, event.fetch)
         -> handleFetch -> authenticated backend origin /notices/<num>/detail
         -> map five image fields
         -> load font (promise cached within this isolate)
         -> Satori SVG -> Resvg PNG
         -> image/png, Cache-Control: public, max-age=300
```

Source evidence:

- `frontend/src/routes/notices/[num]/+page.svelte:895–901` publishes the same unversioned image URL even when the viewed page selects a historical revision.
- `frontend/src/routes/notices/[num]/og.png/+server.ts:18–60` loads full detail on every application invocation and calls the renderer unconditionally. It does not inspect queries, validators or a rendered-image cache.
- `frontend/src/lib/server/og-image.ts:61–78,271–282` caches **font bytes only**, not SVG or PNG results. Font reuse does not eliminate per-invocation Satori/Resvg work.
- `frontend/src/lib/api/client.ts:579–605` supports a revision parameter, but the image endpoint passes `{}`. `backend/src/controllers/api.controller.ts:424` owns the full-detail response, including original text and summary visibility. A future compact image read model belongs there, not in a second frontend data service.
- `frontend/src/hooks.server.ts:21–48` marks errors/private recovery responses no-store. `frontend/src/lib/server/public-html-cache.ts` deliberately covers HTML, not successful PNGs. Successful non-HTML OG responses therefore retain the endpoint's existing header.
- `frontend/vite.config.ts:52–55` uses the Cloudflare Pages adapter. `frontend/wrangler.jsonc` does not configure a separate image storage service.

Default route images are different: `SeoHead.svelte` uses the build-generated static `/og/lawcast-blueprint.png`; only notice details request the runtime renderer. Do not mistake static-image revalidation for repeated dynamic rendering.

## Actual rule evaluation

Relevant rules, in their actual order:

| Order | Rule | Current effect |
| --- | --- | --- |
| 5 | `be60b4d038f34dbda98de7034e9f672d`, public HTML | Allows anonymous or strictly clearance-only GET/HEAD; excludes the nested OG path. HTML TTL is application-owned at 300 seconds. |
| 6 | `c9976a93d4884a0bbc720b3652fec0f4`, sitemaps | Allows the same clearance-only exception; ignores queries only for XML. |
| 7 | `335a264844564074bdd59a678400bcd3`, private bypass | Any nonempty Cookie bypasses except the existing public HTML/XML clearance-only scopes. OG is not an exception. Authorization/non-read/private/API/data guards remain. |
| 8 | `0be7c98c90744351803d450e4ec31eb9`, public images | Only no-Cookie, no-Authorization GET/HEAD. Matches OG and screenshot routes; forces HTTP 200 edge TTL 7,200 seconds, rejects 201+ storage, respects browser headers. |

Four Cloudflare Trace evaluations, all with `skip_response: true`, confirm:

| Request | Private rule matches | Image rule matches |
| --- | --- | --- |
| Anonymous | No | Yes |
| Only synthetic `cf_clearance` | Yes | No |
| Clearance plus synthetic session | Yes | No |
| Synthetic Authorization | Yes | No |

Thus the later image rule does not override private bypass for clearance requests: it never matches them. Changing only one side would leave contradictory eligibility definitions; update both explicitly rather than relying on rule order.

**TTL distinction:** `max-age=300` describes browser freshness. The explicit image status-code rule configures edge retention at two hours. Raising only this header is not a fix for Cookie bypass. Unlike the released HTML policy, image HTTP 200 TTL is still forced by the zone; an eventual endpoint opt-out needs the OG rule changed to honor it too.

## Live HTTP observations

All dynamic image probes use notice `2222755`, one workstation and KIX. They make no concurrent load, use no request no-cache header and do not send actual user sessions. Synthetic clearance values test cache classification, **not** Cloudflare challenge validity.

| Case | Observed result |
| --- | --- |
| Initial bare GET | HTTP 200 MISS, 153,563 bytes, TTFB 1.898153 seconds |
| Three bare repeats | HTTP 200 HIT, Age 24/26/33 seconds |
| Only synthetic clearance | HTTP 200 DYNAMIC, no Age, TTFB 2.103058 seconds |
| Synthetic session | HTTP 200 DYNAMIC, no Age |
| Synthetic Authorization | HTTP 200 DYNAMIC, no Age |
| Query `og_cache_review=1`, repeated | MISS then HIT Age 2 |
| Query `og_cache_review=2`, repeated | Separate MISS then HIT Age 1 |
| Bare HEAD after these probes | HTTP 200 HIT, Age 120, correct PNG length |
| Bare GET after browser TTL elapsed | HTTP 200 HIT at the same KIX PoP, Age 339; the edge retained the original object beyond 300 seconds |
| Invalid notice `0`, twice | HTTP 400 BYPASS twice, `private, no-store` and CDN no-store |
| Static default OG, twice | HTTP 200 MISS then REVALIDATED; browser header has 31-day max-age |

All successful dynamic GET bodies have a valid PNG signature and dimensions 1200×630; saved hashes match across the sampled dynamic representations. Distinct ignored query values create independent edge entries despite identical bytes. This proves avoidable key fragmentation exists, not its share of production traffic.

The initial sandbox curl failed DNS (exit 6); network-enabled read-only curls subsequently succeeded. Sixteen GET header records and the separate HEAD observation are retained/documented. Mixed-Cookie behavior above is Trace evidence, not an additional live GET. Error validation covered HTTP 400 only; no live quota exhaustion, 404/429/5xx injection or deletion occurred.

This is not an organic hit-rate/CPU study. No worker invocation counter was captured. Re-rendering on a DYNAMIC request follows from the matched production SHA's unconditional handler; it was not established by timing alone. No claim is made about global traffic, other PoPs, eviction at 7,200 seconds or the proportion of social crawlers carrying Cookies. A HIT can still have network latency; TTFB alone is not render duration.

## Recommended implementation sequence

### P0: Repair OG Cookie eligibility without changing freshness

1. Re-read v48 or its successor and preserve a complete snapshot. Keep WAF/challenge handling intact.
2. Extend the image rule's Cookie condition **for the exact OG route only** to allow no Cookie or the same strictly parsed, single nonempty `cf_clearance` exception already used by HTML/XML. Preserve the screenshot branch's current no-Cookie-only behavior.
3. Add that same OG scope to the private rule's clearance-only exception. Preserve unknown/session/mixed/duplicate/malformed Cookie bypass, Authorization, method and API/data exclusions. Do not match merely on `Cookie contains cf_clearance`; do not key images by the unique clearance value or strip visitor Cookies to make requests eligible.
4. Retain edge 7,200 seconds and browser 300 seconds initially. This is an eligibility repair, not approval for longer stale images.
5. Platform-validate expressions and both rule changes together. The existing account has expression constraints, including the previously observed one-`concat()` limit; reuse/factor the strict guard rather than copying it repeatedly.

Expected outcome: a warmed anonymous image and a valid clearance-only request share one edge object. Private/session requests remain DYNAMIC. This removes repeated render work in that cohort without a new cache layer. It does not eliminate cold renders for different notices/PoPs.

### P1: Make OG freshness, keys and invalidation an explicit contract

After P0 validation, implement the following as a separate frontend/rule change:

- **Origin-owned success freshness:** `Cache-Control: public, max-age=300` plus `Cloudflare-CDN-Cache-Control: public, s-maxage=7200` only for eligible public PNG success. Noneligible or failed responses retain no-store. Move the OG rule away from forced HTTP 200 TTL to origin-respecting behavior, with explicit non-200 no-storage. Do not carry a forced positive 200 TTL that overrides an intentional no-store response.
- **Separate OG and screenshot ownership where needed:** narrow the existing image rule to screenshots with unchanged settings and introduce one OG rule with the new contract. Check account rule quota before selecting this configuration; it adds one rule. Do not silently change screenshot freshness while fixing OG. No split is necessary for P0.
- **Canonical identifier validation:** replace permissive `parseInt` acceptance with full-string positive safe-integer validation. Current aliases such as a numeric prefix followed by letters can reach the same notice while creating independent edge keys. Reject invalid aliases before backend work, and make the edge scope consistent with the route grammar using platform-supported operators.
- **Query policy:** the current latest-image handler ignores every query. Normalize queries only for that exact representation once equivalence is tested. If introducing meaningful `rev` or renderer/content versions, retain those in the key or put them in the path. Never apply global query ignoring to detail HTML, API, search or revision data. Do not let arbitrary client-supplied version values create unlimited stored variants.
- **Revision semantics:** preserve the existing latest-image behavior as the default. Decide separately whether historical share previews must reflect `resolvedRev`; adding a decorative `?rev=` without fetching that revision is incorrect. A content identity must also cover AI-summary readiness/text/visibility, committee, period, proposer, title, template and font version; a chain height alone is insufficient.
- **Correction/removal procedure:** refresh/verify the origin representation before targeted eviction, check same-PoP MISS then new-content HIT with an untouched control, and verify image/HTML dependencies together. Existing single-file purge acknowledgement did not prove eviction in prior work. The previously verified narrow path-prefix alternative may cover OG descendants, but its actual image behavior must be tested and similarly prefixed IDs reviewed. No blanket purge. Third-party social-preview caches have their own refresh behavior and do not disappear when the Cloudflare cache is purged.

The current PNG URL is mutable; do not mark it immutable or give it year-long caching. Two-hour staleness is the existing edge budget, not a newly agreed correction/removal SLA. If immediate withdrawal is required, prove invalidation first or shorten the explicit budget; a browser can still retain its five-minute copy.

### P2: Optimize residual misses only if measured

Measure comparable 48-hour windows by dynamic-OG path, status, cache status and PoP; separate organic requests from probes. Record backend reads, render count, render CPU/wall time and failures. Do not log Cookie values. A temporary server-side invocation counter is stronger proof than response latency or a cached diagnostic header.

If cold renders still materially dominate:

1. Profile the existing full-detail read and font/Satori/Resvg stages separately. Reuse the backend archive reader; add a compact OG projection at its owning API only if detail payload/query cost is material. Preserve archive lifecycle and summary visibility behavior.
2. Consider a bounded per-isolate in-flight render map only for demonstrated concurrent duplicate misses. It must evict settled/failed entries and key on all actual inputs. It is not a global lock or a replacement for edge caching. A content-keyed PNG cache after detail fetch would save rendering but not the backend read.
3. Consider asynchronous content-addressed PNG generation and R2 only if sparse cross-PoP misses justify global storage. That introduces generation/retry/publication ownership, storage cost, retention and deletion requirements; keep the last valid artifact or a clearly defined fallback without caching transient failures as success. Do not regenerate the entire corpus by default.

Do not add `caches.default` merely because this is a Worker runtime. This application is **Pages advanced mode**, whose generated responses are already demonstrably cached by custom-domain rules. Cache API lookups would still execute the application, are PoP-local, do not tier, and add another key/TTL/invalidation surface. A future migration to Workers must reassess its distinct caching model rather than copying this Pages assumption.

## Acceptance, rollout and rollback

### Required proof for implementation

- Anonymous warm GET and clearance-only warm GET share a HIT/Age sequence and do not increment render/backend-read counters. Use a real browser-issued clearance for end-to-end verification; retain synthetic fixtures for classification tests.
- Session, mixed, duplicate, malformed and unknown Cookies plus Authorization remain uncached. Confirm the unchanged screenshot behavior and all API/data/private guards through platform Trace. Never weaken WAF to obtain test hits.
- Same semantic OG key with different irrelevant queries reuses one object only after normalization is implemented; different meaningful revisions/content identities remain separate.
- HTTP 400/404/429/5xx and render/font/backend failures are no-store and do not become cached HTTP 200 fallbacks. Inject faults locally rather than exhausting production quota.
- Validate PNG signature/dimensions/content, AI disabled/pending/ready transitions, historical-policy choice and two-hour configured freshness versus browser five-minute freshness. A warmed HEAD must remain bodyless and correct. The current route has no explicit HEAD handler; assess cold HEAD's GET fallback cost before adding an inconsistent metadata-only shortcut.
- Test targeted correction/removal eviction and same-PoP refill with a control; record actual content changes, not only purge API success. Do not claim a 7,200-second observation from short repeats.
- Extend the existing frontend TypeScript unit/Playwright suites, including `framework-migration.spec.ts` under real workerd and SEO-image URL assertions. Do not create a separate test runner. Run frontend type checks, guideline checks and the complete `npm run test:e2e:all` gate before any frontend commit. A local workerd test cannot prove production zone-rule behavior; both are needed.

### Rollout order

1. Snapshot and platform-validate the paired P0 rule expressions, then apply atomically after implementation approval. Verify live HIT/private/error boundaries before any optional optimization.
2. Observe the eligible cohort and rendering over 48 hours; retain TTL unless freshness and correction guarantees justify changing it.
3. Implement P1 endpoint/header/rule changes on a frontend feature branch with the full gate and signed publication workflow. Coordinate header deployment and origin-respecting OG rule so there is no accidental unbounded or private-response cache window.
4. Advance to P2 only when residual measurements identify a material bottleneck.

Rollback must re-read the latest ruleset and restore only reviewed changed rule fields/IDs, preserving unrelated changes and screenshot behavior. Restore the exact previous frontend release if P1 changes source. Verify clearance returns to the documented DYNAMIC baseline, anonymous repeats still HIT and private/error responses remain uncached. A separate-copy payload restoration and Cloudflare dry-run should precede production rollback; neither a candidate change nor rollback was executed during this review.

## Sources

- [Pages versus Workers caching](https://developers.cloudflare.com/workers/static-assets/migration-guides/migrate-from-pages/#caching-and-cache-rules)
- [Cache Rules order](https://developers.cloudflare.com/cache/how-to/cache-rules/order/)
- [Cache Rules settings](https://developers.cloudflare.com/cache/how-to/cache-rules/settings/)
- [Cloudflare cache response meanings](https://developers.cloudflare.com/cache/concepts/cache-responses/)
- [Cache API limitations and data-center locality](https://developers.cloudflare.com/workers/runtime-apis/cache/)
- [Previous clearance-only rollout](../84-ssr-cache-strategy/clearance-cookie-rollout.md)
- [Current release, failed file-purge checks and tested prefix alternative](../108-public-html-cache-release/verification.md)
