# Bill-detail SSR overhead and SEO boundaries

## Conclusion and evidence boundary

Analysis on 2026-12-01 JST; application code and production settings were not changed. Frontend source SHA `040083155abe679269947940c31347981b4a1846`, backend SHA `fd7e6de68923985eba4eb181f08f86e255d70dcf`.

**The largest demonstrated removable data burden in the three actual samples is initial change history, not the main text. This is a payload finding, not a Cloudflare CPU ranking.** Route/phase CPU attribution and native-workerd ablation measurements are still absent. The observed script-level CPU percentiles do not identify this route or a component.

Keep the primary title, proposal-reason/main-content text, identifying facts and valid current revision in initial HTML. First-open loading of history is the strongest candidate; archive diagnostics are a smaller secondary candidate. Removing essential text to meet CPU limits would trade away the page's purpose and search reliability before eliminating ancillary work.

## Execution trace and cost ownership

1. Public HTML cache HIT bypasses the document Pages execution. A MISS runs hooks/layout/route. SSR backend reads use server fetch; browser API requests use a separate Pages proxy. CPU, elapsed latency, request counts and response bytes are different measurements.
2. `frontend/src/routes/notices/[num]/+page.server.ts:55-84` starts detail and initial history concurrently and awaits both. Network/DB wait influences TTFB, not equivalent edge CPU. History errors can mark an otherwise valid document unsuccessful and uncacheable.
3. `backend/src/modules/notice/utils/notice-archive-artifact-support.ts:143-283` reads selected archive columns, summary state, artifact size/presence and integrity state. It does not normally return the full archived HTML or screenshot blob.
4. Conditional backend slow paths matter: missing PAL fields can load and regex-parse archived HTML; missing both materialized/legacy integrity results can load HTML and calculate SHA256 (`:661-755`). Normal integrity-state reads return stored results. The fallback computes without persisting a new result here; repeated reads of an unmaterialized row may repeat work. Its production frequency and timing are unmeasured. Do not describe every detail read as either always hashing or never hashing.
5. `backend/src/modules/notice/notice-archive.service.ts:2814-2898` normally reads revision metadata and applies current diffchain overlays. The overlay is required to avoid serving stale immutable snapshot fields, including repaired proposal text. `:2957-3010` also gets latest tracked field values. These backend queries can affect TTFB; their CPU is not Pages CPU. Retain correctness if consolidating reads.
6. Explicit `?rev=` loads the complete history and reconstructs a historical revision on the backend. This is distinct from the bounded 20-event history UI request. Large-history historical URLs deserve their own profile; moving the UI to CSR does not remove this work.
7. Frontend JSON parsing, normalization, Svelte rendering, escaping and hydration serialization consume Pages CPU. The main text is ordinary escaped text with `whitespace-pre-wrap` (`+page.svelte:1102`), not Markdown parsing, HTML sanitization or an LCS comparison.
8. History cards/text comparisons are already behind the closed disclosure (`NoticeChangeTimeline.svelte:267`). Archive diagnostics are also gated (`+page.svelte:1214`). Their data can still be serialized even without child DOM. Lazy snapshot/comparison derived values are not an unconditional default-page cost; profile `cmpFrom/cmpTo` separately.
9. AI summary is a stored string, not on-request model inference. `og:image` is a URL in document metadata; image generation occurs in the separate `og.png/+server.ts` request. It calls the detail API again and renders a PNG, so analyze its cache and CPU separately rather than charging it to document rendering.
10. Discussion data/counts are already CSR. Common SVG/icons/layout are profiling candidates, but neither their appearance nor byte count proves a CPU bottleneck. Version lookup is conditional: known build-time backend version skips network lookup. The local compiled bundle says `web-vitals-test`, so it is a test artifact, not evidence of production version-fetch behavior.

## Reused actual responses and new measurements

Source: six previously captured public API responses under `_workspace/history-csr-analysis-20261201/`. New result: `_workspace/detail-ssr-seo-20261201/payload-breakdown.json`.

Installed `devalue 5.9.4` `uneval` was applied to `{detail, changes}` and independent group-removal variants. These are uncompressed serialization deltas, not complete SvelteKit HTML, network transfer or CPU. Deltas are not additive because serialization shares repeated values. These three relatively short texts do not represent the longest bills.

- Notice 2219321: total 17,587 B; removing history saves 14,683 B (83.5%); removing archive/screenshot metadata alone from detail saves 690 B; primary text 994 UTF-8 B.
- Notice 2200016: total 7,452 B; history saves 3,613 B (48.5%); diagnostics save 690 B; primary text 1,971 B.
- Notice 2218362: total 8,343 B; history saves 4,813 B (57.7%); diagnostics save 796 B; primary text 1,278 B.

All three samples report integrity `passed`; that result alone does not identify which backend integrity branch supplied it.

Priority by current evidence:

1. **Initial history:** largest measured removable serialization; eliminates an initial dependency and failure coupling. First-open CSR, not eager mount fetch. Preserve deep links, cancellation, retries, revision alignment and access to records.
2. **Backend conditional fallback and revision reconstruction:** potentially large elapsed-time/backend-CPU contributors for affected rows. Instrument before ranking; pre-materialize missing fields/integrity through owning repair/scan paths rather than discard verification or correct overlays.
3. **Archive diagnostic fetch:** smaller payload reduction but can remove nonessential backend dependencies if split at the responsible API/service layer. Merely hiding fields or trimming returned JSON after the existing service runs does not remove its DB/hash work. Keep lightweight flags needed for screenshot/export affordances.
4. **Common render/serialization:** profile on longest actual bodies and large-history samples. Do not label main text, icons, JSON-LD or metadata as dominant CPU without evidence.
5. **Meta-keywords:** removable for Google SEO but trivial resource saving; not a CPU-limit fix.

## SEO: keep, defer, remove and improve

### Keep in initial HTML

- Correct successful HTTP response with meaningful content; genuine unavailable/invalid/rate-limited states must keep appropriate status handling. Do not turn errors into cached successful empty pages.
- Descriptive title/H1, the page's proposal-reason/main-content text, bill number, proposer, committee and relevant dates. This route's text is not necessarily the complete attached statutory bill: preserve clear labels and access to source/attachments.
- Stable canonical identity, crawlable navigation, source references and relevant attachment links. Keep robots access and sitemap coherence. A sitemap helps discovery but does not compensate for missing main content or failing responses.
- A useful description for snippet selection; Google may choose another snippet. Unique content is more important than keyword expansion.
- Current diffchain overlays, or the selected historical body for supported `?rev=` views. Correctness is not expendable SSR overhead.

Google can render JavaScript, so SSR is not an absolute indexing requirement. However, moving the unique primary text behind a user click or an additional fetch adds rendering/API dependencies. Google explicitly advises against relying on user interaction to load content. There is no evidence here that taking this trade is necessary.

### Defer without making primary indexing depend on it

- History event cards, old/new values and compare UI; normally closed already. If individual historical events need organic discovery, design a separate crawlable record/archive route rather than expect a first-open API request to be indexed.
- Integrity diagnostic detail, SHA256 values, raw HTTP metadata, screenshot modal data and export contents. These support provenance and trust but are not prerequisites for indexing the main bill text. Keep concise provenance/source information and any required user affordances.
- Share interactions, polling, discussion fetching and comparison controls. Several already execute only in the browser; do not count their migration as new savings.

### Optional enhancements versus removable tags

- Keep compact, accurate BreadcrumbList/Article JSON-LD if useful. Structured data aids understanding/eligible rich appearances; it is not an indexing prerequisite and does not guarantee a rich result. Current JSON-LD does not duplicate the entire article body. Validate Article semantics, proposer-as-author and dates; archive time must not silently masquerade as legislative publication time.
- Open Graph/Twitter metadata is mainly for sharing. Removing tags saves little; dynamically rendered OG images are a separate cost center. A cached/precomputed image can preserve sharing without repeated PNG generation.
- Google explicitly ignores `meta name="keywords"`; remove if no other consumer requires it, but expect negligible CPU impact.
- Do not delete canonical/robots/status logic, main text or accurate identifiers to save trivial metadata construction.

### Existing SEO improvement opportunities

- `+page.svelte:1012` opens the source through a button `onclick`. Use a real `<a href>` when implementing this independent navigation; Google cannot reliably extract event-only links. This is a link-semantics issue, not an SSR CPU optimization.
- Canonical uses origin + pathname (`+page.svelte:339`), consolidating `rev`/comparison variants to the current URL. This can be intentional. If historical versions should independently rank, define canonical/indexing policy explicitly; do not casually change it or describe the current policy as a confirmed indexing defect.

## Smallest proof before an implementation claim

Use one deployed code version and frozen representative backend responses: short and very long text, 20+ history events, missing PAL fields, materialized/unmaterialized integrity, historical `rev`, comparison parameters and normal latest view. Compare current behavior, history-on-first-open and diagnostic separation in native workerd.

Measure document CPU p50/p95/p99, end-to-end TTFB, backend query/phase times and edge JSON/render/serialize phases separately; record cold/warm samples and cache HIT/MISS. Include history/API/OG invocations and CPU in totals. Verify primary HTML text, status, canonical, structured-data accuracy and deep-link/revision behavior. A local Node timing or byte comparison is not proof of Free-plan CPU compliance.

For N document views, HTML hit ratio h and history-open request fraction p, current history reads approximate N(1-h), first-open CSR reads Np. Proxy invocations increase by Np; total CPU savings depend on the removed document work minus added proxy work. Use a post-v47 cache baseline, not the old pre-change HIT rate. See [history CSR trade-offs](../63-progressive-revision-history/csr-tradeoffs-20261201.md).

## Official Google references checked

Fetched on 2026-12-01; HTML snapshots are in `_workspace/detail-ssr-seo-20261201/google-*.html`.

- [JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics): initial HTML, rendering and interaction-dependent content.
- [Search-friendly lazy loading](https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading): Google Search does not click or scroll to load content.
- [Crawlable links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable): anchors with href versus script-only navigation.
- [Supported meta tags](https://developers.google.com/search/docs/crawling-indexing/special-tags): keywords have no effect on Google indexing or ranking.
- [Structured data introduction](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data): understanding content and rich-result eligibility.

## Verification

No application edits, deployment or new CPU benchmark. Reused immutable response fixtures and independently calculated byte deltas. The Korean companion canvas is typechecked against the installed SDK; repository guideline checker result is recorded in the evidence directory. Existing unrelated worktree changes remain intact.
