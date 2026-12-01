# Detail SSR first-open history optimization

Release follow-up: [completed release and production verification](../17-ssr-payload-minimization/release-verification-20261201.md). Historical implementation-stage statements below describe their original checkpoint.

## Implementation

Follow-up: [CSR loading hierarchy and MCP verification](../91-frontend-design-mcp/csr-loading-ux.md) adds shared loading presentation and MCP 0.1.8 rules while preserving this first-open data path. The CPU results below describe this original measured optimization, not a new measurement of the presentation follow-up.

Worktree branch: `codex/detail-ssr-deferral-20261201` in the frontend. No commit, release, deployment, backend change or Cloudflare configuration change.

- Removed the initial history API read from the detail server loader, including the mock path. Main content and historical `rev` resolution remain SSR. An ancillary history failure no longer changes the primary document status or cache eligibility.
- Initial history now loads once on first open or a timeline/comparison/fragment deep link. The existing owner, exclusive cursor, generation guard and cancellation remain responsible for older-page loading. A never-loaded list has its own label/loading state, not a false zero or empty history. Failed initial reads retry only on demand. Same-notice revision/comparison navigation preserves loaded pages.
- Initial pages use the existing notice-scoped response validation before attaching records. Selection validation and snapshot comparisons wait until initial history is ready. Scroll positioning waits for first-page loading before measuring the result.
- Extended the existing SSR view mapper with `toNoticeDetailPage`; dropped unused calculated hashes, HTTP export fields, capture status and embedded history. All fields consumed by the actual page, screenshot affordances and archive disclosure remain available. This is frontend serialization trimming, **not removal of backend diagnostic queries**. Deferring these small consumed fields via another full detail request would add duplicate backend/API work; it is not included in this focused optimization.
- Reused ICU date formatters for KST date/time and date-only output. Unit tests compare old and new output, invalid values and day boundaries. No display-format change.
- Preserved title, description, canonical, Article/Breadcrumb JSON-LD, primary text, factual identifiers, stored summary and historical body semantics. No dynamic OG image rendering was folded into the document benchmark.

## Actual A/B evidence

Evidence directory: `_workspace/detail-ssr-optimization-20261201/`.

Three frozen real detail/history responses from the preceding investigation were served by a local fixture. Original and modified sources were built separately with adapter-cloudflare and executed by native workerd. Two runs per variant used B/M/M/B ordering, 30 warmups per notice and five batches of 100 measured uncached document requests per notice: **3,000 measured requests per variant**.

Mean OS CPU deltas include both the local workerd Pages dispatcher and application worker, measured with `ps` around each profiled batch. They exclude fixture-server and HTTP-client CPU, but include local dev routing and profiler overhead. V8 profiles at 100 microseconds are retained to distinguish hotspots from wall time. In particular, Wrangler's development-only routing regex work appears in the profile; it is not attributed to production application functions. These figures are **not Cloudflare billed CPU, production p95/p99, or proof of Free-plan compliance**.

Results from `comparison.json`:

- 2219321: HTML 73,904 → 58,892 B; local gzip 18,134 → 14,803 B; mean local workerd process CPU 5.73 → 4.62 ms/request (19.4% lower).
- 2200016: HTML 63,926 → 59,985 B; gzip 16,269 → 15,036 B; CPU 4.95 → 4.87 ms/request (1.6% lower, small relative to variability).
- 2218362: HTML 65,071 → 59,824 B; gzip 16,239 → 14,964 B; CPU 5.03 → 4.48 ms/request (10.9% lower).
- Equally weighted overall mean: **5.237 → 4.657 ms/request, 11.1% lower**. The two run-pair aggregate reductions are approximately 13.6% and 8.5%, illustrating local variability rather than a universal savings percentage.
- Initial history reads: **3,000 → 0** across the measured document requests. Detail reads remain 3,000 per variant. Opening history later adds a browser proxy invocation; total production cost depends on cache HIT and opening rates, not only this uncached-document saving.
- HTML parsing assertions compare the complete primary text to frozen API text. Title, description, canonical and JSON-LD match between variants after normalizing only the test origin/port. All measured HTTP responses are 200.

Do not use the earlier concurrent trial as the final comparison: browser suites contended with that measurement. Final metrics have the `baseline-final`, `modified-final`, `modified-final-repeat` and `baseline-final-repeat` labels. Production request distribution, long-body corpus tails, backend repair-path frequency and production cache hit rate remain distinct measurements.

## Regression and browser verification

- `npm run check`: Svelte 0 errors/0 warnings; TypeScript and native TypeScript checks, strict test/helper checking and vendor/license suites pass.
- `npm run test:unit`: 56 passed, including unchanged KST output and immutable page-view mapping.
- Consumer fixture suite: 86 passed across desktop/mobile, including no ancillary SSR fetch, initial loading, reuse after reopening, history failure isolation/retry, cancellation after navigation, fragment links, HTTP status/cache semantics and compressed proxy responses.
- Revision suites: 55 passed, including 125-record pagination, cross-page comparisons, historical navigation, cancellation, dark/mobile/reduced-motion and responsive comparison behavior.
- Separate output directories avoid Playwright trace-file collisions. Earlier trace ENOENT failures were resolved by rerunning suites sequentially with isolated output; no assertions or test discovery were removed.
- History-failure HTTP expectations were moved to the new successful-document invariant. Primary detail/home failures still assert their original non-200/no-store behavior; the data-protocol error check now uses an actual primary-detail 429 instead of the removed SSR history dependency.
- Chrome Computer Use observed the actual frozen 2219321 text; the closed history label changed to 15 records on first open, recent comparison showed the #14 → #15 change, and archive details retained the stored hash, verification state and HTTP metadata. The fixture intentionally does not implement discussion endpoints; its discussion 404 is not production coverage.
- Full changed Svelte sources were reviewed. Existing component-local CSS custom properties are declared locally and unchanged; manual/runtime evidence remains attached to their existing review allowances. Added the missing record-metadata summary test ID.
- Refreshed only the generated design snapshot in the existing 0.1.7 vendored MCP package using its official snapshot generator, and refreshed the two affected source-specific review entries after runtime review. No checker/policy implementation or rule was weakened. npm 11.13.0 synchronized the tarball integrity in the lockfile; repeating install leaves the lockfile unchanged. `npm run check:design` passes with zero unused allowances.
- ESLint, changed-file Prettier check and root agent-guideline checker pass. The full release/commit Playwright matrix was not substituted by these selected suites; no commit or deployment was made.

## Rollback and artifacts

`MODIFIED_FILE.tar` preserves the fourteen changed/new frontend files. `DIFF_FILE.patch` contains the binary-capable patch, including vendored snapshot/lock metadata. `original-manifest.json` preserves the SHA256 values of eleven original files and records three originally absent files.

Executable `ROLLBACK.sh FRONTEND_REPOSITORY` first checks reverse applicability, reverses the exact patch and verifies all original hashes/new-file absence. It was tested on a separate copy: eleven hashes restored and three new files removed. A separately built restored source tree served all three primary texts as HTTP200 and again issued three initial history reads. The working frontend remains modified and matches `modified-manifest.json`.

Exact commands, input fixtures, literal outputs, exit statuses and artifact paths are in `VERIFICATION.txt`. Related analysis: [SSR/SEO boundaries](detail-ssr-seo-analysis-20261201.md) and [history CSR trade-offs](../63-progressive-revision-history/csr-tradeoffs-20261201.md).
