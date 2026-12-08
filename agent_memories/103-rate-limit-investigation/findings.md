# Local rate-limit investigation

## Scope and result

Investigation on 2026-12-08; no application code, limits, configuration, commits or deployments changed. Frontend `0f3642791a8bd8b1079301e6685dd32c11e22be2`; backend `ee58359`. Both service worktrees remained clean.

**HIGH: The limiter counts over an inactivity session, not a fixed or sliding 60-second request window.** Each accepted request resets the full cache TTL. Requests separated by less than 60 seconds therefore accumulate across minutes. Rejected requests do not renew TTL. This affects both API and discussion limiters.

## Settings and ownership

- `backend/src/modules/shared/api-read-rate-limit.service.ts:20-21`: standard 60 and expensive 30; each uses 60-second TTL.
- `backend/src/modules/shared/api-read-rate-limit.service.ts:58-69`: key includes bucket and hashed client IP, not route; successful increments rewrite TTL. Expensive archive/search/change-feed/proposal-stat/semantic-search endpoints share a budget. Standard announcement and semantic-status reads share a separate budget. Not every backend read uses this limiter.
- `backend/src/modules/cache/cache.service.ts:398-400`: `setNumber` delegates to cache `set` with supplied TTL.
- `backend/src/modules/discussions/discussions-rate-limit.service.ts`: reads 300 per scope, writes 10 shared; same TTL-reset pattern.
- `backend/src/modules/shared/api-read-rate-limit.service.ts:63`: every rejection reports a fresh 60-second wait rather than remaining TTL; the filter copies that value into `Retry-After`. Screenshot countdowns of 47/55 seconds are compatible, not proof of a specific source.
- Backend `fcd0bf7` adds per-key serialization; limits and TTL behavior are unchanged. Concurrent requests now count reliably instead of racing and undercounting.

## Reproduction and verification

Executed actual limiter source through TypeScript `transpileModule` and VM, using actual `KeyedSerialQueue` and Nest exceptions, stubbed IP/logger boundaries, and a deterministic cache implementing TTL replacement. No HTTP load or real clock delay. Literal output: `/private/tmp/lawcast-rate-limit-audit/PROBE.txt`; process exit 0.

- Standard, every 30 seconds: 60 accepted; request 61 rejected at t=1800 seconds; expiry t=1830, reported retryAfter=60.
- Expensive, every 10 seconds: 30 accepted; request 31 rejected at t=300 seconds; expiry t=350, reported retryAfter=60.
- Standard, every 61 seconds: 100 accepted, no rejection.

This proves the algorithm against a TTL cache model, not a timed integration run against the user's live Redis/backend.

Existing owning-runner command: `cd backend && npm test -- --runInBand --testPathPatterns='api-read-rate-limit.service.spec|discussions-rate-limit.service.spec'`.
Result: 2 Jest suites / 16 tests passed; vendor security prerequisite 3 passed; exit 0. Existing tests cover thresholds, IP identity and concurrency, but not elapsed-window reset semantics.

## Frontend frequency comparison

- `76eeb35..0f36427` (compact header and PWA): no changes to API client, home server loader, real-time reader, urgent poller or home change example. Connection notices use browser events; saving uses already-loaded payload/local storage. Detail history metadata uses shallow navigation. No new automatic backend polling found in this range.
- Earlier `95d79c4` (2026-12-03) introduced `HomeChangeExample`: immediately and every 60 seconds while visible, one `/notices/changes` request plus optionally one `/notices/:num/changes` request. The first consumes expensive budget. Relative to its parent: +1 to 2 initial reads and +1 to 2 reads/minute while home remains visible.
- Source-derived normal home entry: four server page reads, one urgent read, one recent-discussion read, one to two example reads = 7 to 8 API reads, plus optional backend-version fallback (1). Not all consume the same budget. This is a call-graph count, not captured user-session traffic.
- Urgent poller: 60 seconds; recent discussions: 30 seconds. `realtime-read.svelte.ts:101-108` checks every second but only sends when stale/visible, deduplicates in-flight reads and respects cooldown. It is not 1 API request/second.
- Existing body hover preload may run server loaders before a click. Multiple tabs/local callers can also share budgets. These are contributors, not measured attribution for the user's session.

## Incident correlation

See [PWA verification chronology](../102-mobile-pwa-experience/plan.md).

`/private/tmp/lawcast-mobile-ux/GENERATED_ENV_COLLISION.txt` records active test Vite configured for mock fixture port 4327, but generated SvelteKit environment changed at 07:47:37 to mock-off/local backend 3001. Source/index did not change. Generator caller remains unidentified.

`/private/tmp/lawcast-mobile-ux/FRONTEND_COMMIT_FIFTH.log` contains 330 logged `429 GET /api/announcements/top?urgent=true`, 16 `429 GET /notices/changes`, and 51 `429 GET /notices?` lines. These are log-line counts, not unique backend requests or a per-minute rate. The test incident overlaps screenshot times (07:53:57 / 07:54:09 JST).

Test leakage into the local backend and shared loopback identity are strongly supported contributors. Exact user/test bucket equality and screenshot response origin were not captured; no claim of exclusive causation. SSR has a test-only distinct-IP hook, but browser proxy forwarding does not use it. Direct local requests without forwarded identity fall back to backend peer identity, so automated and manual local traffic can collide.

Later verification used an independent worktree, dependencies and generated outputs. Do not rerun the shared-directory full matrix against a user's dev instance.

## Recommended correction order

1. Correct window accounting at the owning backend limiter/cache layer: preserve atomic admission and a defined time window; compute actual remaining retry time. Cover both limiter implementations and supported cache adapters. Keep write protections and IP attribution.
2. Preserve isolated test outputs/ports/fixtures, keeping automation traffic away from manual local browsing.
3. Consider lazy or one-shot home example loading; distinguish cosmetic examples from genuinely live information. Evaluate hover preloading for expensive list/search routes with request capture before changing it.
4. Measure realistic multi-tab/navigation traffic after the accounting fix, then decide whether shared expensive scopes or numerical thresholds need adjustment. A blind global limit increase would only delay accumulation.

## Remaining evidence gaps

No new live user-browser trace, live Redis TTL sampling, or backend access-log attribution was collected. No product fix was requested or applied. Follow-up implementation needs elapsed-time regression tests, backend quality gates and signed feature-branch publication under repository policy.

## Authorized follow-up

The user subsequently requested implementation and measurement. See [correction and measured traffic](implementation-and-verification.md) for the local candidate, exact proof, unchanged numerical limits and remaining publication gates.
