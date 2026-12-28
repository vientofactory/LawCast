# Chrome tool dictionary and lifecycle adapter

## Native evidence and previous test gap

After the document-owner repair, the user's Chrome reported `Failed to read the 'description' property from 'ModelContextTool': Required member is undefined`. This proves that this implementation requires a **top-level `description`**, rather than the editor draft's nested `naturalLanguageProperties.description`. It does not prove that registration, removal or invocation has subsequently succeeded.

The earlier double accepted the application's internal descriptor unchanged, so the passing pure tests did not establish the browser dictionary contract. The document-owned browser double now rejects nested-only descriptors and requires a top-level description and object input schema. The strict Node regression reproduces the reported missing-description failure for the old descriptor before verifying the adapter.

## Changes and ownership

- `frontend/src/lib/webmcp/runtime.client.ts` keeps the internal descriptor and window draft path unchanged, but explicitly projects `name`, `description`, `inputSchema`, `outputSchema`, `annotations` and `execute` into the Chrome flat descriptor.
- Chrome registration handles synchronous void or asynchronous completion. Explicit `unregisterTool(name)` cleanup is required for that adapter instead of assuming that an extra registration signal argument has native effect. Only successfully registered, scope-owned names are removed. A weakly held per-context owner token prevents late completion from deleting a newer mounted owner's registration.
- A missing Chrome removal API fails visibly before registration, rather than installing tools with no known cleanup path. Failed/foreign registrations are never removed. Registration does not silently retry another dictionary.
- Invocation options are optional. If the browser supplies no invocation signal, an uncanceled local signal permits normal execution; this does **not** fabricate native cancellation support. An explicit browser-provided signal still follows the previous cancellation/locking/validation behavior.
- `frontend/e2e/helpers/webmcp-contract.ts` now models the flat dictionary and explicit removal. It remains test-only, not a native browser certification.
- `frontend/scripts/webmcp.test.ts` adds optional-callback and partial/late-cleanup coverage, and tightens the existing owner regression to validate actual field placement.

No page/controller, backend, SSR, schema semantics, package dependency or browser setting changed. The interface adapter is the only application-source change.

## Verification

Branch: `codex/webmcp-client`.

- Baseline pure suite: 198 passed, zero failures/skips, exit 0.
- Modified pure suite: 202 passed, zero failures/skips, exit 0; the focused WebMCP suite has 26 passing cases.
- `npm run check` and `npm run build:node`: passed, exit 0.
- Root agent-guideline checker: zero violations, exit 0.
- Fault injection uses a separate copy: the new focused tests fail with exit 1 when only the pre-fix runtime is restored. This is an expected regression-detection result, not a passing native test.
- Copy-only rollback restores the previous document-owned, nested-dictionary implementation and 198-test state. The actual workspace retains the flat Chrome adapter.

Native Chrome discovery/invocation, native cancellation/removal behavior and the full browser/publication gates remain unverified. No commit or deployment was made. Public upstream IDL retrieval failed DNS resolution in this environment; the adapter uses the supplied native TypeError and local contract tests rather than claiming a fetched current Chrome IDL.

Artifacts and exact commands/output/status: `/private/tmp/lawcast-webmcp-chrome-schema/VERIFICATION.txt`, with `MODIFIED_FILE.tar.gz`, `DIFF_FILE.patch`, executable `ROLLBACK.sh`, `manifest.json` and original source backups beside it. The rollback affects this three-file follow-up only.

See [the owner repair](chrome-registration-compatibility.md) and [initial implementation](implementation-and-verification.md). Reload the local page before checking native discovery; registration success is not a substitute for invoking the resulting tools and exercising navigation/history cleanup.
