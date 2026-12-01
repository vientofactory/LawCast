# Revision History CSR Trade-offs

## Verdict and scope

Analysis only on December 1, 2026 JST. No application, deployment, API contract or production cache configuration changed. Frontend source SHA: `040083155abe679269947940c31347981b4a1846`; backend source SHA: `fd7e6de68923985eba4eb181f08f86e255d70dcf`.

Removing the initial history fetch from the detail server loader reliably removes that fetch, frontend response decoding/parsing and history serialization from an uncached document execution. It does not guarantee a material total Pages CPU reduction, a lower TTFB, fewer billed invocations, or elimination of the Workers Free CPU-limit failures.

Prefer first-open CSR over unconditional post-hydration CSR if implementation is authorized. Keep the primary bill body, metadata and historical `rev` resolution server-rendered. Reuse the existing cursor API and notice-scoped history owner rather than adding another history service.

## Current execution path

- `frontend/src/routes/notices/[num]/+page.server.ts:55-84` starts detail and initial change history reads concurrently. It awaits both. A history failure calls `markResponseFailure(locals, err)` even though it returns a recoverable history error; `frontend/src/hooks.server.ts:18-35` can therefore turn the document into an uncached failure status.
- `frontend/src/lib/api/client.ts:600-626` uses the same `getNoticeChanges` API for server and browser reads. Default page size is 20; backend maximum is 100. `backend/src/modules/change-tracking/change-tracking.service.ts:1077-1131` uses an event-first `limit+1` query and a detail-row read for those event IDs. This is not an unbounded full-history query.
- `frontend/src/routes/notices/[num]/+page.svelte:78-187` initializes the first page from SSR and already fetches older pages on the client with an exclusive cursor, cancellation, generation guards and merge validation. The requested change concerns the initial page, not the existence of CSR pagination.
- `frontend/src/lib/components/NoticeChangeTimeline.svelte:256-267` renders a summary/count, then gates its record/comparison subtree behind `{#if isOpen}`. The default detail page starts closed. Moving history to CSR does not newly remove twenty fully rendered record cards from the default HTML; they are already absent.
- `frontend/src/routes/notices/[num]/+page.svelte:678-714` derives revision snapshots and comparison fields. The compiled SSR entry wraps these in lazy `derived` functions. Ordinary URLs without comparison parameters do not read the snapshot reconstruction branch through `selectionIssue`; comparison parameters can force snapshot/field work through component props even while the disclosure initially remains closed. The default closed branch does not run the full inline text-diff UI.
- SSR `handleFetch` forwards same-origin `/api` reads directly to the backend (`frontend/src/hooks.server.ts:77-95`). A browser CSR request instead enters the separate Pages API proxy (`frontend/src/routes/api/[...path]/+server.ts:145-175`), which streams the upstream response. The current cache rules bypass `/api/*`, so a cached document does not make its subsequent CSR history API free of Pages invocations.

Compiled evidence: `frontend/.svelte-kit/output/server/entries/pages/notices/_num_/_page.svelte.js:440-488,1307-1324,1571-1590`; Svelte SSR's lazy derived implementation is `frontend/node_modules/svelte/src/internal/server/index.js:495-511`. Generated output is supporting evidence; source owns the behavior.

## Observed payloads

Six read-only production requests returned HTTP200: the current detail and initial history for each of three notices. Raw evidence lives in `_workspace/history-csr-analysis-20261201/`. The history API does not return the entire archive history; all three sampled first pages happen to be terminal.

| Notice | Initial records | History JSON response bytes | Serialized data bytes with history | Serialized data bytes without history | Serialized delta bytes | Local gzip delta bytes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2219321 | 15 | 38,853 | 17,587 | 2,904 | 14,683 | 2,604 |
| 2200016 | 2 | 5,838 | 7,452 | 3,839 | 3,613 | 1,178 |
| 2218362 | 2 | 7,581 | 8,343 | 3,530 | 4,813 | 1,189 |

Method: installed `devalue` 5.9.4 `uneval({ detail, changes })` versus `uneval({ detail })`, with actual unwrapped response data. Gzip values use local `node:zlib` default compression on those strings. They are not full SvelteKit HTML deltas, actual Brotli/network transfer sizes, measured edge CPU times, or representative corpus percentiles. Reference/string deduplication makes the 38,853-byte history response different from its marginal serialized contribution. No cold/warm workerd A/B render benchmark was performed.

## CPU, latency and invocation trade-offs

### Document CPU

A successful cold document loses one history response's parsing, data serialization and small summary/sort work. Depending on URL parameters, snapshot/field comparison work can also move. Backend database CPU is a different machine's work and cannot be counted as Pages CPU saved. Waiting on the history network request is wall time, not Workers CPU.

The current parallel wait is approximately `max(T_detail, T_history)` plus render/serialization. Without the initial history read it is approximately `T_detail` plus the smaller render/serialization. If detail is slower, removing history wait need not improve TTFB. Historical network tails can be improved without implying the same CPU reduction.

### Account-level work

For a simplified document-navigation cohort, define:

- `N`: document views; `h`: HTML edge HIT fraction; `p`: fraction that triggers one initial client history request, including any JavaScript-rendering crawler requests.
- `C_history`: marginal Pages CPU for initial history work inside a cold SSR document.
- `C_proxy`: Pages CPU for the added browser history proxy invocation, not backend SQL CPU.

Current initial history backend reads are about `N(1-h)`. First-open CSR reads are about `Np`. CSR reduces those reads only if `p < 1-h`. Total related Pages invocations change from about `N(1-h)` to `N(1-h)+Np`; the internal SSR fetch did not itself create that separate Pages API invocation. Existing unrelated client APIs, SPA data navigation, older history pages, retries and repeated opens are excluded from this simple model.

Approximate net Pages CPU saved is `N(1-h)C_history - Np C_proxy`, before secondary cacheability/failure effects. Its sign is not guaranteed without measurements. If history is automatically fetched on mount, `p` can approach the JavaScript-executing view fraction and the new API requests can dominate when HTML is often HIT. HTML-only crawlers may not fetch it, but Google can execute JavaScript; do not assume zero bot CSR traffic.

Hypothetical examples for 1,000 document views:

- At `h=10%, p=10%`, initial backend history reads fall from 900 to 100, while related Pages invocations rise from 900 to 1,000.
- At `h=90%, p=20%`, reads rise from 100 to 200 and related Pages invocations rise from 100 to 300.

The earlier 0.08% detail HIT observation was measured before [cache ruleset 47](../92-sitemap-indexing-investigation/cache-reinforcement-20261201.md), not a valid post-change `h` baseline. Extending document cache retention makes unconditional CSR's request amplification more important to consider. Savings apply to uncached execution, not a document already served directly at the edge.

## User experience, reliability and indexing

- **First-open delay:** first-open CSR adds hydration plus an API round trip before records are ready. Preserve layout/focus and show an explicit pending/error state. A never-loaded list is not an empty history, and must not show a false zero count.
- **Failure isolation:** an ancillary history timeout currently can make an otherwise valid main document non-cacheable/non-200. Separating history can preserve primary content HTTP200, indexing eligibility and HTML cacheability while showing a history-only error. This is a concrete reliability benefit separate from uncertain CPU magnitude.
- **Deep links and comparison:** `timeline`, `cmpFrom`, `cmpTo`, `cmpShowAll`, revision navigation and fragments must trigger the required first page before positioning/validating selections. A record not loaded yet is not an invalid revision. Preserve contiguous exclusive-cursor loading, cancel stale notice requests and avoid automatically downloading every page without a bound.
- **Historical body semantics:** `?rev=` remains SSR so direct historical-body URLs, status validation and primary content do not depend on history hydration. Moving the comparison interface does not require moving all historical bill content.
- **SEO:** retain bill title/body/proposer/date/canonical in SSR. The closed history cards are already absent from default SSR HTML, so removing their serialized state is not equivalent to deleting the primary indexed text. Lazy first-open content can be less discoverable to search engines; if revision history itself must rank, a dedicated server-rendered history representation is a separate product decision. The existing closed interaction already limits no-JavaScript record access, but losing the initial count is still a visible change.
- **Client cost:** JSON parsing, snapshots and comparisons shift onto the user's device; they are not eliminated. Mobile devices can pay more latency/CPU on first open. A static import also keeps history code in the bundle; data deferral alone is not code splitting. Actual lazy imports are optional and need bundle/runtime measurements.
- **Freshness:** browser history can be newer than the five-minute cached body. Display the body revision/loaded history boundary clearly, retain older pages during refresh and do not silently apply a newer history snapshot to a historical body.

## Recommended acceptance and measurement

Implement only after explicit approval. The narrow candidate is: remove the first-page history wait from the ordinary detail loader; fetch once on first open; share the existing history owner/pagination logic; automatically fetch for history/comparison deep links; isolate history failures; keep primary and `rev` SSR. Avoid recreating an eager blocking count endpoint only to preserve the collapsed badge; reuse genuinely available metadata or label the history as not yet loaded.

Before claiming a CPU improvement, compare the same frozen real payloads and source version across current SSR, eager CSR and first-open CSR:

1. Include zero/two/fifteen/twenty-plus-record and long-before/after-value cases, ordinary and comparison URLs. Use native workerd for cold-document CPU, not only Node wall time or network TTFB.
2. Measure document CPU p50/p95/p99, HTML bytes, history proxy CPU, total Pages invocation counts, backend reads and first-open latency. Separate cache HIT, MISS and expired cohorts. Record the real history-open/deep-link fraction rather than inventing it.
3. Preserve full cursor and 125-record regressions; test history 429/5xx/timeout with primary body success, repeated-open deduplication, stale-response cancellation, navigation/back, retries, comparison selection, hydration and accessibility.
4. After a release, inspect a bounded comparable production window for CPU-limit outcomes and eligible cache behavior. Do not declare the account-wide limit problem fixed from a smaller JSON payload or a passing local UI test.

## Analysis artifacts

- `payload-measurements.json`: response/record sizes for the three sampled notices.
- `serialization-comparison.json`: devalue/gzip method and all observed deltas.
- `changes-*.json/.headers`, `detail-*.json/.headers`: original public responses.
- The current source/deployment/cache configuration remains unchanged by this analysis.
