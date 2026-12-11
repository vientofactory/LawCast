# Mobile thumb UI follow-up

## Scope and preserved work

The 2026-12-10 request implements the first touch-layout/PWA improvement batch
on frontend branch `codex/mobile-thumb-usability`. It preserves the previously
uncommitted header-divider fix and `e2e/api-consumers.spec.ts` additions. Those
prior edits are not included in this task's reverse patch.

Existing route definitions, bottom-tab destinations, explicit manual offline
storage, list-return context and update-without-forced-reload contracts remain.
No dependency, release version, remote PR or deployment changes are introduced.

## Implementation ownership

- `frontend/src/lib/components/Header.svelte`: installed-phone more navigation
  opens against the bottom visual viewport. Ordinary browser navigation keeps
  its top placement. Menu links, buttons and shared close-button descendants
  have actual 48px minimum targets. Removing the rounded utility allows the
  installed sheet to own its top corners without an important override.
- `frontend/src/lib/components/FilterDialog.svelte`: the existing native dialog
  owns a bounded scrollable content area and a separate optional actions
  snippet. `frontend/src/routes/notices/+page.svelte` supplies the existing
  apply/cancel controls through that snippet; no parallel modal is introduced.
- `frontend/src/lib/styles/layout.css`: phone filters align to the visual
  viewport bottom. Footer actions remain outside the scrolling region. They
  wrap as complete horizontal labels rather than splitting Korean labels into
  single-character columns at 320px/200% root text. Safe areas remain owned by
  the existing shell. Cookie settings move above installed navigation and do
  not paint over the open menu.
- `frontend/src/lib/utils/app-viewport.ts`: input focus is only a keyboard
  fallback when VisualViewport is absent. With VisualViewport available,
  restored geometry reveals the navigation even when focus stays in the input.
- `frontend/src/lib/components/PwaInstallPrompt.svelte`: iPhone/iPad manual
  home-screen installation guidance reuses the existing offer, dismissal,
  disclosure and installed-mode lifecycle. Touch-capable desktop-mode iPads
  are covered. The instructions explain subsequent notification setup without
  claiming that an install or permission has already succeeded.

## Reproduced problems and regression contracts

1. Baseline more-menu geometry ended 357px above the viewport bottom. Two
   light/dark cases failed before the layout change.
2. A touch-capable context retained input focus after the synthetic keyboard
   closed; baseline navigation remained hidden. The dedicated regression failed.
3. Real browser screenshots exposed vertically fragmented footer labels at
   200% text. The footer now preserves no-wrap labels and wraps whole buttons.
4. WebKit does not necessarily focus a pointer invoker before native
   `showModal()`. Eight new close/return-focus assertions failed. The owning
   filter trigger now explicitly focuses itself with `preventScroll` before
   opening, preserving the native dialog's return destination. Assertions were
   retained rather than removed or replaced with visibility-only checks.
5. The old non-Samsung UA regression assumed no installation offer on iPhone.
   It now explicitly checks absence of Samsung guidance and presence of iOS
   guidance; desktop/Android non-Samsung cases retain the no-offer assertion.

`frontend/e2e/mobile-pwa.spec.ts` adds genuine browser touch input, 320/390px,
light/dark and normal/200% text sheet cases, target geometry, stable visible
footer/hit testing and focus restoration. Its viewport injection models browser
geometry, not an actual OS keyboard. Production worker/offline behavior stays
in the separate Node/Cloudflare PWA suites; service workers are blocked only in
the UI-layout suite to avoid activation/navigation races during its40-case
reload audits. Strict compiler inclusion and existing suite discovery remain.

`frontend/e2e/pwa.spec.ts` adds iPhone, desktop-mode iPad, dismissal/reload and
installed-context checks. UA emulation is not physical-device installation proof.

## Evidence and remaining publication boundary

Evidence is retained under `/private/tmp/lawcast-thumb-ux`; selected final-source
PNG captures are copied into this chat's `mobile-thumb` visualization directory.
The rollback script preflights all eight modified hashes before restoring any
file. Its independent checkout preserves the earlier header fix and passes the
four original focused mobile regressions after restoration. Workspace source
remains modified.

The project design CLI still exits2 for the already-stale bundled snapshot.
Complete Svelte reviews report zero errors and require manual runtime review;
this is not a trusted snapshot/allowance approval. Do not regenerate trusted
allowances or claim full commit-gate approval from focused results. Physical OS
installation, native keyboards and the complete staged `test:e2e:all` gate remain
separate from this local verification request. No commit or deployment occurred.

## Final local results

Final Chromium mobile/list104, Firefox/WebKit64, Node PWA64 and native
Cloudflare PWA64 all pass:296 browser cases with0 failures/skips. Each of the
three installed-app routes passes all40 fixed responsive cases (120 total).
The pure suite passes93 cases; Svelte/native/dual-test compiler checks and
agent guidelines pass. The independent rollback passes4 original browser cases
and restores all8 original hashes. Every packaged candidate hash still matches
the modified workspace; final artifacts are reopened and tar contents verified.
Commands, literal results, hashes, failed-run evidence and remaining design/OS
validation boundaries are recorded in `/private/tmp/lawcast-thumb-ux/VERIFICATION.txt`.
No commit, publication or deployment occurred.
