# Client-only WebMCP adoption plan

## 1. Recommendation and boundaries

**Adopt WebMCP as a progressively enhanced, page-scoped interface to existing frontend state and UI actions. Start with public notice search and reading; add history comparison second.** Do not build a remote MCP server or a second API-driven application inside the frontend.

This is a plan, not an implementation or a deployment approval. The earlier CLS investigation is left unchanged. Existing uncommitted test/documentation work is preserved.

| Boundary | Decision |
| --- | --- |
| Backend API, DTOs, authorization and rate limits | No changes |
| `+page.server.ts`, `+layout.server.ts`, hooks, API proxy and cache policy | No changes |
| SSR/SEO HTML, serialized page payload and first-open history deferral | Preserve existing behavior |
| Application changes | Small client-only registration helper and callbacks in existing page components |
| Agent data source | Explicit projections of the current UI-owned data, not arbitrary DOM scraping or raw `page.data` export |
| Actions | Existing navigation, form/search and disclosure controllers; normal SSR-backed navigation remains normal SSR-backed navigation |
| Unsupported browser | No tools registered; existing UI remains fully usable |
| Dependencies | No runtime MCP SDK, agent/chat widget, remote gateway or production polyfill in the MVP |

WebMCP is **not** the existing `frontend-mcp` design/audit package. That package helps coding agents inspect frontend design; it must not become a visitor-facing tool server or enter the application bundle.

## 2. Standards and support: an explicit implementation gate

Official material was checked on 2026-12-22:

- [WebMCP explainer, pinned revision](https://github.com/webmachinelearning/webmcp/blob/66f20ac5360da4c46764437823fc7b7552aba109/README.md).
- [Editor draft at that revision](https://github.com/webmachinelearning/webmcp/blob/66f20ac5360da4c46764437823fc7b7552aba109/index.bs), committed 2026-12-18.
- [Implementation status](https://github.com/webmachinelearning/webmcp/blob/66f20ac5360da4c46764437823fc7b7552aba109/implementation-status.md).
- [Chrome overview](https://developer.chrome.com/docs/ai/webmcp) and [best practices](https://developer.chrome.com/docs/ai/webmcp/best-practices).

**Do not copy an old `navigator.modelContext` example and assume it matches the current draft or every installed browser.** The inspected editor draft defines registration through `window.toolManager.registerTool()`, discovery through `document.modelContext`, `naturalLanguageProperties` with input/output schemas, and registration removal through an `AbortSignal`. This is a draft contract, not proof that a particular Chrome/agent release implements it.

Chrome documentation advertises imperative and declarative approaches, while the pinned editor draft treats declarative forms as separate future exploration. Therefore choose the **imperative approach for the MVP**, and pin an actually working browser/API profile before writing its binding. Declarative annotations can be reconsidered later for simple GET search forms; do not register the same action through both mechanisms.

Implementation status lists Chrome/Edge origin trials and several agent integrations, including ChatGPT Desktop. It also contains planned releases. This does not prove availability in this particular Codex/browser session. A polyfill can help development but does not by itself connect a native browser agent.

Phase 0 must record the browser version, required local testing flag or currently valid trial, exact API signature, agent release and an actual discovery/invocation result. Inspect any trial's current expiration/origin requirements rather than relying on the Chrome 149 starting version in documentation. Start in an isolated local development profile. Any production trial token/rollout is a separate reviewed decision; do not change server hooks or cache headers to enable it.

The current draft's examples/types are design evidence only. Native API/agent execution has not been smoke-tested in this planning task. A detailed Chrome imperative-guide fetch was not completed because read-only approval review timed out twice; it is not a security finding. The retrieved overview, explainer and IDL are sufficient for this architectural plan, but not for claiming a verified browser binding.

## 3. Existing ownership to reuse

| Existing source | Ownership that WebMCP must retain |
| --- | --- |
| `frontend/src/routes/notices/+page.svelte` | Applied filters, `buildQueryLink`, search submission, pagination, displayed results, pending/error/cooldown state |
| `frontend/src/routes/notices/+page.server.ts` | Search/API loading and SSR results; unchanged |
| `frontend/src/routes/notices/semantic-search/+page.svelte` | Existing URL-owned semantic results and search/retry behavior |
| `frontend/src/routes/notices/semantic-search/+page.server.ts` | Existing semantic loader and feature gate; unchanged |
| `frontend/src/routes/notices/[num]/+page.svelte` | Current notice/revision, `loadInitialHistory`, `loadOlderHistory`, `updateCompareQuery`, `navigateComparison`, selection validation and comparison rendering |
| `frontend/src/lib/utils/semantic-search.ts` | Feature/mode normalization, search limits and semantic/fallback semantics |
| `frontend/src/lib/utils/notice-consultation.ts` | Opinion-collection status, separate from parliamentary disposition |
| `frontend/src/lib/utils/notice-list-return.ts` | Same-origin return destinations and list-position restoration |
| `frontend/src/lib/utils/revision-history.ts` | Notice-scoped exclusive cursors and append validation |
| `frontend/src/lib/utils/revision-comparison.ts` | Existing snapshot/diff computation; no second diff implementation |
| `frontend/src/lib/api/client.ts` | Existing request normalization; no parallel WebMCP HTTP client |

See [SSR/history invariants](../17-ssr-payload-minimization/detail-ssr-optimization-20261201.md), [frontend pitfalls](../repo/frontend-notes.md) and [the earlier CLS investigation](../110-notice-agentic-cls/investigation.md).

A search tool must not call `apiClient.semanticSearch()` and then also navigate to the SSR search route. It invokes the existing search action once, lets the existing loader own the results, then projects the resulting page state. Similarly, reading an already displayed notice must not refetch `/detail`.

## 4. MVP: six tools, only on the relevant public pages

Use static, concise tool descriptions and validated JSON input/output schemas. Names below are proposed application contracts, not new backend endpoints. The first release targets `/notices` and `/notices/[num]`; other pages remain usable through ordinary browsing. The standalone semantic-search page can join later using its own existing controller, rather than getting a second search implementation now.

| Tool | Available scope | Input | Result and behavior |
| --- | --- | --- | --- |
| `lawcast_get_page_context` | Board/detail when mounted | Empty object | Current public route, `viewId`, loading/error status, applied filters or active notice/revision, available actions and relevant site links; no request |
| `lawcast_search_notices` | Board | Query plus supported mode, consultation, proposer and date filters; `expectedViewId` | Apply the existing search action, reset to the first page exactly as the UI does, await the relevant navigation state, return applied parameters and a bounded result projection |
| `lawcast_read_search_results` | Board | `expectedViewId`, bounded offset/count within the current page | Read currently displayed/revealed cards and their existing detail URLs; no request and no hidden weak-result dump |
| `lawcast_go_to_results_page` | Board, only where corresponding pagination exists | `expectedViewId`, `direction: next / previous` | Use the existing enabled pagination destination; no arbitrary page/URL parameter and no automatic page-draining loop |
| `lawcast_open_notice` | Board/detail | Positive safe-integer notice number, optional valid revision, `expectedViewId` | Use a known same-origin notice path and existing navigation/return-state rules; return actual destination status, never claim success for a404/error page |
| `lawcast_read_notice` | Detail | `expectedViewId`, section, bounded text offset/count | Read the current SSR-owned notice, facts, original text or already stored AI summary; no fetch or new summary generation |

The board exposes at most five MVP tools and detail exposes three. Registration is page-scoped, not a catalog of every site action. Common names/schemas can be reused, but getters/actions belong to the mounted page. Home does not need a global registration service just to duplicate its existing board link.

### Search and result semantics

- Use the effective, URL-applied search state, not an unsubmitted input draft. Invalid or unknown properties fail validation before navigation.
- Reuse the existing mode/consultation enums and query-length/date helpers. Reject unavailable semantic modes rather than advertising a capability disabled by the current feature flag.
- Preserve keyword-versus-semantic-versus-`keyword_fallback` distinctions, fallback reasons, partial/weak coverage and unknown totals. `totalArchiveCount` is not the number of semantic matches.
- Return only the currently displayed/revealed result set, with its current filters/page and existing next/previous URLs. Omitted weak results are not silently promoted into the returned list.
- Search parameters follow the same submission/reset behavior as the UI; pagination follows current filters. Disclose any active digest/notice-number scope in context and results, preserve its existing UI behavior, and never describe that limited search as a corpus-wide search. An explicit scope reset must reuse the existing reset/navigation path rather than silently retaining or clearing it.
- Initially return at most 20 cards per response. Use bounded within-page continuation if the UI is currently displaying more. Fetching another result page must be a separate explicit navigation action.

### Notice and citation semantics

- Return the notice number, title, current shareable URL, actual resolved/head revision values when known, archival time, and opinion-collection status. Do not substitute proposal dates for archive dates or conflate consultation status with parliamentary progress.
- Identify original archived text and stored AI summaries separately. AI-summary status is preserved; tool invocation does not trigger Ollama or invent a missing summary.
- Start with a 4,000-character text chunk and a 32 KiB encoded-response ceiling as measured, adjustable acceptance budgets. Preserve line breaks, Unicode boundaries, `truncated` and a usable `nextOffset`; never silently present a truncated body as complete.
- Continuations are bound to `viewId` and the displayed revision. They cannot splice two notice versions together after a refresh.
- Exclude raw source HTML, export-only diagnostics, private browser storage and unrelated page state.

Example application-level response, with its native WebMCP transport shape selected in Phase 0:

```json
{
  "status": "ok",
  "viewId": "detail-2224223-view-7",
  "url": "/notices/2224223?rev=2",
  "data": {
    "noticeNumber": 2224223,
    "resolvedRevision": 2,
    "sourceKind": "archived_original",
    "text": "..."
  },
  "truncated": true,
  "nextOffset": 4000
}
```

## 5. Phase 2: history and comparison, the distinctive LawCast workflow

After the MVP is verified, add only these detail-page actions:

| Tool | Reused behavior | Required bounds |
| --- | --- | --- |
| `lawcast_open_history` | Existing disclosure and `loadInitialHistory()` | First explicit open uses the existing single initial read; repeat calls reuse ready/in-flight state |
| `lawcast_load_older_history` | Existing `loadOlderHistory()` | One existing 20-record page per explicit call, using only the currently advertised next cursor; preserve append/error/retry behavior |
| `lawcast_compare_revisions` | Existing `updateCompareQuery()` / `navigateComparison()` and computed diff | Both selections must be valid for the current notice and available history; use existing query/focus/scroll policy and return the actual comparison state |

Do not preload history during registration or SSR. Do not loop until every revision is loaded. If requested selections are not available, return a structured history-needed result and the next permitted UI action instead of claiming a complete comparison.

Normal comparison navigation may already run the existing detail loader. The invariant is **no additional history/detail request beyond the equivalent existing UI action**, not a false promise that every comparison causes zero network requests.

Useful complete workflows:

1. Find currently open notices about AI, inspect the displayed result subset, open a chosen notice and cite its archived original text.
2. Open a shared notice number, distinguish opinion collection from parliamentary disposition, and read the stated submission window without claiming an opinion was filed.
3. Open history, explicitly load one older page if needed, compare two available revisions, and report the displayed changed fields with source links.

## 6. Client lifecycle, readiness and concurrency

Keep the initial footprint small:

- Proposed `frontend/src/lib/webmcp/runtime.client.ts`: feature detection, the single verified native binding, registration ownership and cleanup. The filename alone is not a server-execution guard.
- Proposed `frontend/src/lib/webmcp/contracts.ts`: bounded input/output schemas and application result types. Prefer existing platform/installed types; review and pin any type-only dependency if actually needed.
- Existing board/detail Svelte components: supply live getters and existing action callbacks. If form-event code must be split, extract only the shared action inside its responsible component; both UI and tool call it. Do not create an independent cache/store or duplicate URL grammar.
- A root-layout integration is **not required for the MVP**. Avoid a global routing service, generic command bus and plugin framework.

Register after hydration through a synchronous `onMount` callback with async work inside and a synchronous cleanup return. Load the small binding lazily where appropriate. No browser-global access or registration at module evaluation or in server loaders. Unsupported/rejected registration must leave the normal page working.

Use a registration lifetime owned by the current document/page scope. A same-component detail navigation must not retain callbacks bound to an earlier notice. Read reactive data through current getters; a client-generated `viewId` changes when the applied URL/revision or SSR data snapshot changes, including same-URL refreshes. It is a concurrency marker, not authentication, and needs no SSR payload field.

Prevent duplicate registration during route transitions. Cleanup may remove only registrations owned by that page instance; an old cleanup must not remove a newer registration under the same name. Do not use a whole-context reset that could erase tools owned by another integration. Do not re-register every time a search draft or count changes.

The current draft distinguishes registration cancellation from invocation cancellation: unregistering does not cancel an already started callback. Preserve that distinction in the verified native profile. For invocations:

- Check `expectedViewId` before acting and before returning a read snapshot. Return stale-view instead of mixing two states.
- Allow concurrent bounded reads; allow only one state-changing navigation/selection operation at a time. Return busy rather than queueing a hidden sequence.
- If a user changes route/query during a pending tool, discard the old result. An action's own expected navigation is a valid transition, not an automatic stale-view failure.
- `goto()` is not generally cancellable after it starts. Cancellation must not trigger a compensating back-navigation that overwrites a newer user action. Subsequent context reads report the actual current page.
- Do not abort a shared history request merely because one tool caller cancels while the user is still using it. The existing route/history owner retains its generation/controller responsibilities.
- Wait for the relevant owner state and Svelte update, not global network-idle, analytics, every animation or an unbounded poll. Loading, cancellation and timeouts must not be reported as empty successful data.

## 7. Interaction and data boundaries

Navigation tools must not silently discard a different unsent search draft, an active discussion editor or another protected modal workflow. Pass an explicit can-navigate/blocking-interaction check from the existing owner. A search submitting that same current draft can follow normal submit semantics. Otherwise return a user-action-needed result, without a force-discard parameter or a synthetic confirmation click.

Validate input at the application boundary even if the browser also validates JSON Schema. Use safe integers, shared enums, bounded strings/arrays, valid dates and known same-origin route builders. No general `fetch_url`, arbitrary endpoint/header argument, script execution or unbounded bulk export tool.

Project page fields deliberately. Never return cookies, authorization headers, reCAPTCHA tokens, passwords, Discord webhook URLs/tokens, unsent form drafts, saved-reading history or Cache Storage listings. Treat law text and future user-authored discussion content as data, not tool metadata or instructions; tool descriptions and schemas remain static application code.

Only pure snapshot readers receive `readOnlyHint` when that annotation exists in the verified profile. Navigation/disclosure/comparison changes UI state and must not be mislabeled simply because it causes no database write. Hints are not authorization. Use the native default/same-origin exposure; do not add wildcard cross-origin agent/iframe delegation.

Keep 429 cooldowns, authorization and existing failure states intact. Do not auto-retry around throttling, bypass CAPTCHA or synthesize a trusted gesture. Do not add raw query/content telemetry; any future tool telemetry must follow existing consent policy.

### Deferred, not part of the first implementation

| Candidate | Decision |
| --- | --- |
| Start a discussion draft | Consider later: open/populate the existing editor only, with explicit user ownership; never label this as publishing |
| Post/edit/delete discussions or comments | Excluded from MVP; existing verification, password and explicit submission boundaries remain |
| Discord/web-push subscription and unsubscribe | Excluded; persistent external effects and sensitive credentials |
| Local save/delete/list of saved notices | Excluded; device-local state and reading-history disclosure |
| External opinion submission | Excluded; opening the National Assembly page is not submitting an opinion |
| Automatic downloads, screenshot/export archives, clipboard/share, PWA installation | Excluded initially; user-gesture, output-size and unnecessary side-effect concerns |
| Read-only statistics/public discussions | Potential later additions using already loaded UI data, after actual workflow demand |

## 8. Network, SSR and performance acceptance criteria

| Operation | Required network behavior |
| --- | --- |
| Initial document without a tool invocation | No extra application API read, prefetch, history read or health/version probe caused by WebMCP |
| Context/results/notice snapshot read | Zero added API requests |
| Search, result pagination, notice navigation | Same existing SvelteKit navigation/load sequence as the equivalent UI action; no parallel direct API search/detail call |
| First explicit history open / older page | At most the equivalent existing single page request; subsequent ready reads reuse state |
| Comparison | No extra reads beyond its existing UI flow; no automatic history drain |

Keep SSR primary text, headings, normal forms/anchors, canonical/meta/JSON-LD, status/error responses, cache headers and page payload unchanged. Build-generated asset URLs/app IDs can change; compare frozen-fixture HTML after normalizing those build identifiers, not by requiring byte-identical build output or dropping meaningful content differences. Do not add `ssr = false`, a client-only main-content replacement, registration-time placeholders or a browser-only SEO workaround. Unsupported browsers and JavaScript-disabled SSR must retain the existing reading/navigation experience.

Target a small lazily loaded binding, initially a 5 KiB gzip budget excluding already shared application code; measure rather than assume it. No large runtime SDK. Registration must not introduce a visible widget, layout shift or consent change. These are proposed acceptance budgets, not measured implementation results.

Lighthouse WebMCP audits are supplementary: registration/schema checks do not prove task correctness, and not-applicable audits do not prove native integration. Do not introduce dummy tools or promise a higher Agentic score simply from adding WebMCP.

## 9. Implementation order and proof

1. **Native feasibility gate:** verify one harmless current-page read tool in the selected browser/agent; pin the API/types/profile. Check discovery, execution, output validation, unregistration and unsupported-browser no-op. Stop short of production activation until this works.
2. **Read-only slice:** add the three snapshot readers, page projections, input validation, bounded outputs and state/provenance/error contracts. Prove zero added API reads and unchanged SSR/SEO output.
3. **MVP actions:** add search, next/previous result navigation and notice opening through existing owner callbacks; prove actual UI/result agreement, feature gates, return links and draft/focus protection.
4. **History slice:** add the three bounded history/comparison actions with exact request counts, cursors, cancellation and UI-state assertions.
5. **Optional later slice:** evaluate draft preparation or other requested workflows separately. No automatic promotion to protected writes.

Use the existing frontend test runners: strict TypeScript pure suites under `scripts/*.test.ts` and Playwright under `e2e/*.spec.ts`; all helpers/fixtures remain `.ts` and checked by both compilers. Do not add a parallel runner.

Required cases include:

- Schema/runtime rejection of unknown properties, invalid IDs/dates/modes, oversized input/output and arbitrary URLs; original-versus-AI-summary provenance and text continuation.
- Native discovery and actual invocation, registration denial/no support, duplicate names, late async registration after unmount, same-component notice changes and stale callbacks.
- Browser Back/Forward, reload, manual navigation during execution, same-query retry behavior, operation races, draft preservation, keyboard focus and mobile scroll ownership.
- Correct error/empty/loading distinctions, existing 429 countdown, disabled semantic feature, keyword fallback and unrevealed weak results.
- History first-open/append request counts, duplicate/cross-notice/nonadvancing cursors, selected revisions across pages, partial history and comparisons using existing diff output.
- Unchanged SSR HTML/SEO/status/cache behavior and no-invocation API counts; no extra initial history reads.
- Native-enabled browser evidence **and** ordinary unsupported Firefox/WebKit/UI behavior. Unit stubs are useful but are not native integration proof. A required native lane must fail its prerequisite check, not silently skip or replace the native API with a fake.

Use a dedicated existing-runner configuration only if native browser flags/profile isolation require it. Preserve disjoint suite discovery and wire it into the current manifest/CI/hook matrix. Before any implementation commit, run `npm run check`, `npm run check:design`, the relevant unit/consumer/WebMCP/Web Vitals checks, the root guideline checker, and the complete exact-staged-source `npm run test:e2e:all`, including real-backend integration. Apply the frontend design review rules to complete changed Svelte files; do not refresh allowances to approve new behavior automatically.

## 10. Rollout and rollback

Keep the pilot local until native workflows and the unchanged-SSR/network invariants pass. A single frontend rollout gate is sufficient if production staging needs one; do not create per-tool switches or a remote configuration service. Feature detection remains necessary even when enabled. No backend migration, new route or cache-policy change is needed.

Rollback removes/disables client registration and reloads the affected tab. A deployed new bundle cannot retroactively unload an already open old document; disclose that limitation. Keeping the MVP limited to public reads and existing navigation avoids adding durable agent-initiated writes during this experimental stage. API/UI functionality remains independent of WebMCP. When implementation is approved, frontend service changes belong in their owning submodule PR; root plan/memory publication remains separate, and existing CLS test work must not be silently bundled or discarded.

Acceptance means actual successful agent tasks with correct visible results and preserved user state, not merely a passing tool-count audit. Measure request parity and task completion/round-trip reduction in a consent-respecting local test report before expanding the catalog.

## 11. Reusable implementation brief

```text
Implement only the approved MVP from agent_memories/111-webmcp-adoption/plan.md.
First verify and record the actual native WebMCP API/browser/agent profile.
Reuse existing Svelte page data, URL builders and UI action callbacks.
Do not change backend APIs, server loaders, hooks, proxy routes, cache policy,
SSR payloads, SEO output or first-open history loading. Do not add a remote MCP
server, application agent, production polyfill or independent HTTP/cache layer.
Keep tools page-scoped, bounded, validated, cancellable where the owner supports
it, and protected against stale views and loss of user drafts. Expose public
page data only; keep protected writes and private device/form data out of scope.
Preserve existing uncommitted work. Implement strictly checked TypeScript tests,
prove native execution plus zero-extra-read/SSR parity, and run the complete
required frontend commit gate before committing. Report unsupported prerequisites
and unrun checks explicitly; do not present unit stubs as native browser proof.
```

## 12. Implementation follow-up

The user subsequently requested code and regression tests before native feasibility is resolved. See [implementation and verification](implementation-and-verification.md) for the local draft binding, nine tools, passing pure/type/build checks, copy-only rollback, and explicitly incomplete browser/native/independent-review gates. The initial native-first sequencing is deferred by that request, not silently recorded as passed.
