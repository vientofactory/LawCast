# OG Clearance-Only Cache Rollout and Measurements

## Applied change

On December 21, 2026 at **04:43:37.495206 UTC**, the existing Cloudflare request-cache ruleset advanced atomically from **v48 to v49**. This applies P0 from [the review](plan.md), not the deferred origin-header/query/content-version work.

Only the `expression` fields of two existing rules changed:

- `335a264844564074bdd59a678400bcd3`, private bypass: the existing strictly clearance-only public exception now also covers the single-segment `/notices/<num>/og.png` route for GET/HEAD without Authorization.
- `0be7c98c90744351803d450e4ec31eb9`, public images: its original no-Cookie branch remains intact; a strictly clearance-only OG branch is added. Screenshot requests do not receive this exception.

The guard is reused verbatim from the existing public HTML rule: exactly one Cookie header, exactly one nonempty case-sensitive `cf_clearance`, raw/parsed equality, and the existing delimiter/whitespace/quote/backslash exclusions. The Cookie's value is not part of the cache key. This changes cache eligibility, not Cloudflare challenge validation or application authorization.

The eight-rule order/count and all action parameters are unchanged, including **edge 7,200 seconds**, browser respect-origin (**300 seconds** from the endpoint), non-200 storage rejection and existing query-sensitive keys. Final readback matches the reviewed candidate; the other six complete rule objects are unchanged. The response-cache/configuration rulesets, Pages deployment `23905cc3-2f08-41bd-913e-7709e1b0c044` and frontend SHA `72ffa5658ddedd1a258674b7e5786d801e862559` are unchanged. No application deployment, purge, WAF change, storage binding or billing change occurred.

## Platform and rollback verification

Local evidence is retained in ignored `verification-artifacts/og-cache-rollout-20261221/`:

- `ORIGINAL_FILE.json`: preserved original v48 and SHA256 in `manifest.json`.
- `MODIFIED_FILE.json`: changed fixture, deliberately left modified.
- `DIFF_FILE.patch`: exactly the two expression changes.
- `VERIFICATION.txt`: commands, inputs, literal results, exit statuses and limitations.
- Executable `ROLLBACK.sh`: restores only an explicit independent modified copy, rejects preserved sources/symlinks/hardlinks and verifies original/modified hashes. It was tested on `rollback-copy.json`, which now equals the original bytes.
- `deploy-payload.json` and `rollback-payload.json`: both pass Cloudflare `dry_run=true`. Production was re-read and compared against the original writable fields immediately before the atomic PUT.

Twenty-eight **paired** Cloudflare Trace cases pass before/after, using `skip_response: true`. Only the two test values representing valid clearance-only OG Cookies change from private bypass to image eligibility. Session, mixed/reversed, duplicate, empty, trailing-delimiter, space, quote, wrong-case, comma, backslash, unknown Cookie and Authorization cases remain bypassed. POST, nested OG paths, APIs/data/list/discussion/status and clearance-bearing screenshots remain bypassed. Anonymous screenshots, existing HTML and sitemap behavior are unchanged. All recorded firewall/configuration phase evaluations are identical for their paired requests.

Trace does not execute the origin or prove HTTP success. HEAD is checked live. Local fixture restoration plus the original platform trace establish the restored baseline classification; production rollback was not performed. An operational rollback must re-read current rules and restore only these two expressions while preserving unrelated subsequent changes, then dry-run and check live behavior.

## Real browser measurements

Both primary phases use an isolated Chromium context to receive an actual `cf_clearance` through Cloudflare JavaScript Detections. Each of six subsequent image navigations gets a fresh context with only that genuine Cookie, so neither browser-local image caching nor an application/session/analytics Cookie contaminates the result. Cookie values are held in memory and never serialized. Request cache-bypass headers are absent, service workers are blocked, and every image is HTTP 200 / 1200×630 PNG. The fixed URL is `/notices/2222755/og.png?og_clearance_rollout=20261221`.

| Measurement, KIX only | Before v48 | After v49 |
| --- | --- | --- |
| Fresh-context image navigations | 6 | 6 |
| HTTP 200 | 6/6 | 6/6 |
| Edge HIT | 0/6 | 6/6 |
| DYNAMIC | 6/6 | 0/6 |
| Median browser TTFB | 638.943 ms | 335.561 ms |

The after column is a standalone sequential run after the curl controls finish. The first after-browser run, which overlapped those controls, is retained as `browser-modified-overlap.json` (also 6/6 HIT), but is excluded from the primary timing comparison. An exploratory existing-browser observation was excluded because analytics Cookies were present; the user's cookies were not changed and the audit tab was closed.

The observed median is about 47.5% lower, but six samples from one workstation/PoP are not field percentiles or a causal global latency estimate. A deliberately warmed key does not establish the organic HIT ratio. No server invocation/CPU counter was added: avoided rendering follows from the edge HIT path and the unchanged unconditional-render handler, not a measured render counter.

## HTTP controls and unresolved resource errors

Each complete phase executes the same 18 sequential curl GETs, without a Cookie jar or a cache-bypass request header. The three synthetic clearance-only OG reads change from **503/DYNAMIC, 200/DYNAMIC, 200/DYNAMIC** to **three HTTP 200 HITs**, sharing the previously warmed anonymous object at Age 202/202/203. Successful dynamic image bytes match across the two phases. This synthetic-Cookie result verifies classification, not challenge validity; the real browser above provides the genuine-Cookie proof.

- Anonymous repeated OG requests remain HIT.
- All five private controls (session, mixed, Authorization, unknown and duplicate Cookie) remain DYNAMIC without Age, including when the application/runtime errors.
- Repeated real HTTP 400 and 404 remain uncached with no-store. They move from DYNAMIC to BYPASS for the newly eligible clearance branch, but never become HIT.
- Anonymous screenshot repeats remain HTTP 200 HIT; clearance-only screenshots remain HTTP 200 DYNAMIC.
- A clearance-only HEAD returns HTTP 200 HIT, Age 307, `Content-Length: 153563`, and the unchanged browser `public, max-age=300` policy.

**Remaining limitation:** the strict HTTP-status suite is **not green** in either phase. The complete baseline has **6/18** HTTP 503 responses and the modified phase has **4/18**, all `error code: 1102`, DYNAMIC, no Age and no-store. Modified failures occur only in the intentionally uncached session/Authorization/unknown/duplicate controls, not the clearance-only HIT cohort. Earlier baseline attempts stopped at a mixed-Cookie 1102 and a clearance-only 1102; both original partial runs are preserved under `baseline-attempt1/` and `baseline-attempt2/`. The final runner collects all failures and still exits 1; no status assertion was removed or relaxed.

Cloudflare documents 1102 for Worker resource-limit failures, including CPU and memory. This investigation does not distinguish the invocation outcome. The cache rule repair does not fix cold or deliberately bypassed rendering resource limits. The counts are tiny, controlled and differently cached; **6/18 to 4/18 is not evidence for an organic error-rate improvement**. A separate renderer/runtime profiling task is needed if those paths must reliably render within the current limits.

The independent cache-policy checker passes all storage/isolation assertions while explicitly reporting those failed HTTP-status suites. It does not rename the status failures as successes.

## Follow-up boundary

Keep the current TTL and observe organic path/PoP cache reuse over a comparable 48-hour window before further architecture changes. Query normalization, origin-owned OG freshness, targeted correction/removal invalidation and content/revision identity remain the separate P1 work in [the plan](plan.md). No claim is made about an observed 7,200-second expiry, actual content deletion, cold cross-PoP renders or third-party social-preview refresh.

Reference: [Cloudflare Worker limits and 1102](https://developers.cloudflare.com/workers/platform/limits/).
