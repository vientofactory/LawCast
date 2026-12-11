# Floating mobile navigation

## Ownership and behavior

The shared `frontend/src/lib/components/Header.svelte` already owned bottom navigation, its active-route logic, reader-mode replacement, modal focus restoration and the existing menu sheet. That surface previously appeared only in installed standalone mode. The follow-up extends it to all phone-width viewports below768px, in ordinary browser and standalone modes, rather than creating a second floating action or another menu state.

The existing navigation now floats inside a neutral enclosed border, with a12px-or-safe-area gap on the sides and bottom. The bar retains the existing notice/change/discussion links and More action. More opens the same bottom sheet in both display modes; the shared motion owner reads its actual bottom placement and retains the existing opaque enter/exit motion. The header menu toggle stays hidden in both ordinary mobile browsers and installed mode; the lower More action is the single mobile menu invoker. Desktop navigation and the existing landscape/tablet breakpoint policy remain unchanged.

The app-shell reservation measures the entire distance from the floating bar's top to the viewport bottom, including its bottom gap. It updates on element resize and window resize and resets to zero while the bar is hidden. Existing body/footer padding, cookie controls and notification placement reuse `--lc-app-nav-height`. Root scroll padding consumes the same inset for native scrolling. Do not reserve only the painted bar height: that clips the last footer actions behind the floating surface.

The existing `html[data-app-display]` mount signal also gates initial exposure: rendering the bar before handlers attach lets a first tap disappear. Do not duplicate hydration state in Header. The module-hold regression requires the bar to stay hidden until the app mount signal, then verifies an actual lower touch opens the sheet.

Keyboard visibility retains the existing VisualViewport owner. The bar hides while the modeled keyboard is open, restores without changing the draft, and leaves no desktop padding. The existing single navigation surface still swaps to opt-in reader tools rather than stacking another fixed toolbar.

## Reading-space invariant

At320x568 with200% root text, keeping the app bar, header, comparison settings and diff navigation sticky simultaneously left no room for a focused reading control. Root scroll padding alone did not solve that physical space conflict. The existing timeline measurement now subtracts the shared app inset from available height. It retains the existing compact settings treatment when it fits, but leaves settings in ordinary document flow when sticky chrome would consume more than60% of that usable height. Settings remain scrollable and focusable; no controls or assertions were removed.

The timeline's existing focus-reveal owner also excludes the app inset from its bottom boundary and retains the pagination preventScroll guard. Its settings-alignment branch applies only while the settings are actually sticky. The adaptive `data-toolbar-flow` flag is rendered from Svelte state; an imperative dataset-only flag used solely by scoped CSS can cause that selector to be eliminated as unused. Keep the strict original top/center/bottom hit checks and cross-engine theme suite.

## Proof and test boundaries

`frontend/e2e/mobile-floating-menu.spec.ts` uses the owning Playwright runner and strict TypeScript checks. The original ordinary-mobile regression fails because the bottom navigation is hidden. Modified tests exercise360x740 and430x932 phones, DPR3, both offset grip directions,100/200% root text, light/dark, reduced/normal motion, actual touchscreen taps and nine-point contact ownership. Chromium scroll uses trusted CDP input; Firefox/WebKit scroll is explicitly labeled deterministic layout modeling.

Checks require at least48px touch targets, lower-zone contact, bottom-sheet placement, first-view lower close reachability, focus return to the actual More invoker, route/active state, unchanged search URL, keyboard draft recovery, footer clearance and zero desktop reservation. The authoritative40-case responsive runner executes all five affected initial URLs in ordinary browser mode; the existing five standalone matrices are retained. Full-page PNGs and layout audit results belong to the runner, not generated mockups.

This is a software contact/viewport model, not a physical reach/fatigue, browser-toolbar, OS-keyboard or hardware-installation study. Safe-area CSS uses the browser's actual environment values; desktop automation does not establish physical-device inset behavior.

## Evidence and review boundary

The persistent evidence directory is `/Users/doyeonkim/.codex/visualizations/2026/12/10/01a25e6a-dde8-7b11-ae69-f4574e20c3e7/mobile-floating-menu`. Exact commands, literal outputs, current hashes, screenshots, independent-copy rollback and source phases are recorded in `VERIFICATION.txt` there. The new archive rolls back only this follow-up, preserving the prior roadmap implementation and all earlier user WIP.

The complete changed Header source has static errors0 and14 custom/dynamic review findings. The complete changed NoticeChangeTimeline source has static errors0 and17 review findings, including existing conditional-divider and accessibility-suppression review items; runtime review remains required. Renewed exact-hash owner approval is separate from browser checks and snapshot generation. Existing pending notices approval is not silently inherited. No commit, PR, release or deployment is requested. A selected-suite pass is not the complete `npm run test:e2e:all` commit gate.


The first complete default run is preserved with775 passed and12 failed: eight first-tap hydration failures and four enlarged-reading overlay failures. Focused corrections preserve every assertion. The initial webhook responsive fixture inherited blocked service workers and showed an artificial pushManager error; the corrected webhook context explicitly allows its real worker. Its full40-case matrix is rerun, not silently approved from geometry alone. All final commands, source hashes, actual suite counts and the separate bundled-snapshot boundary remain in the verification record.

## Comparison exit ownership

When comparison settings move into document flow, the lower navigation replaces its change-history destination with `비교 해제`. The existing MobileTools context holds an owner callback registered by the open comparing timeline. It invokes the existing `selectComparison(null, null)` handler; identity-checked cleanup removes the callback on route changes or comparison closure. Reader mode remains opt-in and does not create a second toolbar.

The exit-availability regression now checks the actual lower exit target: at least48px, in the lower contact zone, with center hit ownership. Original selector focus, clear and reading-space assertions remain intact. The current-source exit/cleanup and original focus checks passed26 tests. The previous related run retained134 passes and one failure because its exit invariant exposed the need for this lower action.

The owner approved the exact final Header SHA-256 `d9c7866c6a6c04181fabbdf46fb48f8ccc78f64009df1de0870fba7dc458e38a` and NoticeChangeTimeline SHA-256 `3c2118ef5ed19151010f2633de719e16bc338bcdec270adb9678817db5d846d4` with the answer `하단 비교 해제 포함 승인`. Approval does not regenerate the bundled MCP snapshot. The separate design command still reports a stale snapshot (exit2).

## Prompt stacking regression

The analytics suite exposed four mobile failures after ordinary-browser navigation became fixed: cookie consent already consumed `--lc-app-nav-height`, while installation placement only added the consent element height. Installation could overlap the relocated consent banner. The installation owner now includes the app inset in its existing consent-clearance calculation; no new positioning owner or test relaxation was introduced. All15 analytics/prompt lifetime checks passed after this correction. The user approved PwaInstallPrompt SHA-256 `bd66464503faf735b43ce8c79521b866db2f4b39447523cf32b80375b1617dec` (`해당 수정본 승인`). Full final results and source phases are recorded in the persistent verification file.

## Upper mobile toggle removal

The follow-up request removes the redundant upper hamburger below768px, including before hydration. The existing scoped display rule now applies in either display mode, without deleting Header state, its desktop-fit observer anchor, or menu focus ownership. Desktop navigation is unchanged. Responsive, landscape accessibility, header compaction, theme, hard-reload focus and touch palette tests invoke the existing lower More control instead. They retain focus restoration, menu route closure, contrast, motion and hit assertions. The hard-reload keyboard test explicitly checks that the upper toggle is hidden and focuses the lower invoker before Enter.

Header's new review hash is `6fe925bdfe69dfe1d8437b43fb83a9a697b5c6692c6a6631f1e617c550fb366e`; the user approved this exact source with `상단 버튼 숨김 승인`. The post-prompt validation was deliberately interrupted for this new request and is not a completed gate. Final source-specific results belong to `post-hide-header-regression.log`.

## Full publication gate: peripheral clearance

The first complete staged commit hook passed the default789 cases and subsequent required suites through screenshot-modal, then rejected the semantic timing comparison case (69 passed,1 timed out). Its failure screenshot showed the collapsed Search Timing toggle behind the newly shared lower app navigation; SemanticEngineStatus used the same missing app-inset pattern. This was a real contact obstruction, not a reason to increase timeouts or retries.

Both existing position owners now add `--lc-app-nav-height` to their consent-clearance formulas. The semantic test retains every original comparison assertion and adds actual lower-bar clearance plus center hit ownership for the collapsed timing toggle and engine status trigger. The entire semantic suite passed70 cases, then72 with two full40-case responsive URL matrices. Light/dark390/768/1440px full-page screenshots were inspected, and all80 PNG hashes matched reports. The two source hashes require owner review before regenerating the package and rerunning the full staged matrix. No frontend authored commit or frontend PR was created from the failed gate. Design-package draft PR21 at9e31ad0 has green Node22/24 CI but predates this peripheral follow-up.

Evidence for publication is `/Users/doyeonkim/.codex/visualizations/2026/12/10/01a25e6a-dde8-7b11-ae69-f4574e20c3e7/mobile-publication`. Preserve the failed gate and both source phases; the focused72-case pass is not the complete commit gate.

The owner subsequently approved both peripheral source hashes (`두 파일 승인하고 main 병합 PR 열어줘.`). The refreshed snapshot fingerprint is `4d91bd72165e7fb44c13595d5aecfa61c66a74db4cc32fd3dcd48a09004e53ba`; signed MCP follow-up37a5628 preserves9e31ad0 and passed remote Node22/24 CI in run48712200748. The complete frontend hook restarts on staged tree `c1132f9a3ce6418bb02e5b2fa31aa7bc817eaf3c`; its final result must be recorded separately from the earlier failed gate.

## Publication outcome

Frontend draft PR246 targets main at signed head `b90b6e7494bf122dbd12b081db5ae69d8cb169f8` and preserves the original signed feature commit926ee38. Final staged tree `43eb908376d3060783598160a1a15deb3476e0f3` passed the entire mandatory26-configuration Playwright gate:2034 cases, no skip/flaky/unexpected cases, both PWA runtimes and8 real-backend integration assertions. Remote CI run48733206972 passed all checks, including both default partitions, complete/disjoint coverage and the required aggregate. The first remote run48720002451 remains failed evidence for the trusted-scroll setup gap, corrected in the test helper without changing UI source or weakening contact assertions.

MCP draft PR21 targets main at signed head37a5628; Node22/24 and required CI passed in run48712200748. Both PRs remain draft; no main merge, release, tag or deployment was performed. Service working trees are clean; unrelated root notes and submodule-pointer WIP remain uncommitted. Publication evidence and the rollback bundle live in the persistent `mobile-publication` visualization directory.
