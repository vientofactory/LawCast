# Public backend API cache rollout

## Applied policy

On December 21, 2026, Cloudflare request-cache ruleset `511d814cdaa047b4b331cd92edc02220` advanced from v49 to **v50**. Its original eight complete rule objects remain identical; two backend-only rules bring the Free-zone request total to ten. Response-cache ruleset `ab1652f797534e83b217b2350e6356b1` advanced from empty v4 through a conservative v5 to **v6**, with three response rules. No application deployment, DNS/WAF change, purge, new Worker or billing change occurred.

The source of truth for the new rules is [ops/cloudflare-api-cache](../../ops/cloudflare-api-cache/README.md). `policy.py` generates complete writable candidates from preserved live snapshots, without deploying or mutating the baseline.

| Scope | Edge freshness | Browser freshness |
| --- | --- | --- |
| Reviewed public JSON lists/search/detail/changes/statistics/transparency/announcements/version/packages | 60 seconds | max-age=0 |
| Exactly `/api/stats?view=home` | 60 seconds | max-age=0 |
| Notice OG PNG, archived screenshot, sitemap snapshot | 300 seconds | max-age=0 |
| Non-read, authorization/service-token, other Cookies/Range, unreviewed route, live status, discussions, subscriptions, exports | No storage | no-store |
| Errors, partial/redirect responses, Set-Cookie, unreviewed origin cache contract, unexpected content type | No storage | no-store |

Only `lawcast-backend.viento.me/api/` is affected. It is served through the proxied wildcard DNS. DNS-only authenticated `lawcast-origin.viento.me`, localhost and direct origin requests do not traverse these rules. Existing backend admission/rate-limit controls remain necessary for those paths, unique cache keys and cache misses.

Requests allow anonymous or the existing strict single clearance-only Cookie grammar; all query parameters and the default Origin cache key remain intact. Clearance fixtures establish eligibility, not challenge validity. No WAF challenge was disabled. No private/no-store origin directive is removed. Response TTLs require a reviewed exact Cache-Control contract (or no header); unknown CDN directives and duplicate Cache-Control fail closed.

## Deployment sequence and findings

Both request/response payloads and both baseline rollback payloads passed Cloudflare `dry_run=true`. Immediately before first application, full live snapshots were compared to their preserved baseline. Response protection was applied before request eligibility. These two phases are not an atomic transaction.

The initial response guard incorrectly assumed that an absent map key has length zero. Cloudflare missing map keys evaluate to nil; `len(missing) eq 0` is false. The initial deployment therefore safely marked all public responses no-store, with no leakage but no cache reuse. Read-only Cloudflare documentation identified the root cause; v6 uses missing-key-safe header checks. Both unsuccessful initial HTTP results and the corrected results are retained, rather than relabeled as passes. A proposed temporary version-only diagnostic ruleset mutation was rejected by the reviewer and never executed; no alternate diagnostic mutation was attempted.

A few first reads during propagation/expiry returned BYPASS. The complete final run required every public second read to be HIT; all passed. No freshness or isolation assertion was relaxed to obtain that result.

## Verification

Evidence: `verification-artifacts/backend-api-cache-20261221/`.

- Seven native Python policy regressions pass. `verify_evidence.py` checks readback, unchanged original rule objects, all live acceptance conditions and recorded request Trace classifications.
- **37 paired Cloudflare Trace requests** pass exact public/private eligibility and unchanged normalization/configuration/firewall matched-rule checks. A raw extra cache-parameter trace node was initially compared as if it were a security phase; the final check explicitly compares the actual original security phases. Trace does not execute the origin when `skip_response=true`, so it is not treated as cache storage proof.
- Trace does not support HEAD. Live HEAD version returns 200 and live HEAD OG returns 404/no-store/BYPASS. The first HEAD version can be BYPASS on revalidation; this is not reported as a HIT.
- **30 final curl reads** cover 15 cohorts. Nine public cohorts have second-read HIT: version, detail, two distinct archive limits, sitemap, clearance-only and three Origin conditions. The two archive query bodies differ and each reuses its own bytes. CORS allowed-origin responses expose only the expected origin; absent/disallowed-origin cached responses do not inherit it.
- Session, Authorization, runtime stats, invalid semantic request (400), missing detail (404), and not-yet-deployed OG (404) have no HIT/Age and retain no-store. This does not claim rate-limit exhaustion or injected 5xx coverage against production; non-200 status exclusion and the policy tests cover those settings.
- Actual screenshot JPEG returns MISS then HIT with identical bytes under the 300-second image rule. Sitemap snapshot also returns HIT with Age over 100 seconds.
- An isolated version query confirms **MISS → HIT → REVALIDATED after 65 seconds**, with identical bodies, verifying the 60-second JSON freshness independently of readback. The 300-second expiry was not waited out.
- Python urllib's default client was rejected with 403 by the existing Cloudflare protection before and after application. Those rejected-client logs are preserved separately; they are not counted as successful cache probes. The successful final probe uses ordinary curl, as did the original four successful pre-change inspections. No performance comparison combines these different clients.
- Root guideline checker and diff checks pass. No backend/frontend source changed in this follow-up, no service commit/PR/deployment was made, and their full application test suites were not rerun for a rules-only change.

## New OG endpoint boundary

Production backend still returns `Cannot GET /api/notices/2223999/og.png` (404); the new endpoint exists only in the local branch. Before this rollout the public PNG-suffixed 404 was observed with an inherited 31-day max-age and cache MISS. The new policy prevents that error from being stored and sends no-store. The new path is eligible for 300-second caching only when a future backend release returns a successful PNG. Actual production OG 200/HIT is therefore **not** claimed, and no application release was silently performed.

## Restoration and remaining limits

The copy-only `ROLLBACK.sh` restored the original eight request rules and empty response ruleset on an independent JSON copy. Original SHA256 values match and the modified fixture remains changed. Baseline Trace records provide the original classification; production rollback was not performed.

Operational rollback must re-read both current phases, remove only this policy's five `lawcast_backend_` refs, preserve unrelated subsequent edits, dry-run and read back. Remove request eligibility first, then response settings. Do not blindly PUT the complete historical zone snapshot.

Edge HITs avoid origin calls on those requests, but no organic hit ratio or server CPU reduction was measured. High-cardinality queries, cold PoPs and authenticated/uncached paths still reach the origin. Request Cache Rule quota is now 10/10. Emergency corrections/deletions need targeted URL/query/Origin invalidation or expiry; no global purge was performed.
