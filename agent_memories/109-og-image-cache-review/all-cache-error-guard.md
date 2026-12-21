# Shared LawCast error cache guard

## Applied change

The user requested a default prohibition on caching incomplete/error responses across all LawCast cache rules. The response-cache ruleset advanced **v6 to v7**, appending `lawcast_all_non200_no_store` as its last rule. The complete request ruleset remains **v50**, byte-object identical; its successful TTLs, private eligibility, query/Origin keys and all unrelated services are unchanged. The preceding three backend response rule objects are also identical.

The guard covers every path on `law.viento.me` and `lawcast-backend.viento.me`, including long-lived immutable assets, HTML, OG/screenshots, sitemap, static default images and public API. It sets `no-store` and `max-age=0` for origin status codes other than 200/304. A 304 is revalidation of an existing normal representation, not a new body; it remains usable. This status-based rule does not identify an application that incorrectly returns an error with HTTP 200. Informational 1xx responses are not processed by Cache Response Rules and are not stored as new representations.

Cloudflare response-cache settings take precedence over request-side forced TTLs. This uses one response-rule slot, not another request Cache Rule; request quota stays 10/10. No WAF, DNS, paid resource, application source/deployment or successful freshness setting was changed.

## Source and regression protection

[policy.py](../../ops/cloudflare-api-cache/policy.py) now includes the common guard at the end of newly generated policies. [error_policy.py](../../ops/cloudflare-api-cache/error_policy.py) adds only this guard to an existing snapshot without changing the preceding rules. Duplicate application requires explicit reconciliation. Nine native Python policy tests pass; the scope test was updated to distinguish the exact shared frontend/backend host set from the pre-existing backend-only rules.

Both candidate and original-response rollback payloads pass Cloudflare dry-run. Complete original request and response snapshots were compared immediately before application. Readback verifies the unchanged request rules and unchanged preceding response rules.

## Actual evidence

Evidence: `verification-artifacts/lawcast-cache-errors-20261221/`.

- Before applying the guard, the nonexistent immutable JS path `/_app/immutable/lawcast-error-cache-check-20261221.js` returned **404 MISS then 404 HIT**, with browser `max-age=31536000`. This reproduced the long-lived negative-cache gap.
- A new nonexistent immutable path after application returns **two 404 BYPASS**, `no-store, max-age=0`, without Age.
- The original pre-populated test URL still returned **404 HIT / Age 71** after rule application. This proves that an origin-response guard does not retrospectively evict cached negative objects.
- Only that exact test URL was purged. The same original URL then returned **two 404 BYPASS/no-store**, without Age. No zone or hostname-wide purge was performed.
- Backend OG remains not deployed and returns **two 404 BYPASS/no-store**.
- Successful frontend static PNG and backend version requests remain 200 with identical repeated bodies and HIT/REVALIDATED. Conditional frontend image read returns **304 REVALIDATED**, without no-store. Successful requests were not all claimed as HIT: the first backend version could be BYPASS on existing revalidation and the frontend default PNG was REVALIDATED.
- `verify_errors.py` asserts the original reproduced gap, six final negative responses, healthy object/revalidation preservation and readback invariants. Root guidelines and diff checks pass.
- No intentional production 5xx/206 injection was performed. Their exclusion follows from the exact reviewed predicate and unit tests, not a claimed live fault experiment.

## Existing objects and rollback

Already-cached errors other than the known test URL have not been inventoried or globally purged; they can remain until expiry or targeted purge. CDN purge also cannot remove previously cached browser responses. A blanket purge would evict normal objects and create avoidable cold-render/origin load, so it was not performed. Known production error URLs need selective URL/query/Origin purges as discovered.

The copy-only executable `ROLLBACK.sh` restores the complete original v50/v6 JSON bundle on an independent modified copy and verifies hashes. Production remains v50/v7. An operational rollback must re-read the response ruleset and remove only `lawcast_all_non200_no_store`, preserve unrelated subsequent changes, dry-run and read back; the request ruleset does not need to be written.

References: [Cloudflare Cache Response Rules precedence](https://developers.cloudflare.com/cache/how-to/cache-response-rules/#relationship-with-cache-rules), [304 semantics](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/3xx-redirection/#304-not-modified), [preceding backend rollout](backend-api-cache.md).
