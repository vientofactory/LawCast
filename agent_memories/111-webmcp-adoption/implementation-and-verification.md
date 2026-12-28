# Client-only WebMCP implementation and verification

## Status and boundaries

The user explicitly requested implementation and offline regression work before native browser feasibility is resolved. This defers the original plan's native-first gate; it does not certify a browser binding or authorize deployment.

Frontend branch: `codex/webmcp-client`. Root branch and pre-existing CLS work are preserved. No commits or deployments were made.

- `frontend/src/lib/webmcp/contracts.ts` defines the nine planned public tool contracts, reuses the existing search-mode/consultation constants, validates inputs, chunks Unicode text and tracks view identity.
- `frontend/src/lib/webmcp/runtime.client.ts` isolates the pinned draft's `window.toolManager.registerTool()` boundary. It supplies registration cleanup, a page-scoped mutation lock, independent invocation signals, error redaction and a 32 KiB response ceiling. Unsupported/rejected registration leaves ordinary UI behavior available. There is no production polyfill or older-API fallback.
- Both notice pages register only their own tools in `onMount`. The board exposes five tools; detail exposes six, with common context/open names.
- The board shares `submitFilters()` and `navigateResultsPage()` with its UI. Search preserves existing digest/notice-number scope and applied filters, resets page one and rejects dirty drafts, open dialogs and disabled semantic modes. Readers exclude hidden weak results and report fallback separately from applied keyword mode.
- Detail readers project public facts, original text or stored summaries without HTTP reads or summary generation. History tools reuse `loadInitialHistory()` and `loadOlderHistory()`; one explicit older-page call loads at most the existing 20 records. Comparison selects only already-loaded revisions through `updateCompareQuery()` and returns bounded changed-field metadata, not raw snapshot/hash/HTML dumps.
- `expectedViewId` guards stale views, including reused detail components and same-URL payload replacement. Registration cleanup does not cancel invocation signals or shared history requests.

No backend files, server loaders, hooks, proxies, SSR mappers, cache policy, serialized payload shapes or dependencies were changed. All 21 previously captured server/API/SSR/lockfile hashes matched. The existing `frontend/e2e/web-vitals.spec.ts` SHA256 remains `1e085c087e37a7a5dd34703c648df28c3b65b7313983b64e359c4851f3c1d323`.

## Regression coverage

- `frontend/scripts/webmcp.test.ts`: 19 Node tests cover all nine schemas, unsafe integers, bounds/dates/enums, Unicode continuation, view rotation, SSR/unsupported registration, owned cleanup, registration rejection, mutation concurrency, cancellation ownership, output limits and server separation. An initial native-Node strip-only failure from a parameter property was fixed by using an ordinary declared field; no loader or runner workaround was added.
- `frontend/e2e/webmcp.spec.ts`: 10 cases per feature-flag profile cover page lifecycle, zero extra reader requests, search/digest/stale state, pagination, draft/modal protection, deferred/paged history, comparison UI, component reuse, unsupported/rejected API and semantic visibility/fallback or disabled-mode rejection.
- The Playwright boundary is an explicitly named **contract double**, installed only by `frontend/e2e/helpers/webmcp-contract.ts`. It is not native WebMCP evidence.
- `frontend/playwright-configs/playwright.webmcp.config.ts` owns isolated local fixtures, output directories and zero retries. Keyword and semantic profiles are wired into `frontend/scripts/playwright-matrix.ts` and the existing CI-matrix generator. The default suite excludes this dedicated spec. New sources are included in strict test checking.

Commands from `frontend/`:

```bash
npm run check
npm run test:unit
npm run build:node
npm run test:e2e:webmcp
```

## Observed results and remaining gates

| Check | Result |
| --- | --- |
| Baseline `npm run test:unit` | 176 passed, zero failures/skips, exit 0 |
| Modified `npm run test:unit` | 195 passed, zero failures/skips, exit 0 |
| `npm run check` | Svelte zero errors/warnings, both TypeScript compilers and test-source checks passed, vendor 3/3 and license 4/4 passed, exit 0 |
| `npm run build:node` | Node production build completed, exit 0 |
| Root agent-guideline checker | Zero violations, exit 0 |
| Playwright discovery | 10 cases in each profile; no native-certification claim |
| `npm run test:e2e:webmcp` | Exit 1 before test bodies: fixture could not bind `127.0.0.1:4327` (`listen EPERM`) |
| Escalated Playwright attempts | Automatic permission review timed out; commands did not execute |
| `npm run check:design` | Exit 1: mechanical rules passed, independent review incomplete (four pending subjects). No snapshot/allowance refresh or bypass |
| Full changed-Svelte MCP reviews | Submitted complete sources; zero static errors; existing dynamic/style findings remain review-only, not rendered approval |
| Copy-only rollback and unit run | Original files restored, WebMCP additions removed, 176 passed, zero failures/skips, exit 0 |

The full frontend commit matrix, native tool discovery/invocation, live-backend parity and real local WebMCP workflows remain unverified. The existing Chrome 159 capability page earlier showed a secure localhost context but no `window.toolManager`, `navigator.modelContext` or `document.modelContext`. User Chrome settings were not changed. Do not treat the passing pure/type/build checks as a passing browser or publication gate.

## Artifacts and rollback

Artifacts live at `/private/tmp/lawcast-webmcp-implementation/`:

- `MODIFIED_FILE.tar.gz`: the 12 changed/new frontend files, reopened and SHA256-verified against `manifest.json`.
- `DIFF_FILE.patch`: tracked and added-file changes, excluding pre-existing CLS work.
- `VERIFICATION.txt`: commands, literal result excerpts, exit statuses and evidence limitations.
- Executable `ROLLBACK.sh`: preflights all current and original hashes before restoring files; rejects newer edits and preserves unrelated work. Requires the sibling `manifest.json` and `original/` backups.

Rollback was exercised only on `rollback-copy/frontend`, never the actual workspace. The actual workspace retains the modified source. To roll back a matching copy:

```bash
/private/tmp/lawcast-webmcp-implementation/ROLLBACK.sh /absolute/path/to/frontend
```

See [the adoption plan](plan.md). Finish browser/independent-review gates and actual native workflows before publication.

## Chrome entry-point follow-up

The enabled Chrome exposes registration on `document.modelContext`, not `window.toolManager`. See [the observed-owner repair](chrome-registration-compatibility.md) for the minimal compatibility fix, three added regression cases, visible rejection diagnostics and remaining native schema/invocation gate. The results above describe the initial implementation, not a claim that its original binding worked in this browser.
