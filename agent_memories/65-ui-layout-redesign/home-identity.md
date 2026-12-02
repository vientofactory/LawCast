# Home identity and feature introduction

## Ownership and behavior

The home route now presents LawCast as a transparent record of National Assembly legislative activity. The hero introduces early detection and preserved changes rather than only describing an evidence collector. A new open, three-step introduction immediately follows the viewport-height hero: pre-notice collection, recorded changes and notification delivery. It links to the existing notices, changes and webhook routes. A separate collection-transparency link supports the record-first identity without asserting complete coverage or guaranteed zero-latency delivery.

The existing GET search, quick keywords, live status labels, conditional AI copy, pinned notice, recent content and destination-labelled recent-notice scroll cue remain intact. The feature link is a native hash anchor with a focusable destination and sticky-header scroll margin; it also works without JavaScript. Component-local semantic-token CSS stacks the introduction below 1024px and uses three open columns above it. Existing decorative/focus-suppressing hero utilities were removed to resolve the changed route's static errors.

## Design gate

The pinned MCP snapshot requires a synchronized update whenever frontend source changes. MCP 0.1.10 updates the home source snapshot only, without checker/policy changes. The frontend consumes the new local tarball and synchronized npm11 lockfile. Only the changed home route's exact-source design allowance is updated; its 20 previous errors are removed, and 11 remaining manual-review findings are documented with browser evidence. No bulk allowance or class-hook generation is used.

## Verification

`frontend/e2e/home-features.spec.ts` covers light/dark at 320/390/820/1440px, 200% text, reduced motion, axe AA, 44px targets, keyboard focus and hash navigation, all three existing destination pages and JavaScript-disabled navigation. The new suite plus existing home/viewport suites passes 39 cases. The unchanged baseline passes 27 cases. Screenshots of the hero and introduction have been visually inspected.

Source, original hashes, the unified diff, guarded independent-copy rollback, commands and literal results are preserved under `/private/tmp/lawcast-home-improvement/`. This work does not commit, release or deploy the frontend. The complete Playwright commit matrix remains required before a later commit; these focused tests do not replace it.

## Research-led landing flow follow-up

### Primary sources consulted

- [NN/g, Homepage Design: 5 Fundamental Principles](https://www.nngroup.com/articles/homepage-design-principles/): clear purpose, representative content, explicit task hierarchy and immediate content access. Applied as design guidance, not a claim that this redesign has measured conversion improvement.
- [GOV.UK, Start using a service](https://design-system.service.gov.uk/patterns/start-using-a-service/): enough context to start, an action-labelled primary entry and standard secondary links. Adapted to a search-first Korean legislative archive; GOV.UK branding is not copied.
- [Linear](https://linear.app/): its current homepage places product content after its value proposition and organizes capabilities around workflow stages. LawCast uses an actual existing recent-notice title/link instead of borrowed visuals, a synthetic bill or ornamental mock UI.
- [Our World in Data](https://ourworldindata.org/): mission, navigable topics/data counts and actual recent content support exploration. LawCast keeps real archive/change counts and synchronization metadata beside its entry point; no invented adoption claims or testimonial logos are added.

### Ownership and changed flow

The existing home-specific rules in `frontend/src/lib/styles/layout.css` own the hero grid, search surface and typography. The viewport-fill ResizeObserver and forced dynamic viewport height are removed: desktop uses a two-column identity/search layout; narrow screens keep the same DOM order in one column. The native GET form, quick-keyword destinations, pinned notice and conditional summary labels are preserved. The example uses the already-loaded first recent notice and adds no API request or new payload fields. A no-query browse link and a closing notification CTA make both first and next actions explicit.

The open three-step feature introduction remains directly below the hero; Korean status labels replace English implementation terms. Existing recent-notice and discussion components remain intact. Home-specific section spacing now has one owner, feature separators help scanning, and optional community content stays visually secondary. The Discord widget's unloaded state no longer reserves 500px: a user-requested expansion creates the fixed-size iframe. The existing web-vitals test now asserts compact-before/expanded-after geometry while retaining no-external-request-before-click, exactly-one-request-after-click and stable width/origin checks. Its changed source and all home test files are included in strict dual-compiler checking.

### Whole-page screenshot review loop

Screenshots include the header, urgent banner, hero, status, capabilities, actual recent records, discussion, closing actions, optional community and footer. Every stage captures 1440px desktop and 390px mobile in both themes. The screenshot fixture scrolls through the page, awaits discussion loading/fonts and returns to the top. Before full-document capture it explicitly renders deferred content instead of capturing `content-visibility` intrinsic placeholders; this capture-only rule does not change runtime CSS or substitute for the native reveal tests.

1. Baseline captures and the unchanged home suites pass 43 cases. The first native full capture exposed skipped-content placeholder gaps; the corrected full-render baseline separately passes four cases.
2. Iteration 1 puts purpose beside actionable search and an actual record example. Whole-page review identifies the 500px empty community placeholder, disproportionately large community heading/primary CTA and duplicated section margins.
3. Iteration 2 collapses the unloaded widget, restores secondary community action styling, adds feature dividers and removes nested section margins. All 44 home cases pass. Whole-page desktop/light and mobile/dark review catches an orphaned final syllable in the community title.
4. The final title becomes the shorter `입법의 변화를 함께 이야기해요`. Final four-state full-page captures and regression results are stored in `/private/tmp/lawcast-landing-research/VERIFICATION.txt`, along with independent-copy rollback, source hashes and all exact commands. No checker rule or policy hook is relaxed; only the changed home route's error-free manual findings are refreshed after browser review. The pinned MCP snapshot/package is 0.1.11.

These changes supersede the viewport-fill invariant from the earlier implementation. The viewport suite now verifies search-first desktop geometry, stacked mobile order, an upper bound on desktop hero height, unclipped controls and native recent-notice navigation rather than requiring empty screen-filling space. No commit or deployment is requested; the full commit matrix remains a separate prerequisite before any later commit.

## Visual hierarchy review follow-up

Full-document review at 1440px and 390px in both themes confirms the identity/search, capabilities, actual records, notification and secondary community hierarchy. One competing signal was removed: the hero pinned notice is suppressed only when the Header's existing shared urgent-notice read displays the same ID. Different IDs remain visible even if titles match. Failed reads and SSR/no-JavaScript retain the pinned notice. No additional API request, CSS or copy change is introduced. The 64-case home and announcement run covers these contracts plus existing responsive, focus and accessibility behavior. The new announcement suite is included in strict dual-compiler checking. MCP 0.1.15 synchronizes the source snapshot without policy changes. Evidence is stored under /private/tmp/lawcast-landing-hierarchy-review/. No commit or deployment is performed.

## Landing spacing follow-up

The home-only spacing owners now distinguish 24px search subgroups, 40/48px stacked search-to-status separation, 64px desktop identity/search columns, 64/80px mobile/desktop section gaps and 56px desktop capability gutters. Feature headings and body/action groups have distinct spacing; semantic colors, type sizes, copy and behavior remain unchanged. Mobile search padding stays at 24px to preserve 320px usable width. The four-column status divider stays centered in its widened gutter; the existing exact-position regression updates from -8px to -16px. No shared list or other route spacing changes.

Iteration one passed the spacing/accessibility checks but exceeded the existing 850px desktop hero cap. Reducing desktop status vertical padding by 8px per side fixed that failure without relaxing the assertion. Final full-page screenshots in both themes and widths confirm reduced density without an oversized hero. The final 66-case home/announcement suite includes two strictly checked spacing regressions. MCP 0.1.16 synchronizes the exact source; no checker or policy changes. Evidence and independent-copy rollback live at /private/tmp/lawcast-landing-spacing/. No commit or deployment is requested.

## Information hierarchy and recorded-change example

The home search no longer repeats the first recent notice. Archive/comparable-change counts remain the two primary facts; synchronization time, keyword update time and review mode retain their exact labels/values in a native keyboard/no-JavaScript details disclosure. Feature content owns the concise record principle and transparency link instead of a separate closing section. The main closing CTA remains notifications; optional community copy is shorter and its opt-in iframe contract remains intact.

HomeChangeExample reuses RealtimeRead, freshFetch, LoadFailureState, revision labels/value formatting and the existing bounded inline-diff implementation. It performs one limit-one comparable-updated list read and, if present, one exact timeline read with beforeHeight = eventHeight + 1. Both are client-side and cancel on unmount; home SSR/search do not wait for them. Existing visible-document refresh/cooldown semantics apply at60 seconds. The API browser mock seam adds the existing recent-change fixture for this newly used browser request; production still uses the real API. No backend/API contract changes. Exact event ID/height/notice matching prevents combining concurrent versions. Missing data stays empty; errors retain shared retry/cooldown behavior inside a positioned local wrapper, so a429 overlay never covers search.

Whole-page iteration exposed a long unchanged prefix hiding the actual edit. Excerpts now center the first real change, retain24 code points of surrounding context, and cap changed content at72 code points. Original diff kinds survive cropping: re-diffing independent windows falsely marks their cut boundaries as deletions. Dedicated insertion-only and long-prefix regressions protect this. Svelte escapes upstream text; no raw HTML is added. Full comparison remains a native link to the exact adjacent revisions.

All four final full-page light/dark desktop/mobile captures are reviewed under /private/tmp/lawcast-landing-refinement/complete-browser/. The77-case focused suite covers layout/accessibility plus success, empty, mismatch,500/retry,429 cooldown, delayed navigation, long escaped text and no-JavaScript access. MCP0.1.17 synchronizes the new component and exact source; only home/component manual allowances change. No commit or deployment; full commit matrix remains required before any future commit.
