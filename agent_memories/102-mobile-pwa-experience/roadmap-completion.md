# Mobile roadmap completion

## Implementation ownership

- Header retains route-owned bottom navigation. Re-tapping the active notices tab reveals the existing filter form without changing its URL or raising the keyboard. More retains its original close action and gains a bottom 48px close target. Native CloseWatcher is optional and follows the existing modal outro/focus cleanup; Escape and explicit closing remain available.
- The notices route resets only dialog-owned draft controls. Apply submits; Cancel restores FilterDialog's opening snapshot. The keyword and URL remain unchanged until Apply. WebKit's segmented date editor needs both native date and serialized-value clearing; do not bypass native form validation to hide this regression.
- A layout-scoped Svelte context exposes reader snippets inside the existing app navigation rather than stacking another fixed bar. The original-text comparison explicitly owns comparison tools, preventing unrelated fields from overwriting its controls. Existing sharing, change scrolling and list-return handlers remain the owners. Reader controls are opt-in on installed phones; desktop and ordinary browser navigation retain their behavior.
- Saved originals remain explicit Cache Storage records with the existing whitelist and size validation. Different displayed content enables an explicit "현재 보는 원문으로 갱신" action, including historical views. Read failures disable writes until retry; failed writes retain the old record. No polling, automatic overwrite or private-content caching was added.
- A shared platform predicate recognizes iPhone/iPad, including desktop-mode iPad. Installation copy is reused in the offer and persistent inline push guidance. Home-screen-required, unsupported, denied and configuration-failure states remain distinct. Notification permission still requires an explicit action.
- Low-priority consent/install/update prompts defer while an editor or modal is active. Choices and state remain intact; offline/error status stays available. Cookie settings gains a 48px target.

## Handheld test environment

- Tests use touch-enabled contexts, 360x740/430x932 phones, DPR3, left/right offset taps, enlarged root text, both themes, reduced motion, rotation and explicit visual-viewport keyboard shrink/recovery. A nine-point inset contact model checks target ownership against overlays/neighbors; common controls must measure at least48px. This is a deterministic layout/contact model, not a human-reach study.
- Chromium scrolling uses trusted CDP touch start/move/end events. Firefox/WebKit scrolling is explicitly labeled deterministic layout modeling, with real touchscreen taps. Native CloseWatcher.requestClose is not hardware Back validation. Root-text scaling is not OS font scaling, and viewport shrink is not a real OS keyboard.
- WebKit private browser contexts retain cache names but purge manually inserted Cache Storage entries on reload, reproduced on robots.txt without application code. Disk-backed persistent profiles retain the same bytes across reload. Save/refresh/failure tests therefore use fresh persistent profiles in every engine, real Cache Storage and cleanup, not a fake cache or removed persistence assertion.
- WebKit's automatic scrollIntoViewIfNeeded did not materialize a deferred list row before its geometry was captured. The return-position task explicitly places the row, requires full viewport visibility and actual hit ownership, then captures the same strict3px return assertion. A separate trusted/model scroll precedes that fixture placement.
- Recovered runs and new traces remain in `/Users/doyeonkim/.codex/visualizations/2026/12/10/01a25e6a-dde8-7b11-ae69-f4574e20c3e7/mobile-roadmap-verification`. The first Chromium cache-read fault test reloaded before saving finished; it now waits for the real saved timestamp. Temporary enlargement is removed through its returned style handle, not a text selector that ignores STYLE elements.

## Review and release boundary

The owner separately approved exact-source dynamic/custom-layout findings and the MCP snapshot refresh in this chat on2026-12-10, then explicitly approved FilterDialog's existing candidate. Allowances must match those reviewed hashes/findings. Later source changes require renewed approval; generated snapshots alone are not approval.

Frontend and MCP work stay on `codex/mobile-roadmap-completion` and `codex/mobile-roadmap-design`. Existing user changes are preserved. This task does not publish, merge or deploy. Exact commands, logs, artifact hashes and independent-copy rollback evidence belong to `/Users/doyeonkim/.codex/visualizations/2026/12/10/01a25e6a-dde8-7b11-ae69-f4574e20c3e7/mobile-roadmap-verification/VERIFICATION.txt`.

## Enlarged-menu correction and pending review

Full-page inspection exposed that200% text could place the lower close action below the first menu viewport. The existing opaque neutral close button now uses native sticky positioning at the bottom of the bounded menu. The contact tests no longer scroll that button into view before testing it. Chromium38 and Firefox/WebKit34 selected cases passed with this stronger first-view requirement.

The latest Header SHA256 is `26df06933a6b1c7343f74c9d937e819ad1d47a9e84b9fdbae7dad2fe71db3fea` (static errors0, reviews14). Its renewed owner approval is pending as of this entry; do not transfer the earlier hash allowance automatically. The notices route's preceding approved SHA256 was `e29cdc17393e12ecc13d4aa670234a0d9f1e1249262f014e05426deaa5a41017`.

The complete browser runner is executing independently while that approval is pending. A browser-matrix pass is not a design/commit-gate pass. The prior full-command attempts were interrupted to repair the unused children wrapper, make the push layout fixture use a real service-worker registration, and correct the enlarged close action. Preserve their reports; their earlier772-case default success predates the last Header change.


## Search draft regression

The complete browser run passed the current Header's772 default cases and16 template cases, then correctly rejected the new prompt-priority case: opening the filter dialog cleared an unsubmitted search keyword. Additional assertions located the loss before Escape, not during cancellation. An overridable Svelte derived `searchDraft`, bound to the input, now separates the editable value from URL-owned `searchQuery`; applied filter chips/SEO/search requests retain their original owner. All15 analytics/prompt cases passed after the fix. The same preservation/apply assertions now run in each left/right phone/text-scale case across all three engines.

The latest notices source SHA256 is `5bef66e9d16a17ba3cf7c863dbcb9d93a5ba0128c6b94439502e57bcd72b8a4b` (static errors0, reviews35). Both this new hash and the sticky Header hash above await renewed owner approval. Suite-level reports are retained under the persistent evidence directory. Earlier interrupted matrices are not a complete commit-gate pass.


## Evidence recovery and final comparison regression

The execution environment reset removed temporary evidence. The persistent evidence directory above now owns all deliverables. Baseline reconstruction matched all14 originally recorded frontend SHA256 values; other originals were recovered from their original Git blobs, with task-only note appendices removed. Preserve the initial user WIP rather than resetting to HEAD. The final bundle covers36 files (27 originals,9 new paths).

The theme-state configuration then reproduced16 WebKit-touch failures: the new iOS manual installation offer painted over comparison summaries and record/select controls, including landscape and200% text. The shared optional-prompt deferral selector now also recognizes the active revision-comparison workspace. It retains prompt choices and critical offline status rather than dismissing prompts or weakening focus/hit assertions. The analytics prompt regression explicitly checks this state; the complete theme configuration and mobile matrix are rerun. This CSS change does not change the two pending Svelte hashes, and is included in the independent-copy rollback manifest.

The preceding open-layout assertions were repaired to preserve desktop fading while requiring opaque mobile Y movement and closing interaction locks. PWA update tests now require hidden-but-retained offers during editing, visibility after blur, and intact drafts after canceled refresh; both full runtimes passed64 cases before the final shared deferral extension. Failed runs are retained separately. Current final results and source-state distinctions are recorded in `VERIFICATION.txt`, not inferred from historical passes.


## Final observed local results

After the last shared CSS edit, the complete related configurations passed sequentially: analytics15, theme-states136, mobile-pwa106, web-vitals62, backend-contract8 and actual real-backend integration8 (335 cases, all exit0). Static/type/vendor checks, read-only ESLint and agent guidelines passed; modified Node unit100 passed. The integration target was `https://lawcast-backend.viento.me/api`. Auxiliary proxy AbortError/502 messages remain in the integration log; the8 passing assertions are not a blanket assertion that every backend endpoint is healthy.

Other configuration reports are retained with their source phase explicitly marked; they predate the final comparison-prompt CSS extension and are not a final aggregate commit gate. Design snapshot checking still exits2 as stale, pending the two exact-source owner approvals above. No commit/publication was attempted.

The final independent rollback restored27 original hashes and removed9 new files across36 manifest entries; the original unit suite passed99 cases, while all36 real workspace after-hashes remain modified. `MODIFIED_FILE.tar.gz`, `DIFF_FILE.patch`, `VERIFICATION.txt` and executable `ROLLBACK.sh` live in the persistent evidence directory. Screenshot provenance includes the final WebKit-touch enlarged-reading focus capture. Physical hardware validation remains separate from the explicit Playwright models.
