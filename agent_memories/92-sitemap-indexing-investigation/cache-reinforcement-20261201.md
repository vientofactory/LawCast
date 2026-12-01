# Production Cache Reinforcement

## Applied configuration

On December 1, 2026 at 15:29:09 JST, the existing `law.viento.me` Cache Rules ruleset advanced from version 46 to 47. The canonical Pages deployment remains `4059629a-235f-4619-8c94-e98095b6558a`, release SHA `040083155abe679269947940c31347981b4a1846`. Application source and deployment were unchanged.

Only three existing rules changed; all five other complete rule objects and the eight-rule order/count are preserved:

- Public successful HTML edge TTL is 300 seconds instead of 120. `/legal` joins the existing public scope. Browser bypass and error non-storage remain unchanged.
- Public sitemap XML accepts the same exact single-`cf_clearance` Cookie exception as public HTML. XML queries are excluded from the sitemap rule's cache key because XML generation depends on origin/path, not query. Free-plan platform validation and real different-query HITs confirm support. This normalization does not apply to HTML, revisions, searches, APIs or images.
- The private-bypass rule shares the expanded clearance-only public scope. Its guard is factored once because this account permits only one `concat()` call per expression. Session/mixed/unknown/malformed cookies, Authorization, private/API/data routes and non-read methods remain bypassed.

## Ownership and freshness

`frontend/src/lib/server/sitemap.ts` validates a complete snapshot, separates XML caches by path and bounds generation freshness. The route handlers ignore query parameters for XML output. The existing maximum one-hour residual sitemap TTL was not increased.

`frontend/src/routes/notices/[num]/+page.server.ts` loads public archived detail/history; failure paths mark non-200 responses. [Realtime SSR isolation](../84-ssr-cache-strategy/release.md) already moved discussions/counts to 30-second visible-browser reads and urgent announcements to a shared 60-second revalidation. Those APIs remain uncached. Archive HTML metadata can now be five minutes old rather than two; browser caching remains bypassed. First-request CPU risk is not removed by a longer TTL.

The list and semantic-search routes retain per-request and bypass behavior described in [frontend notes](../repo/frontend-notes.md). No global query normalization, arbitrary Cookie exception, API caching, new cache service or extra rule was introduced.

## Verification

Ignored evidence: `_workspace/cache-reinforcement-20261201/`.

- Original SHA256: `8fe380b11ea06a3c0dca24ddf97c5a53e69f344f07d8dbf3c5ba1ff9b7169af6`. The modified copy, unified diff, exact commands/results and executable separate-copy rollback are `MODIFIED_FILE.json`, `DIFF_FILE.patch`, `VERIFICATION.txt`, `ROLLBACK.sh`.
- Cloudflare candidate and rollback-payload dry runs pass. The rejected first dry run exceeded the one-`concat()` expression limit and persisted nothing; the corrected expression factors the guard once.
- Structural baseline/modified checks pass. Independent rollback restores the exact original bytes and baseline 120-second/uncached-legal/clearance-XML-bypass/query-distinct behavior. Production remains modified.
- Paired Cloudflare Trace: 25 cases pass, with identical WAF phases. Covers public HTML/revision, legal, XML, mixed/duplicate/empty/wrong-case/trailing-delimiter cookies, auth, API/data, list/search/changes/status/discussions, POST, images and immutable assets. Trace skips origin execution.
- Baseline and modified live checks each use 22 requests. Legal repeat, clearance XML repeat and second XML query change from DYNAMIC/DYNAMIC/MISS to HIT/HIT/HIT. Nine private/bypass controls and six expected-error requests stay uncached. No unexpected HTTP errors occur.
- A seeded detail key remains HTTP200/HIT at Age 163 seconds, beyond the old TTL of 120. This directly verifies the new retention rather than inferring it from headers.
- Real ChatGPT Computer Use verifies archived content/history, completion of a discussion reload and navigation to the legal notice. No user-content write is performed.
- Final control-plane re-read matches all intended writable fields and the unchanged Pages SHA. No blanket purge, security setting, runtime binding or billing change occurs.

## Rollback and limits

`ROLLBACK.sh` accepts an explicit independent-copy path, verifies the original/modified hashes and rejects overwriting either preserved source artifact. Its production behavior is intentionally not implied. `rollback-payload.json` passed platform dry-run; an operational restoration must re-read current state and restore only the three modified IDs while preserving unrelated subsequent changes.

No live outage or quota-exhaustion test was induced. These finite probes prove configuration and cache behavior, not a future organic HIT-rate or CPU-error reduction. The prior [indexing/headroom audit](reaudit-20261201.md) remains the historical baseline; its version-46/120-second observations precede this deployment.
