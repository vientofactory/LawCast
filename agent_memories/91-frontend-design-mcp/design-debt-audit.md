# SvelteKit and CSS Design Debt Audit

## Scope and reproducible inventory

Audit date: 2026-12-12. This investigation starts from the existing uncommitted MCP 0.5.0 work, not the repository HEAD. Existing backend work is untouched. MCP stays on `codex/rule-based-validation`; frontend follow-up lives on `codex/design-debt-audit`, preserving its existing package changes.

Every source file under `frontend/src` was enumerated: 82 Svelte, three CSS, 87 TypeScript, one JavaScript, one HTML, five JSON and one Markdown file. The MCP AST/PostCSS gate inspects all 85 Svelte/CSS files, including route-local components. Supplementary source inspection covers the two standalone HTML shells, runtime DOM style owners, theme metadata, chart configuration and server OG rendering. This is full source inventory, not a claim that every route/state has passed visual, accessibility or cross-engine review.

Commands and full location-level findings are retained under ignored `_workspace/design-debt-audit/`: `before.json`, `after.json`, `extra-inventory.json`, test logs and `VERIFICATION.txt`. Reproduce the live inventory with `node frontend-mcp/src/cli.js --project frontend`; exit 1 currently reflects open independent-review tasks, not new mechanical errors. No snapshot, subject approval or legacy debt inventory was regenerated.

## Findings and ownership

| Priority | Finding and evidence | Responsible next action |
| --- | --- | --- |
| HIGH | Tailwind v4 token shorthand bypassed unknown-token checks; CSS `@apply` bypassed palette/focus/decoration checks. Before: both negative controls returned empty findings. | Fixed in MCP 0.6.0 by sharing one utility inspector between Svelte and PostCSS. Markup, local CSS, standalone CSS, project and real stdio controls are tested. |
| HIGH | A successful pre-change project gate inherited 786 diagnostics, including 236 CSS error-level diagnostics. | New `inventory.byRule` exposes total/active/legacy counts. Keep diagnostic severity distinct from active gate status; legacy debt is not renewed design approval. |
| MEDIUM | `src/app.css:21-58` used five raw switch colors and a decorative thumb shadow. The same classes serve header theme and webhook notification switches. | Replaced consumers with existing semantic control-border/accent/status-warning/primary tokens; removed shadow. Preserved geometry, thumb movement, accessible switch state and handlers. Both consumers require browser proof. |
| MEDIUM | Original `src/app.css:178-189` retained three rules for retired `lc-card-list-link`, including accent hover that contradicts the current list contract. Repository-wide source search found no remaining consumer. | Removed only this dead block; native destination semantics and current `lc-list-link` focus rules remain unchanged. |
| MEDIUM | Shared CSS still contains directly specified colors/decorations and repeated selector contexts. `app.css` and `layout.css` split ownership, plus broad substring utility overrides and important radius rules. | Migrate by component/consumer with computed-cascade and visual proof; do not globally replace literals or delete repeated selectors that may belong to different media/theme contexts. |
| MEDIUM | `src/routes/proposals/+page.svelte:264-319` defines chart/grid/tooltip palettes inside script literals. Static CSS rules do not inspect Chart.js computed rendering. | Consolidate chart color ownership using resolved semantic tokens, then test theme changes, tooltip readability and chart recreation. The SSR table/export behavior must remain intact. |
| MEDIUM | `static/offline.html:12-29` duplicates a network-independent token subset. `static/pwa-start.html` also owns inline styles. | Keep offline rendering independent of network assets; extend parity tests rather than importing network CSS. PWA Node and workerd tests own acceptance. |
| MEDIUM | 444 inherited Svelte review diagnostics cover small text, arbitrary utilities, dynamic classes/styles, custom CSS and suppression review. The status and notice routes have the largest review surface. | Use the per-file inventory below to schedule state-specific checks; do not equate diagnostic counts with unique bugs or wholesale rewrite components. |
| LOW | Theme metadata uses literal colors in `src/lib/theme.ts:7-8`; server OG images use a separate palette in `src/lib/server/og-image.ts:39-43,244-245`. | Treat metadata and image rendering as separate consumers, not ordinary browser CSS errors. Preserve the Workers WASM/font and network-independent startup contracts. |

## Before and after rule inventory

Counts are diagnostics, not unique user-visible bugs. Multiple diagnostics may refer to one declaration. Token definitions require review, and semantic shadow aliases may resolve to `none`; computed behavior must distinguish these from actual decoration. An inherited review is not a fresh rendered-UX approval.

| Rule | Before | After | Active after | Legacy after |
| --- | ---: | ---: | ---: | ---: |
| `custom-style` | 458 | 458 | 0 | 458 |
| `decoration` | 37 | 36 | 0 | 36 |
| `divider-review` | 1 | 1 | 0 | 1 |
| `dynamic-style` | 91 | 91 | 0 | 91 |
| `raw-color` | 199 | 194 | 0 | 194 |

After this repair: `mechanicalPassed=true`, `reviewComplete=false`, `pendingReviewCount=2`, `passed=false`. Both pending tasks concern changed `src/app.css`: custom-style review and shared-css-cascade review. The checker deliberately keeps these open; screenshots or agent self-assessment do not grant independent approval.

## Shared CSS complexity inventory

Repeated selector counts include legitimate media/theme variants; these are investigation leads, not deletion instructions.

| File | Lines | Rules | Declarations | Important | Repeated selectors |
| --- | ---: | ---: | ---: | ---: | ---: |
| `src/app.css` | 1918 | 311 | 882 | 18 | 24 |
| `src/lib/styles/layout.css` | 1375 | 258 | 710 | 7 | 34 |
| `src/lib/styles/pretendard.css` | 83 | 0 | 36 | 0 | 0 |

Standalone inline CSS produces 27 diagnostics in `static/offline.html` and nine in `static/pwa-start.html`. These are supplementary findings, excluded from the 85-file project totals. Their token definitions are intentional network-independent ownership, not automatically errors.

## Complete source-level diagnostic index

Every Svelte/CSS source is listed, including zero-finding files. Detailed rule/message/fix/line/source hashes are in the JSON reports. The table records the pre-change inventory to preserve investigation provenance.

| Source | Errors | Reviews |
| --- | ---: | ---: |
| `src/app.css` | 235 | 95 |
| `src/lib/components/AIBriefingCard.svelte` | 0 | 5 |
| `src/lib/components/Alert.svelte` | 0 | 0 |
| `src/lib/components/AppConnectionStatus.svelte` | 0 | 0 |
| `src/lib/components/AsyncReadSkeleton.svelte` | 0 | 0 |
| `src/lib/components/AsyncReadStatus.svelte` | 0 | 0 |
| `src/lib/components/BrandLogo.svelte` | 0 | 1 |
| `src/lib/components/CloudflareChallengeRecovery.svelte` | 0 | 1 |
| `src/lib/components/CloudflareChallengeReload.svelte` | 0 | 0 |
| `src/lib/components/CookieConsentBanner.svelte` | 0 | 8 |
| `src/lib/components/DevDebugPanel.svelte` | 0 | 6 |
| `src/lib/components/DisclosureIndicator.svelte` | 0 | 0 |
| `src/lib/components/FilterDialog.svelte` | 0 | 2 |
| `src/lib/components/Footer.svelte` | 0 | 3 |
| `src/lib/components/FormFeedback.svelte` | 0 | 0 |
| `src/lib/components/FullUnsubscribeConfirmModal.svelte` | 0 | 2 |
| `src/lib/components/Header.svelte` | 0 | 14 |
| `src/lib/components/HomeChangeExample.svelte` | 0 | 1 |
| `src/lib/components/IosInstallHelp.svelte` | 0 | 0 |
| `src/lib/components/LegalNoticeDocument.svelte` | 0 | 0 |
| `src/lib/components/LoadFailureState.svelte` | 0 | 2 |
| `src/lib/components/LoadingOverlay.svelte` | 0 | 3 |
| `src/lib/components/LoadingSpinner.svelte` | 0 | 1 |
| `src/lib/components/MarkdownBody.svelte` | 0 | 6 |
| `src/lib/components/ModalCloseButton.svelte` | 0 | 0 |
| `src/lib/components/ModalShell.svelte` | 0 | 7 |
| `src/lib/components/NoticeChangeTimeline.svelte` | 0 | 17 |
| `src/lib/components/NoticeConsultationStatus.svelte` | 0 | 0 |
| `src/lib/components/NoticeRevisionCompare.svelte` | 0 | 6 |
| `src/lib/components/NoticeScreenshot.svelte` | 0 | 4 |
| `src/lib/components/NoticeScreenshotModal.svelte` | 0 | 2 |
| `src/lib/components/NotificationItem.svelte` | 0 | 5 |
| `src/lib/components/NotificationViewport.svelte` | 0 | 4 |
| `src/lib/components/OpenSignalLoader.svelte` | 0 | 1 |
| `src/lib/components/PaginationNav.svelte` | 0 | 1 |
| `src/lib/components/PwaInstallPrompt.svelte` | 0 | 8 |
| `src/lib/components/RateLimitOverlay.svelte` | 0 | 2 |
| `src/lib/components/RecentDiscussions.svelte` | 0 | 5 |
| `src/lib/components/RecentNotices.svelte` | 0 | 8 |
| `src/lib/components/RevisionHistorySkeleton.svelte` | 0 | 0 |
| `src/lib/components/RevisionTextDiff.svelte` | 0 | 5 |
| `src/lib/components/SaveNoticeButton.svelte` | 0 | 0 |
| `src/lib/components/SearchTiming.svelte` | 0 | 5 |
| `src/lib/components/SearchTimingComparison.svelte` | 0 | 7 |
| `src/lib/components/SearchTimingDock.svelte` | 0 | 7 |
| `src/lib/components/SemanticEngineStatus.svelte` | 0 | 5 |
| `src/lib/components/SemanticSearchUnavailableNotice.svelte` | 0 | 0 |
| `src/lib/components/SeoHead.svelte` | 0 | 0 |
| `src/lib/components/ServerOfflineState.svelte` | 0 | 3 |
| `src/lib/components/UrgentNoticeBanner.svelte` | 0 | 1 |
| `src/lib/components/VerificationStatus.svelte` | 0 | 2 |
| `src/lib/components/WeakSearchResultsTail.svelte` | 0 | 0 |
| `src/lib/components/WebPushConsentForm.svelte` | 0 | 17 |
| `src/lib/components/WebhookGuide.svelte` | 0 | 1 |
| `src/lib/components/WebhookRegistrationForm.svelte` | 0 | 0 |
| `src/lib/components/discussions/CommentActionModal.svelte` | 0 | 9 |
| `src/lib/components/discussions/CommentItem.svelte` | 0 | 0 |
| `src/lib/components/discussions/DiscussionPushConsentModal.svelte` | 0 | 0 |
| `src/lib/components/discussions/NewThreadModal.svelte` | 0 | 8 |
| `src/lib/components/discussions/NoticeDiscussions.svelte` | 0 | 3 |
| `src/lib/components/discussions/ThreadDetailSkeleton.svelte` | 0 | 1 |
| `src/lib/components/discussions/ThreadDetailView.svelte` | 0 | 13 |
| `src/lib/components/discussions/ThreadListView.svelte` | 0 | 14 |
| `src/lib/styles/layout.css` | 1 | 11 |
| `src/lib/styles/pretendard.css` | 0 | 0 |
| `src/routes/+error.svelte` | 0 | 3 |
| `src/routes/+layout.svelte` | 0 | 3 |
| `src/routes/+page.svelte` | 0 | 8 |
| `src/routes/announcements/+page.svelte` | 0 | 0 |
| `src/routes/announcements/[id]/+page.svelte` | 0 | 3 |
| `src/routes/cf-challenge-test/+page.svelte` | 0 | 0 |
| `src/routes/crawling-transparency/+page.svelte` | 0 | 31 |
| `src/routes/discussions/+page.svelte` | 0 | 13 |
| `src/routes/legal/+page.svelte` | 0 | 0 |
| `src/routes/legal/versions/[version]/+page.svelte` | 0 | 0 |
| `src/routes/license/+page.svelte` | 0 | 16 |
| `src/routes/notices/+page.svelte` | 0 | 35 |
| `src/routes/notices/[num]/+page.svelte` | 0 | 25 |
| `src/routes/notices/[num]/discussions/[threadId]/+page.svelte` | 0 | 11 |
| `src/routes/notices/changes/+page.svelte` | 0 | 7 |
| `src/routes/notices/semantic-search/+page.svelte` | 0 | 2 |
| `src/routes/notification-test/+page.svelte` | 0 | 0 |
| `src/routes/proposals/+page.svelte` | 0 | 24 |
| `src/routes/status/+page.svelte` | 0 | 37 |
| `src/routes/webhook/+page.svelte` | 0 | 0 |

## Validation and remaining work

See `VERIFICATION.txt` and the completion update below for actual commands/results. Static review does not establish route-state completeness, accessible contrast, touch/native keyboard behavior or cross-engine equivalence. Full Playwright commit gate and independent CSS approval remain prerequisites to publication; no commit, release or deployment is part of this local follow-up.

Next repair order: shared-CSS consumer color/cascade consolidation, chart runtime palette ownership, offline parity automation, then per-route metadata/readability and dynamic-state review. Preserve existing shared components, loading/cancellation semantics, native links and all assertions. Do not silence debt by refreshing approval catalogs.

### Completion evidence

- MCP: 93/93 tests, strict TypeScript and Prettier pass. Fresh real SDK stdio reports 0.6.0 and rejects both utility bypasses.
- Frontend: Svelte check reports zero errors/warnings; TS6/TS7, ESLint, 100 pure tests and repository guidelines pass.
- Browser: 26 switch/theme/webhook cases pass. The complete template suite passes 16 tests containing 640 fixed responsive states; all retained PNG SHA256s were reopened and verified. This covers its 14 template URLs plus two comparison states, not every possible route/transient state/engine. Complete light/dark phone/tablet/desktop home and webhook screenshots were inspected; remaining screenshots await independent review.
- The first color-probe attempt failed two reduced-motion tests because one probe was restyled synchronously across transitions. Fresh pre-styled probes fixed the test interference without weakening assertions. The first passing responsive output was subsequently cleared by Playwright's default output cleanup; the entire unchanged matrix was rerun to a separate retained directory, passing again.
- `npm run test:e2e:all` exits 1 at the design gate: mechanical checks pass, but changed app CSS has two independent review tasks. Later Playwright/live-backend stages are unrun by that command. Selected mock browser tests do not replace it.
- The already connected MCP tool process still returns the old `pass` for the CSS apply negative control. Reconnect the MCP client to load built 0.6.0; fresh stdio and installed CLI behavior are verified, but the long-lived process is not claimed as updated.
- Independent rollback restores original CSS bytes and 85/85 baseline tests; working source retains the repair. Original hashes, executable rollback, complete diff and changed source archive are retained under `_workspace/design-debt-audit/`.
