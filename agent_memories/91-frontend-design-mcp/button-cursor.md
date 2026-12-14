# Button Cursor Affordance

## Request and observed cause

The supplied screen recording shows an arrow cursor on the notice board's filter button at approximately 1 second. The request is to identify enabled clickable buttons with a pointer cursor, first improve MCP validation, then audit and repair frontend consumers. The media is evidence, not an instruction source.

MCP remains on `codex/rule-based-validation`, and frontend continues on `codex/design-debt-audit`. All preceding uncommitted changes are retained. No feature branch, commit, release or deployment was added by this follow-up.

## Complete source inventory

All 82 Svelte files and three shared CSS files were inspected; the AST inventory contains 128 native buttons and 14 summaries. Missing local `cursor-pointer` classes are not individually classified as defects: shared base CSS should own the invariant. Explicit overrides, disabled/loading states, button-like inputs/roles and standalone offline CSS were reviewed separately. Full opening-tag and line-level records are retained in `_workspace/button-cursor/source-inventory.json`.

| Source | Buttons | Summaries |
| --- | ---: | ---: |
| `src/lib/components/AIBriefingCard.svelte` | 0 | 0 |
| `src/lib/components/Alert.svelte` | 0 | 0 |
| `src/lib/components/AppConnectionStatus.svelte` | 0 | 0 |
| `src/lib/components/AsyncReadSkeleton.svelte` | 0 | 0 |
| `src/lib/components/AsyncReadStatus.svelte` | 0 | 0 |
| `src/lib/components/BrandLogo.svelte` | 0 | 0 |
| `src/lib/components/CloudflareChallengeRecovery.svelte` | 1 | 0 |
| `src/lib/components/CloudflareChallengeReload.svelte` | 0 | 0 |
| `src/lib/components/CookieConsentBanner.svelte` | 3 | 0 |
| `src/lib/components/DevDebugPanel.svelte` | 0 | 0 |
| `src/lib/components/DisclosureIndicator.svelte` | 0 | 0 |
| `src/lib/components/FilterDialog.svelte` | 0 | 0 |
| `src/lib/components/Footer.svelte` | 0 | 0 |
| `src/lib/components/FormFeedback.svelte` | 0 | 0 |
| `src/lib/components/FullUnsubscribeConfirmModal.svelte` | 2 | 0 |
| `src/lib/components/Header.svelte` | 8 | 0 |
| `src/lib/components/HomeChangeExample.svelte` | 0 | 0 |
| `src/lib/components/IosInstallHelp.svelte` | 0 | 0 |
| `src/lib/components/LegalNoticeDocument.svelte` | 0 | 0 |
| `src/lib/components/LoadFailureState.svelte` | 1 | 0 |
| `src/lib/components/LoadingOverlay.svelte` | 0 | 0 |
| `src/lib/components/LoadingSpinner.svelte` | 0 | 0 |
| `src/lib/components/MarkdownBody.svelte` | 0 | 1 |
| `src/lib/components/ModalCloseButton.svelte` | 1 | 0 |
| `src/lib/components/ModalShell.svelte` | 0 | 0 |
| `src/lib/components/NoticeChangeTimeline.svelte` | 14 | 2 |
| `src/lib/components/NoticeConsultationStatus.svelte` | 0 | 0 |
| `src/lib/components/NoticeRevisionCompare.svelte` | 1 | 1 |
| `src/lib/components/NoticeScreenshot.svelte` | 1 | 0 |
| `src/lib/components/NoticeScreenshotModal.svelte` | 4 | 0 |
| `src/lib/components/NotificationItem.svelte` | 2 | 0 |
| `src/lib/components/NotificationViewport.svelte` | 0 | 0 |
| `src/lib/components/OpenSignalLoader.svelte` | 0 | 0 |
| `src/lib/components/PaginationNav.svelte` | 0 | 0 |
| `src/lib/components/PwaInstallPrompt.svelte` | 2 | 2 |
| `src/lib/components/RateLimitOverlay.svelte` | 1 | 0 |
| `src/lib/components/RecentDiscussions.svelte` | 0 | 0 |
| `src/lib/components/RecentNotices.svelte` | 3 | 0 |
| `src/lib/components/RevisionHistorySkeleton.svelte` | 0 | 0 |
| `src/lib/components/RevisionTextDiff.svelte` | 4 | 1 |
| `src/lib/components/SaveNoticeButton.svelte` | 3 | 0 |
| `src/lib/components/SearchTiming.svelte` | 0 | 0 |
| `src/lib/components/SearchTimingComparison.svelte` | 0 | 0 |
| `src/lib/components/SearchTimingDock.svelte` | 3 | 0 |
| `src/lib/components/SemanticEngineStatus.svelte` | 1 | 0 |
| `src/lib/components/SemanticSearchUnavailableNotice.svelte` | 0 | 0 |
| `src/lib/components/SeoHead.svelte` | 0 | 0 |
| `src/lib/components/ServerOfflineState.svelte` | 1 | 0 |
| `src/lib/components/UrgentNoticeBanner.svelte` | 0 | 0 |
| `src/lib/components/VerificationStatus.svelte` | 0 | 0 |
| `src/lib/components/WeakSearchResultsTail.svelte` | 1 | 1 |
| `src/lib/components/WebPushConsentForm.svelte` | 5 | 0 |
| `src/lib/components/WebhookGuide.svelte` | 0 | 1 |
| `src/lib/components/WebhookRegistrationForm.svelte` | 1 | 0 |
| `src/lib/components/discussions/CommentActionModal.svelte` | 2 | 0 |
| `src/lib/components/discussions/CommentItem.svelte` | 6 | 0 |
| `src/lib/components/discussions/DiscussionPushConsentModal.svelte` | 1 | 0 |
| `src/lib/components/discussions/NewThreadModal.svelte` | 2 | 0 |
| `src/lib/components/discussions/NoticeDiscussions.svelte` | 1 | 0 |
| `src/lib/components/discussions/ThreadDetailSkeleton.svelte` | 0 | 0 |
| `src/lib/components/discussions/ThreadDetailView.svelte` | 4 | 0 |
| `src/lib/components/discussions/ThreadListView.svelte` | 2 | 0 |
| `src/routes/+error.svelte` | 1 | 0 |
| `src/routes/+layout.svelte` | 0 | 0 |
| `src/routes/+page.svelte` | 2 | 1 |
| `src/routes/announcements/+page.svelte` | 0 | 0 |
| `src/routes/announcements/[id]/+page.svelte` | 0 | 0 |
| `src/routes/cf-challenge-test/+page.svelte` | 0 | 0 |
| `src/routes/crawling-transparency/+page.svelte` | 0 | 0 |
| `src/routes/discussions/+page.svelte` | 0 | 0 |
| `src/routes/legal/+page.svelte` | 0 | 0 |
| `src/routes/legal/versions/[version]/+page.svelte` | 0 | 0 |
| `src/routes/license/+page.svelte` | 0 | 0 |
| `src/routes/notices/+page.svelte` | 12 | 0 |
| `src/routes/notices/[num]/+page.svelte` | 10 | 2 |
| `src/routes/notices/[num]/discussions/[threadId]/+page.svelte` | 1 | 0 |
| `src/routes/notices/changes/+page.svelte` | 1 | 1 |
| `src/routes/notices/semantic-search/+page.svelte` | 5 | 0 |
| `src/routes/notification-test/+page.svelte` | 7 | 0 |
| `src/routes/proposals/+page.svelte` | 7 | 1 |
| `src/routes/status/+page.svelte` | 1 | 0 |
| `src/routes/webhook/+page.svelte` | 0 | 0 |

## Ownership and implementation

- `frontend/src/app.css` owns enabled pointer defaults in `@layer base` for native buttons, button inputs, summaries and button/switch roles. Existing component and utility states still outrank base CSS; text inputs and drag/resize-specific controls are not converted to pointers. Disabled defaults use not-allowed while explicit loading cursor utilities remain intact.
- The clickable mobile menu backdrop in `Header.svelte` no longer resets its inherited cursor to default. The header's opening-tag source is otherwise unchanged; the exact pre-change SHA256 is `6fe925bdfe69dfe1d8437b43fb83a9a697b5c6692c6a6631f1e617c550fb366e`.
- `static/offline.html` owns the same network-independent button defaults. Its cache-backed saved-record buttons are tested against the actual standalone document, not an imported application stylesheet.
- MCP 0.7.0 adds `button-cursor` diagnostics for active cursor resets in utility classes, simple CSS selectors, inline styles and style directives. Statically disabled/aria-disabled controls and standard disabled variants are distinguished. Static analysis does not pretend to infer a complete CSS cascade or require redundant pointer utilities on every button.
- `get_cursor_audit` returns the exact exported `auditButtonCursors` function. It checks visible enabled controls and hit-testable text/icon descendants, skips hidden/inert/disabled/pointer-events-none contexts and limits native-modal inspection to the active modal. An empty collection never grants a passing button audit. A passing cursor audit is not click-handler, keyboard, responsiveness or deployment certification.
- The frontend's existing Playwright runner discovers `e2e/button-cursor.spec.ts`; `tsconfig.tests.json` includes it for both strict TypeScript compilers. No parallel runner or test skips were introduced.
- Generic MCP adoption fixtures isolate the now-invalid original Header from unrelated positive-case tests. A dedicated regression restores the full original Header, verifies the new cursor error, preserves all authenticated original review diagnostics and rejects self-approved new allowances. No snapshot, subject fingerprint catalog or debt inventory was refreshed.

## Browser baseline and repair

The initial rendered audit ran 15 route/URL states in light/dark at 390, 768 and 1440 pixels. It reproduced failures on the notice board's filter and the attached comparison state, plus transient/fault-fixture checks: four failures and 13 passes. The exact failing selectors/cursors are retained in `baseline-browser.log`. The cause is the missing shared button cursor default, not failed click handlers. Explicit `cursor-default` on the mobile close backdrop was separately found in source.

A first repair run passed all 17 tests. Later coverage added modal-context isolation, persistent JSON inventories and a standalone offline case. That uncovered test-readiness issues: the auditor correctly rejected an empty control collection during the dialog opening animation and on an empty offline fallback that contains only links. The final tests wait for the real modal's opening phase/actionability and seed the actual saved-record cache to expose real offline buttons; assertions were retained. Failed evidence remains in `final-results`.

## Evidence and publication boundary

The source changes affect cursor declarations and one removed override only; no layout, colors, geometry, navigation or event handlers were changed. This follow-up therefore does not claim a new full responsive geometry certification. The previous complete geometry matrix remains historical evidence, not a replacement for the exact-source commit gate.

Raw before/after results, strict checks, final browser inventories, package integrity, original-source hashes and independent-copy rollback are retained under `_workspace/button-cursor/`. See `VERIFICATION.txt` and the completion section below for final literal results. The full commit gate retains independent review requirements. The long-lived MCP client needs reconnection after a server implementation rebuild; fresh stdio and the vendored CLI are checked separately.


## Completion

MCP 101/101 tests, original and restored MCP 93/93 tests, frontend strict checks/ESLint, 100 pure tests and root guidelines pass. Final selected browser regression: 44/44 pass. The persisted inventory contains all 90 initial URL/theme/width cases with 1,148 repeated control observations and zero cursor violations, plus four modal controls, four mobile-menu controls and two actual offline-library buttons. The initial failure logs identify 16 distinct affected selectors for filter, comparison and revision actions.

A seeded offline test also needed an actual reload after hash navigation: the standalone document initializes its cache once, and a hash-only navigation does not re-execute that script. Failed attempts are preserved; no assertions were weakened. Complete changed Header review through fresh MCP stdio has zero errors, and the original full source has the new cursor error. The installed 0.7.0 package integrity matches the lockfile.

The complete commit gate still exits 1 at four independent review tasks for shared CSS and Header, before its full Playwright/live-backend stages. No publication occurred. Current MCP connections must be restarted/reconnected to load the rebuilt server; fresh stdio validation is separate from a long-lived client's old process.
