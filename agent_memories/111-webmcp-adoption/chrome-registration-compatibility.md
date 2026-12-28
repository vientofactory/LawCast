# Chrome registration entry-point compatibility

## Observed cause

The user's enabled isolated Chrome showed a secure localhost context, `document.modelContext.getTools` as a function, but `window.toolManager.registerTool` as undefined. A subsequent console screenshot confirmed that **`document.modelContext.registerTool` is a function**; window/navigator registration entry points were undefined. The previous binding checked only the editor draft's window entry point and silently skipped registration. Empty discovery therefore did not establish that WebMCP itself was disabled.

This observation establishes the registration owner, not the accepted registration dictionary, cancellation options or native invocation behavior. Do not claim successful native registration until the user reloads and real discovery/invocation succeeds.

## Repair

- `frontend/src/lib/webmcp/runtime.client.ts` now selects `document.modelContext.registerTool` first and retains the draft's window fallback only when document registration is absent. The method is called with its actual receiver; owned registration abort cleanup is preserved. Rejected registration does not trigger a speculative retry using a different schema or owner.
- Native registration errors now produce one `[LawCast WebMCP] Tool registration failed:` console warning before the owned registration set is aborted. Normal teardown aborts do not produce duplicate warnings. Invocation error redaction remains unchanged.
- `frontend/e2e/helpers/webmcp-contract.ts` now installs its explicit double on the observed document owner instead of masking the mismatch with a window-only double. This is still a contract double, not native proof.
- Three new strictly checked Node cases cover document-only registration, receiver/cleanup correctness, owner precedence and fallback, and once-only rejection diagnostics.

No page/controller, backend, server loader, proxy, SSR payload, schema shape, dependency, flag or user Chrome setting changed in this repair. The runtime still uses the original draft registration dictionary. If the installed Chrome rejects that dictionary or does not support abort-based removal, the new visible native error and actual prototype/signature evidence are required before changing those contracts.

## Verification

On branch `codex/webmcp-client`:

- Baseline pure suite: 195 passed, zero failures/skips, exit 0.
- Modified pure suite: 198 passed, zero failures/skips, exit 0.
- `npm run check`: Svelte zero errors/warnings; TypeScript 6/7 application/test checks, vendor and license suites passed, exit 0.
- `npm run build:node`: passed, exit 0.
- Root agent-guideline checker: zero violations, exit 0.
- A separate frontend copy restores the three files to the pre-repair binding and 195-test state. The actual workspace retains the document-owner fix.
- Browser/native workflow and the full frontend commit gate remain unverified; no commit/deployment was made. Prior Playwright permission and independent-design-review limitations are not treated as resolved by these pure checks.

Artifacts and exact commands/results: `/private/tmp/lawcast-webmcp-document-binding/VERIFICATION.txt`, with sibling `MODIFIED_FILE.tar.gz`, `DIFF_FILE.patch`, executable `ROLLBACK.sh`, `manifest.json` and preserved `original/` files. This rollback undoes only the document-owner follow-up, not the initial WebMCP implementation.

## Next native check

Reload the local `/notices` page in the enabled profile, then inspect `await document.modelContext.getTools()`. Expected application catalog size is five on the board and six on detail after hydration. If registration rejects, capture the full new warning; owner presence alone does not prove schema compatibility. See [implementation and verification](implementation-and-verification.md).

## Dictionary follow-up

The next native error established that the document implementation requires a top-level description. See [the Chrome dictionary/lifecycle adapter](chrome-tool-dictionary.md) for that separate repair, strict regression coverage and the still-incomplete native workflow. The results above describe the owner-only repair.
