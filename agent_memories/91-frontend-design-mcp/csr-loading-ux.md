# CSR history loading hierarchy and MCP enforcement

Release follow-up: [completed release and production verification](../17-ssr-payload-minimization/release-verification-20261201.md). Historical implementation-stage statements below describe their original checkpoint.

## Scope and ownership

Implemented on 2026-12-01 JST. Frontend continues on `codex/detail-ssr-deferral-20261201`; MCP changes use `codex/csr-loading-ux-20261201`. No commit, release, deployment or backend change. Existing unrelated changes and the preceding SSR optimization remain intact.

This follows [the detail SSR optimization](../17-ssr-payload-minimization/detail-ssr-optimization-20261201.md). The work changes presentation and authoring verification, not the notice-scoped fetch/cursor/abort state machine or SEO body rendering.

## UI implementation

- `frontend/src/lib/components/RevisionHistorySkeleton.svelte` owns one fixed three-row placeholder shape shared by initial and appended history loading. It reuses the actual flat `lc-history-record` divider treatment instead of nested bordered cards. Semantic neutral tokens and 44px action-shaped placeholders mirror the real records without creating fake controls.
- The skeleton root has `data-loading-skeleton`, `aria-hidden="true"` and `motion-safe:animate-pulse`. Reduced-motion mode has no pulse. Widths are constrained or flex-wrapped for narrow/enlarged-text layouts.
- `NoticeChangeTimeline.svelte` uses the common section-heading class for the title, a muted unboxed icon and a smaller normal-weight summary status. The summary can wrap rather than crowd the disclosure indicator at narrow widths.
- Initial loading has a concise polite live status outside the busy skeleton subtree. Marked busy regions use `data-loading-region` and `aria-busy`. Existing records remain visible during append; the existing append status remains outside its busy subtree.
- The explanatory introduction appears after history is ready, so it does not compete with the initial loading status. Unloaded, loading, error and genuine empty states remain distinct. Comparison controls do not appear before data is ready.
- Existing cancellation, deep links, first-open deduplication, comparison navigation and pagination remain unchanged. The server still does not fetch ancillary history or serialize initial records.

## MCP rules and package

MCP 0.1.8 introduces the `async-loading` error rule and an accompanying policy principle. The AST validator enforces explicit loading contracts:

- A `data-loading-region` requires `aria-busy`.
- A `data-loading-skeleton` requires literal `aria-hidden="true"`.
- Skeleton subtrees reject real interactive controls, keyboard stops, editable regions and live/interactive roles. Noninteractive presentation roles remain valid.
- Animation utilities throughout skeleton subtrees require `motion-safe:`; `animate-none` remains valid.

Phase readiness, live-status placement, actual motion preference, focus, theme and layout are checked in the browser rather than claimed as static proof. Existing color, decoration, token, class and commit-gate rules were not relaxed. No new class hooks were added.

Source ownership: `frontend-mcp/src/review.ts`, `src/types.ts`, `design/policy.json`; strict TypeScript regressions in `test/review.test.ts`. Real MCP stdio coverage checks the new principle and rejection behavior. Server version metadata now reads the owning package manifest instead of retaining the old hardcoded version.

The generated source snapshot includes the new component. Frontend consumes the new vendored 0.1.8 tarball and synchronized npm 11.13.0 lockfile. The existing timeline review allowance was refreshed for exact source hash/findings after runtime review; its unchanged component-local CSS properties remain explicitly declared. The new skeleton passes static review **without an allowance**. Project design validation passes with zero unused allowances. Repeated installs leave both lockfiles unchanged.

The already-connected external MCP session is not represented as hot-reloaded. The checked artifacts are the updated source/package, fresh-process stdio tests, installed-package component/rule checks and frontend CLI gate.

## Regression proof

Evidence directory: `_workspace/csr-loading-ux-20261201/`.

Baseline reproduction before the implementation:

- Three new MCP rule tests fail because the old validator does not enforce the loading contract.
- One targeted initial-loading Playwright case fails because the old CSR initial state has only a text message and no shared skeleton.

Final results:

- MCP: **55 tests passed**, including real stdio protocol tests; typecheck and formatting pass.
- Frontend: complete `npm run check`, 56 Node unit tests, project design check, ESLint and changed-source formatting pass.
- Consumer Playwright suite: **102 passed** on desktop/mobile. Sixteen initial-loading cases cover 320px/1280px, light/dark and reduced/normal motion, with 200% text at 320px. Assertions cover heading/status hierarchy, hidden three-row skeletons, no placeholder controls, busy semantics, live-status placement, absence of fake zero/comparison states, motion, horizontal overflow, focus and the loaded transition. Existing error/retry coverage now checks skeleton removal and retry loading before a genuine empty result.
- Revision suites: **55 passed**, including 125 records, cross-page comparison, cancellation, deep links and responsive/reduced-motion behavior. Append tests assert the shared skeleton contract and the animated root's reduced-motion behavior while preserving the prior row assertions.
- Native workerd framework suite: **32 passed**. Total selected Playwright coverage: **189 passed**. These are not represented as the entire release/commit matrix or live production integration.
- Chrome Computer Use observed dark initial loading and appended placeholders, then a successful loaded state and light-theme title/status hierarchy. Playwright stores screenshots for all initial-loading combinations. The HTTP fixture adds an explicit optional history delay for visual inspection; its default remains zero.
- Root agent-guideline checker passes with zero violations.

## Reversible delivery

The four proof artifacts are `MODIFIED_FILE.tar`, `DIFF_FILE.patch`, `VERIFICATION.txt` and executable `ROLLBACK.sh` in the evidence directory. The patch is relative to the **start of this follow-up**, not frontend HEAD: sixteen preexisting files retain SHA256 and mode baselines, and two new files were initially absent. This prevents rollback from undoing the preceding CSR/SSR optimization.

Rollback was tested on a separate full frontend/MCP copy, seeded with the prior optimization artifact. It restores all sixteen hashes/modes and removes the two new files. The restored frontend's original first-open/reopen browser test passes on desktop and mobile (**2 passed**), proving prior CSR behavior survives the UI-only rollback. The real worktrees remain modified.

Exact commands, inputs, literal outputs and exit statuses are in `VERIFICATION.txt`. No application CPU improvement is newly claimed from these presentation changes; the prior CPU experiment is a separate historical measurement.
