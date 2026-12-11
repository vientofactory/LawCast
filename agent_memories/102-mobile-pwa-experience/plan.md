# Mobile PWA experience

## Publication boundary

Navigation density is isolated in frontend commit `e7172f0` and draft PR235.
Its tracked commit hook passed24 suites/1582 browser cases, including real
backend integration, both PWA runtimes and cross-engine theme checks. The MCP
support is draft PR11, version0.3.12, commit `f0247e6`. Neither PR was merged.

## Ordered acceptance

1. Restore list reading context. Reuse URL-owned filters and SvelteKit history
   restoration; remove the root layout's unconditional popstate-to-top override.
   Keep bounded, tab-local scroll metadata only for the explicit detail-to-list
   link, including reload. Preserve native modified clicks and storage-denied
   fallback. Do not cache server results or invent another router.
2. Handle safe areas and virtual keyboards with browser viewport APIs. Keep
   desktop and browser navigation intact, respect text scaling and pinch zoom,
   and avoid duplicate viewport ownership in notifications.
3. Add installed-mobile bottom navigation by reusing Header's route definitions,
   active state and existing more-menu focus trap. Keep it absent in ordinary
   browser/desktop layouts and reserve space for content and notifications.
4. Store only explicitly selected public bill title/original text on the device.
   The owner chose manual selection on2026-12-07. Show save time, removal and the
   canonical online source; exclude discussions, authors and queued submissions.
   Reuse the existing cached offline document rather than caching arbitrary SSR
   pages, challenges, authenticated responses or API traffic. Never auto-reload
   an active editor for an app update.

## Invariants and evidence

The source remains on `codex/mobile-pwa-experience`, separate from the published
navigation branch. Follow-up commits require new exact-source design review and
all normal commit gates. Preserve the unrelated root reCAPTCHA notes/pointer work.
Local baseline/candidate/rollback evidence is kept under
`/private/tmp/lawcast-mobile-ux`; it is not production verification.

## Implementation and cross-engine diagnosis

- SvelteKit 3 navigation snapshots own independent history entries, including
  repeated visits to the identical list URL. The bounded session metadata is
  only a fallback for opening a new detail entry. Detail history state persists
  the originating position across reloads and revision navigation.
- Capture the outgoing list position in `beforeNavigate`, before its loading
  track appears. Firefox native scroll anchoring adds 16px when that track
  enters the layout; capturing later records the loading state, not the user's
  reading position. Keep exact coordinate regressions rather than weakening them.
- Restore the initial scroll before waiting for the header transition. That
  scroll activates compact density; measuring before it leaves a 41px shift
  after the header settles. Restore exact scroll for browser history and the
  saved record's viewport anchor for explicit return links.
- Manual saves use Cache Storage `lawcast-saved-notices-v1`, not the worker's
  static-cache namespace. Whitelist only number/title/content/revision/time,
  reject invalid/oversized records and retain existing storage on quota failure.
  Offline HTML inserts text with `textContent`; it never caches API/private
  responses or queues writes. Static cache v10 delivers the updated reader and
  deliberately preserves the manual-save cache during worker activation.
- Shared viewport metadata owns installed mode, keyboard state, visual-viewport
  height/offset and system insets. Header reuses route definitions and modal
  focus management for installed-mobile navigation. Its ResizeObserver reserves
  the actual bar height, including 200% text. Ordinary browser/desktop navigation
  remains unchanged.
- Fresh-source static review used an independent MCP copy with snapshot refresh
  only; no trusted review allowance was changed. Eight complete Svelte sources
  reported zero errors. The installed package's stale snapshot still requires
  explicit exact-source review/package refresh before follow-up publication.

## Approved publication follow-up

The owner explicitly approved all eight changed/new Svelte sources and the MCP
snapshot/package refresh on2026-12-07. Six dynamic/custom-layout sources require
exact hash allowances; the two new controls pass without allowances. The frontend
version is4.1.0, with MCP0.3.13 pinned by vendored tarball and lockfile. MCP signed
commit `912fc538bd2d0a735ef8678a51fceecd8d1cfce7` is pushed in draft PR12;
its73 tests, typecheck, format and approved primary fingerprint were verified.

Focused final source checks passed: Chromium34 cases (including160 responsive
combinations), Firefox/WebKit46 cases, production Node PWA54 and Cloudflare PWA54,
77 pure unit tests, strict dual-compiler checking, lint and agent guidelines. The
installed design gate passes after the approved package refresh. Independent-copy
rollback verifies36 changed files across frontend/MCP and restores the baseline
frontend utility suite (5 pass versus6 on the modified source). Detailed evidence
is under `/private/tmp/lawcast-mobile-ux` and `docs/mobile-pwa-review.md`.

The tracked pre-commit hook is running the entire25-suite frontend matrix against
the exact staged source, with actual backend target
`https://lawcast-backend.viento.me/api`. Its result must be recorded separately;
focused passes do not authorize bypassing or replacing that gate. Physical-device
installation/keyboard checks remain unrun. No merge/release/deployment is requested.

The first full commit gate rejected six default-suite tests (706/712 passed):
old unscoped `aria-controls` selectors matched both the header toggle and the
hidden installed-app more button. No commit was created. The tests now scope to
the owning header; all prior visibility/navigation/focus/text-wrap assertions
remain, and ordinary-browser checks explicitly require installed navigation to
stay hidden. The corrected navigation/responsive subset passed19 cases; the
changed navigation spec also joins strict dual-compiler checking. The entire
25-suite commit hook was restarted, not resumed or filtered. Failure evidence is
retained in `FRONTEND_COMMIT_FIRST.log` and `gate-first/`.

The second full run passed all712 default cases and preceding dedicated suites,
then rejected one WebKit history-context test (45/46 mobile-PWA cases). Its URL
expectation ran before the restored document had painted, so a second traversal
could race that restoration. The test now requires the list region and settled
header before traversing again; final independent-entry assertions stay intact.
It passed20 consecutive WebKit runs without retries. The entire hook is restarted
for a third run, with `FRONTEND_COMMIT_SECOND.log` and `gate-second/` retained.
No production/Svelte source changed in either gate-repair iteration.

## Latest stopping state

The third tracked hook exited1:701 of712 default cases passed and11 failed over
2.0 hours (font settlement, responsive geometry, revision loading/viewport,
status/webhook runtime checks, theme feedback and screenshot interaction). Later
suites did not run in that attempt. The final multi-test failure is unresolved;
do not label focused passes or previous partial suites as a complete gate pass.
The user interrupted the session afterward; no new full-gate attempt was started.

Frontend remains fully staged, uncommitted on `codex/mobile-pwa-experience`, HEAD
`e7172f0`; no follow-up frontend push/PR exists. MCP0.3.13 is signed/pushed as
`912fc53` in draft PR12. The last focused cross-engine rerun passed46 cases and
the WebKit readiness regression passed20 consecutive runs. Final source artifacts
were reopened and checked against all38 modified hashes; independent rollback
restores38 baseline hashes and the original5-test utility suite. See
`/private/tmp/lawcast-mobile-ux/VERIFICATION.txt` and `FRONTEND_COMMIT_THIRD.log`.
Root notes and unrelated reCAPTCHA work remain uncommitted and preserved.


## Resume: sleep diagnosis

On resume, macOS power logs established clamshell sleep at15:41:15 on2026-12-07
and repeated maintenance sleep/wake cycles throughout the third run. The font
regression started at15:41:02 and took608 seconds; several30-second tests took
10–18 minutes. All11 failed cases passed unchanged in42.9 seconds with temporary
`caffeinate -di`; no product source, assertion, timeout, retry or discovery changed.
The fourth complete tracked-hook attempt runs under that temporary guard; the
owner was asked to keep the lid open. Power settings are not persisted. Evidence:
`SLEEP_EVIDENCE.log`, `SLEEP_RECHECK.log`, `SLEEP_GUARD.log` and
`FRONTEND_COMMIT_FOURTH.log` under the existing temporary evidence directory.


The fourth full attempt passed the default712 cases and all dedicated suites
through production Node PWA54, including mobile-PWA46. Clamshell sleep recurred
at21:20:23 during Cloudflare PWA, followed by maintenance wakes until21:40:22.
Four30-second PWA cases took153/60/379/604 seconds and timed out;50 passed.
No frontend commit was created. The user was asked to confirm a roughly40-minute
lid-open window before another full rerun. `caffeinate -di` prevents idle sleep,
not lid-triggered sleep. Preserve all assertions/timeouts and restart the whole
gate after confirmation, not just Cloudflare. Source remains staged and unchanged.
Evidence: `SLEEP_FOURTH.log`, `GATE_FOURTH_SUMMARY.json`, `gate-fourth/` and
`FRONTEND_COMMIT_FOURTH.log`. No signing/push/merge/deployment occurred for frontend.


## Isolated verification checkout

On2026-12-08, the fifth run's Vite process still had `DIFFCHAIN_UI_MOCK=1` and
fixture API4327, but `.svelte-kit/generated/dev/env/private/server.js` had been
regenerated at07:47:37 with the mock flag empty; its config usedlocalhost3001.
Both fixture and Vite processes remained alive. Source/index had no unstaged
changes. The generator caller is unidentified; the generated imports disagreed
with the running process. Continuous follow-on failures were stopped by SIGINT
to that run's Playwright process; no commit was created. Preserve
`GENERATED_ENV_COLLISION.txt`, `FRONTEND_COMMIT_FIFTH.log` and `gate-fifth/`.

An isolated frontend Git worktree was created under
`/Users/doyeonkim/.codex/worktrees/mobile-pwa-verify/lawcast-frontend` on
`codex/mobile-pwa-verification`, linked to this chat. Installed dependencies were
cloned rather than shared; SvelteKit generated outputs are independent. Its
staged tree exactly equals the original feature candidate
`57055d75f6e289520fcac9e62c5be5bb5e324cc2`. Product code, tests and gate rules remain
unchanged. A four-route responsive preflight precedes the entire tracked hook.
After a successful signed commit, move the original feature branch to the exact
same verified commit only if its source/index still match the validated tree;
never discard unrelated edits or bypass the hook. Push the original feature
branch, not the temporary verification branch. Evidence: `ISOLATION_CHECK.log`
and `FRONTEND_COMMIT_SIXTH.log`.

The isolated sixth attempt passed default712 and prior dedicated suites, then
one Firefox revision-context test failed before the expected `?rev=` URL (45/46
cross-engine cases). Twenty unchanged traced repeats passed, but trace evidence
shows its revision click while the disclosure is still `opening`, with viewport
scroll1053 ->1039 ->1034 during the action. The test now waits for that specific
disclosure to settle, scrolls its link into view, settles shared header geometry,
then clicks once. Revision URL/comparison/reload-context assertions are unchanged;
no product source, timeout, retry or discovery was altered. Both original and
isolated candidates receive the same test/doc correction and will be tree-matched
again. Evidence: `REVISION_CLICK_GEOMETRY.json`, `FIREFOX_REVISION_TRACE.log`,
`REVISION_READY.log`, `CROSS_ISOLATED_FINAL.log`, `gate-sixth/`.


The seventh run passed default712 and reached Cloudflare framework, where one
comparison-return case saw a transient16px difference (34/35 passed). Diagnostic
repeats kept both3px assertions and narrowed this to pre-paint toolbar geometry:
status width358 ->332 and height20 ->40; the action moved400.453125 ->416.453125
while scroll stayed2482. After two animation frames, width returned358 and the
action returned exactly400.453125 at unchanged scroll. No product/source CSS fix
is needed for the painted state. Temporary instrumentation is removed; the test
now waits two frames after focus restoration before the same two3px assertions.
The delayed-font injection, focus check and exact coordinates remain unchanged.
Evidence: `COMPARISON_GEOMETRY_EVIDENCE.json`, `COMPARISON_PAINT.log`,
`COMPARISON_PAINTED_VERIFIED.log`, `FRAMEWORK_VERIFIED.log` and the retained seventh
log. The candidate gains one changed test file, bringing the final bundle to39
files after repackaging. All Svelte/MCP source hashes remain unchanged.

A fixed two-frame test wait did not deterministically materialize deferred styles
(11/20 failed), although diagnostic layout reads followed by paint returned exact
coordinates. The final test therefore auto-waits on the unchanged two3px
assertions using Playwright's normal assertion waiting; it does not retry any
click/navigation or raise the overall30-second test timeout. Both delayed-font
and focused-action checks remain. This candidate passed20 consecutive Cloudflare
repeats (23.7s), then the complete35-case Cloudflare framework suite (1.4m).
Temporary geometry instrumentation is fully removed. The original and isolated
staged trees match `4d5d8bb4506a89a8c23f55dbdb5c7af601b1d78a`; the eighth complete
tracked-hook gate is running against it. The39-file archive/reverse patch were
regenerated and independently rolled back to all39 baseline hashes, with the
original5-test utility suite passing. Source Svelte/MCP hashes are unchanged.


## Completed local gate and publication (2026-12-08)

The eighth full tracked-hook run passed all25 suites and1649 discovered cases,
with0 skipped/unexpected/flaky/retried tests; every JSON test has exactly one
successful result. Actual backend integration8 and separate backend-contract8
are distinguished. Node and Cloudflare PWA each54, cross-engine mobile46 and
open-layout157 all passed. `MATRIX_FINAL.json` and `gate-final/` contain the
independently checked aggregate and25 fresh reports. Source tree:
`4d5d8bb4506a89a8c23f55dbdb5c7af601b1d78a`.

Signed frontend commit `0f3642791a8bd8b1079301e6685dd32c11e22be2` was created in the
isolated feature worktree. After exact original source/index/tree guards passed,
the original `codex/mobile-pwa-experience` branch was moved with `reset --soft` to
that same commit, preserving every file. It is pushed, remote SHA matched, local
primary/subkey signatures verified and GitHub reports verified=true/reason=valid.
Both authored commits in origin/main..HEAD were individually verified against the
approved primary. Original and isolated frontend worktrees and MCP worktree are
clean. Frontend draft PR236 and MCP draft PR12 are linked to this chat; both
submitted title/body files and saved remote readbacks pass publication validation.
MCP PR12 now cross-links the final frontend proof. Prerequisite PR235 remains an
open draft; nothing was merged, released or deployed. Root WIP is preserved.

Remote PR236 CI is being watched separately; its final result must be appended
rather than inferred from the local gate. All four final artifacts were reopened,
and39 candidate hashes plus archive contents matched the committed source. The
independent reverse patch restored39 baseline hashes and original utility5-pass
behavior. Physical OS install/hardware keyboard checks remain unrun.


## Final completion

Remote frontend run47962682109 at exact SHA0f364279 completed successfully; all29
reported frontend checks (including the required aggregate and GitGuardian) and
all4 MCP checks are SUCCESS. Frontend PR236's verification section was updated
with that run and validated locally and after remote readback again. MCP PR12's
saved final body also passes. Local25 suites/1649 cases, strict source checks,
signatures, remote SHA,39-file archive and independent rollback hashes are all
verified; every claimed artifact was reopened. The final verification record is
`/private/tmp/lawcast-mobile-ux/VERIFICATION.txt`. No further work remains for the
requested implementation/validation/feature-branch publication. Review/merge,
release/deploy and physical OS/hardware-keyboard testing are separate, unrequested
steps. Preserve all failed-run evidence and unrelated root WIP.

## Thumb-layout follow-up (2026-12-10)

See [thumb UI verification](thumb-ui-verification.md) for the new installed-phone
bottom sheets, bounded filter footer, touch targets, VisualViewport keyboard
recovery, iOS installation guidance and source-preserving rollback. This local
follow-up is not the previously published mobile-PWA release or a new deployment.

The subsequent [bottom-sheet motion follow-up](sheet-motion.md) records the
opaque full-height enter/exit motion, CSSOM alignment normalization, interruption
proof and exact-source local regression/rollback evidence.

The [AOSP-informed refinement](aosp-motion-refinement.md) separates framework
resources from Material window animations and records the shared250/200ms,
direction-specific easing adaptation and native/Svelte midpoint regression proof.

## Remaining roadmap implementation (2026-12-10)

The [roadmap completion record](roadmap-completion.md) tracks sequential implementation,
realistic touch/profile fixtures, cross-engine diagnoses, exact-source design approval
and the current verification/release boundary. Final evidence remains separate from
historical passes above.

## Ordinary-mobile floating navigation follow-up (2026-12-11)

See [floating mobile navigation](floating-menu.md) for the shared bottom-menu extension, source-preserving rollback, strict contact/keyboard fixtures and exact-source verification boundary.
