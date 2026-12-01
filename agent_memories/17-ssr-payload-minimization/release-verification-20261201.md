# Detail SSR release and production verification

## Released state

The final-review/deploy request shipped frontend **3.3.9** through [PR 230](https://github.com/vientofactory/LawCast-Frontend/pull/230), squash `76bcc16a8e7692b77fc95d64f5f27e2fad3b66ef`, and matching GitHub Release. [Pages main-push run 46635014051](https://github.com/vientofactory/LawCast-Frontend/actions/runs/46635014051) succeeded; production deployment `460fc021-b01d-4c66-a383-8f2192a6939c` records that exact SHA.

Frontend MCP **0.1.8** shipped through [PR 7](https://github.com/vientofactory/lawcast-frontend-mcp/pull/7), squash `8dfe570e0a9391a40e0fc35a8d8def788a226b55`, and matching release. Node 22/24 PR and actual main checks succeeded.

[Root PR 89](https://github.com/vientofactory/LawCast/pull/89) records only those two gitlinks at `e305bf75a525af25d27a685d3189a9320a7764ad`. The distinct [main-push run 46648402493](https://github.com/vientofactory/LawCast/actions/runs/46648402493) succeeded, including actual backend and semantic-search deploy jobs. Their service source pointers are unchanged. Preexisting root notes remain intact and unstaged. Frontend persistent `dev` was fast-forwarded to the release; actual npm 11.13.0 installation leaves it clean. MCP uses `codex/release-sync-20261201`.

## Final review corrections and proof

The implementation follows [the original optimization](detail-ssr-optimization-20261201.md), [SSR/SEO boundaries](detail-ssr-seo-analysis-20261201.md) and [loading/MCP work](../91-frontend-design-mcp/csr-loading-ux.md).

- An existing comparison test inspected controls before initial CSR completion and dynamically skipped. It now waits for real records and asserts the controls; comparisons remain required.
- Real health integration assumed only the production redacted shape. The actual backend also supports development diagnostic Redis/Ollama objects. Both supported contracts now validate dependency states; the CI fixture mirrors production fields.
- The full native-workerd gate exposed delayed deep-link scrolling overwriting a reader's focused record position. The loader now yields scroll ownership when a history control has focus. Holding `document.fonts.ready` reproduces the original failure deterministically; five fixed native-workerd repetitions pass without relaxing the original three-pixel scroll/focus assertions.
- Remote CI exposed existing pre-hydration theme/history interactions. A shared helper confirms an actual handler and restores the original theme before these flows. Original keyboard, back-navigation and state assertions remain. Focused repeated suites pass 51 cases.
- Runtime audit exposed a cross-spawn advisory. Compatible resolutions update cross-spawn to 7.1.2 and frontend glob; frontend and MCP audits report zero vulnerabilities. No audit threshold or required check changed.

After the last source edit, the exact staged frontend tree passed **24 suites / 1,436 cases**, zero skipped, failed, flaky or retried cases. This includes **eight real local Nest integration cases**; mocked CI contract cases are distinct. The final frontend PR run `46632850672` succeeded. MCP has 55 passing tests plus type/format checks. Unchanged backend passes 115 suites/1,488 tests. Semantic checks pass ruff and 421 tests; capability integrity matches 126,809 chunk rows and fingerprint `1603208777ac`. Root guidelines report zero violations. All source commits explicitly use maintainer GPG signing.

## Production measurements

Nine uncached real HTTP requests per variant cover three notices. All return HTTP200/MISS.

| Notice | Before bytes | After bytes | Reduction |
| --- | ---: | ---: | ---: |
| 2219321 | 75,789 | 60,853 | 19.707% |
| 2200016 | 65,811 | 61,946 | 5.873% |
| 2218362 | 66,956 | 61,785 | 7.723% |

Aggregate HTML bytes fall **11.494%**. Complete primary text, title and canonical match; initial serialized history is absent. Chrome Computer Use observes the actual 3.3.9 footer and closed/loading/15-record transitions.

**Production-wide CPU or latency improvement is not established.** Observed mean TTFB increases from 0.547207 to 0.762520 seconds. The earlier paired 6,000-request local workerd experiment shows mean process CPU 5.237 to 4.657ms, 11.1% lower; it is not billed production CPU.

Matched script-wide Cloudflare windows, quantiles converted from microseconds:

| Window | Requests before/after | CPU p50 ms | CPU p95 ms | CPU p99 ms | Errors |
| --- | --- | --- | --- | --- | --- |
| 15 minutes | 25 / 23 | 9.729 / 7.696 | 56.569 / 68.046 | 63.158 / 103.565 | 0 / 0 |
| 1 hour | 150 / 105 | 5.728 / 8.108 | 56.569 / 69.588 | 74.290 / 368.159 | 0 / 0 |

The one-hour distribution worsens; the short-window median alone must not be used to claim improvement. The dataset has no route/deployment dimension, workload mix differs and sample counts are modest. These observations establish neither causal savings nor causal regression. Free CPU headroom remains unproven. The internal Pages analytics script name is not an accepted Workers profiling target (404/code10007); no paid feature or security configuration was changed.

## Cache and sitemap

A final control-plane reread confirms unchanged ruleset **47**, all nine encrypted binding names/types, `nodejs_compat`, disconnected native Git source and the correct successful production SHA. No new cache-rule mutation was necessary.

- Public HTML edge TTL remains 300 seconds with browser bypass. Actual repeated URL transitions MISS to HIT, Age0.
- XML follows residual origin TTL up to one hour; differing XML query strings share the cached response.
- Actual API/data, Authorization, unknown-cookie and HTTP404 probes remain uncached.
- All 48 sitemap children return HTTP200. They contain 23,085 unique URLs, including 23,077 notices, with no duplicate URLs.
- The operational probe follows actual index loc values, including `main.xml`, rather than guessing chunk paths.

## Google Search Console

Authenticated **ChatGPT Computer Use** runs genuine Google smartphone live tests after deployment:

- `2219321`, 2026-12-01 **21:39:24 JST**: fetch success, crawl/indexing allowed, self canonical and one valid breadcrumb. Google's tested HTML visibly contains v3.3.9 and the primary body.
- `2200016`, **21:42:19 JST**: fetch success, crawl/indexing allowed, self canonical and one valid breadcrumb.

These are current fetch/indexability results, not completed indexing. Stored inspection still shows the first URL's November17 403 and the second URL's discovered/not-indexed state. The sitemap report remains success/22,959 discovered/November24 last read. The previously captured indexed count is 37 as of November27. Google's future selected canonical and indexing count await its processing. No bulk indexing request was submitted.

## Evidence and rollback

Evidence lives in `_workspace/ssr-release-20261201/`: `MODIFIED_FILE.tar`, `DIFF_FILE.patch`, `VERIFICATION.txt`, executable `ROLLBACK.sh`, original/modified manifests, actual logs, response bodies/headers, Cloudflare snapshots and GSC observations.

An isolated-copy rollback restores all **28 original SHA256 values/modes**, removes **six new files**, and restores the original server history-fetch branch. Production and live worktrees retain the optimized release. The original runtime evidence is preserved separately; source rollback is not described as a newly deployed rollback runtime. The old Pages deployment `4059629a-235f-4619-8c94-e98095b6558a` / SHA `0400831` remains the recovery reference.

`VERIFICATION.txt` records exact commands, inputs, literal results and exit statuses. The reusable `verify-release.py baseline|modified|rollback` validates saved actual evidence and current bytes; it does not pretend to rerun the full browser matrix or Google live tests.
