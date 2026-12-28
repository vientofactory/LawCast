# Chromeless WebMCP server measurements

## Scope

The user requested only tests executable without Chrome after browser-tool approval reviews repeatedly timed out. This run uses the **actual compiled SvelteKit `create_server().respond()` implementation**, native Request/Response objects and the existing mock-data fixtures. It uses no browser, DOM simulator, TCP listener or live backend. It does not exercise hydration or native WebMCP discovery/invocation.

Frontend branch: `codex/webmcp-client`. No commit/deployment or application/backend code change was made in this follow-up.

## Reproducible runner

```bash
cd frontend
npm run test:webmcp:server
```

- `frontend/scripts/integration/webmcp-ssr.spec.ts` uses the existing native `node:test` runner and `isolatePlaywright()` workspace helper; TypeScript 6/7 check it through the existing `scripts/**/*.ts` include. It is deliberately outside the pure `scripts/*.test.ts` glob because it builds real server artifacts.
- The same isolated checkout is built twice, sequentially. Baseline restores only the two notice page components from HEAD `e16db82ca3a9dab71196c10fb601f09df5274233`; modified restores those files from the working tree. Other source and dependencies are identical. Neither build touches the live checkout's generated output or developer environment files.
- Both configurations use the same mock flag, semantic feature flag, fixture version and empty backend credentials. Node's Date-only mock controls fixture dates without replacing timers or cryptographic randomness; the example-query draw is deterministic. Unexpected external fetches fail rather than silently reaching a real service.
- Each URL has one cold paired sample and six warm paired samples per variant. Cold samples are excluded from timing summaries. Warm order alternates to reduce first-run bias. Timings include full response-body consumption but no network, compression, browser parsing or rendering. Six samples are not evidence of a production speed improvement or Lighthouse score.
- The runner is wired into `frontend/package.json`'s full gate and `frontend/.github/workflows/web-vitals.yml`; `frontend/scripts/playwright-gate.test.ts` now enforces both links without removing any previous gate. CI workflow execution itself was not performed here.

## Observed results

- Pure regression suite: **202/202 passed**, zero failures/skips, exit 0. This includes the 26 existing WebMCP contract/lifecycle cases; those remain simulated API tests, not native proof.
- New compiled-server suite: **12/12 passed**, zero failures/skips, exit 0.
- **132 actual in-process Request/Response calls:** 126 paired document responses across nine URLs plus six explicit API responses. All document responses were HTTP 200. The final four invalid cursor cases returned HTTP 400.
- All nine URL cases preserved exact primary SSR HTML, document title, raw UTF-8 response-byte count and cache headers. Every recorded byte delta was **0**. Both variants built successfully.
- The two explicit history API calls returned 20 records each, merged into 40 unique records. The first page ran from revision 125 through 106; the exclusive next cursor advanced to 86 after the second page. The older-page fixture intentionally waits 650ms; that is not a product performance regression.
- Large-history detail SSR contained no preloaded revision rows or mock event-hash payload. Controlled mock renders made zero external backend fetches; this does not establish request counts against a live backend.
- `npm run check` and the final `npm run check:tests` passed; no Svelte errors/warnings, both TypeScript compilers and existing vendor/license checks passed. Agent-guideline checker reported zero violations.

| URL | Modified raw bytes | Delta bytes | Baseline warm median ms | Modified warm median ms |
| --- | ---: | ---: | ---: | ---: |
| `/notices?limit=10` | 133,243 | 0 | 3.286 | 3.261 |
| `/notices?page=2&limit=10` | 71,253 | 0 | 1.523 | 1.547 |
| `/notices?search=보호&searchMode=keyword` | 92,402 | 0 | 1.626 | 1.698 |
| `/notices?search=약한 결과 조회&searchMode=auto` | 57,226 | 0 | 0.985 | 1.053 |
| `/notices?search=키워드 폴백&searchMode=auto` | 56,613 | 0 | 1.035 | 1.059 |
| `/notices/2210001` | 68,362 | 0 | 1.141 | 1.093 |
| `/notices/2210010` | 65,243 | 0 | 1.132 | 1.056 |
| `/notices/2210001?rev=1` | 68,717 | 0 | 1.183 | 1.088 |
| `/notices/2210001?cmpFrom=1&cmpTo=2` | 68,362 | 0 | 0.944 | 0.954 |

Board cache headers remained `private, no-cache`; detail headers remained `private, no-store`. Full primary-region SHA256s and warm p95 values are in the JSON evidence.

## Measurement-control issue fixed without weakening assertions

An intermediate paired run failed the raw-byte assertion by two bytes (`68359` versus `68357`) while the primary HTML and cache headers matched. SvelteKit defaults `version.name` to a build timestamp (`node_modules/@sveltejs/kit/src/core/config/options.js:279`) and hashes it into the `__sveltekit_*` bootstrap identifier (`src/core/utils.js:25`); identifier length can vary between otherwise identical builds.

The runner now pins `version.name` **only in its temporary config copy** and asserts that paired bootstrap identifiers match. It retains exact raw-byte and primary-HTML assertions; no tolerance, response normalization, skip or retry was added. The actual `frontend/vite.config.ts` is unchanged. The final controlled run passed all 12 cases.

A future committed CI run may compare identical page files when HEAD already includes the feature; the baseline SHA and definition are always emitted. The local pre-feature comparison recorded here uses the explicit SHA above. Functional status, payload/leak and API-cursor assertions remain independently enforced.

## Evidence and remaining limits

- Working results: `frontend/test-results/webmcp-server/measurements.json` and sibling baseline/modified build logs.
- Preserved copy and exact commands/results: `/private/tmp/lawcast-webmcp-server-tests/measurements.json` and `VERIFICATION.txt`.
- Source transaction artifacts: sibling `MODIFIED_FILE.tar.gz`, `DIFF_FILE.patch`, executable `ROLLBACK.sh`, manifest and original source backups. Copy-only rollback restores the previous package/CI gate and removes only the added integration suite; existing WebMCP work is retained.

Native WebMCP registration, tool invocation, cancellation, page navigation, focus and rendered interaction remain unverified, as do TCP/live-backend integration and the full browser/design publication gate. These server measurements do not replace them. See [the Chrome adapter work](chrome-tool-dictionary.md).
