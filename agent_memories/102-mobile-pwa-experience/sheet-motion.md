# Bottom-sheet motion follow-up

## Behavior and ownership

The 2026-12-10 follow-up on frontend branch `codex/mobile-sheet-motion` changes
only motion and its regressions. Preserve all preceding uncommitted mobile UI,
header-divider, iOS installation and saved-notice changes.

`frontend/src/lib/utils/modal-motion.ts` owns the new full-height sheet motion.
The native mobile filter uses opaque, unscaled translateY100%-to-rest movement
with320ms eased entry and240ms exit. It continues from the rendered transform
when interrupted. Centered native dialogs keep their original200/150ms motion.
The header uses a reversible320ms Svelte transition only when its actual overlay
is bottom aligned; ordinary browser top menus retain180ms/-16px fading movement.
The backdrop fades separately. Reduced motion skips displacement, and existing
focus isolation/scroll locking remain through the actual outro lifetime.

## Browser and fixture pitfalls

- Read placement after DOM insertion with Svelte's deferred transition config.
  Chromium canonicalized authored `justify-content:flex-end` to `flow-end` in
  this runtime. Recognize `flex-end`, `end` and `flow-end`, not one literal.
- Svelte uses zero-duration scheduling animations before its real keyframes.
  Pausing every Element.animate call freezes that lifecycle. Motion snapshots
  pause only nonzero panel animations and wait for the actual transform frames.
- Wait for app-shell hydration before triggering an intentionally frozen modal;
  a pre-hydration click can otherwise produce a false missing-animation failure.

## Final proof and boundaries

Final Chromium mobile21 and Firefox/WebKit72 cases pass with no failed/skipped
cases. All three40-case responsive audits pass (120 total). The unit suite passes98
cases including five new native/navigation-motion contracts; strict Svelte,
native/dual-test TypeScript and agent guidelines pass. Actual viewport screenshots
capture entry/exit frames, and browser tests preserve interruption continuity,
opaque scale1 content, reduced motion, focus restoration and body locking.

The independent rollback restores four original hashes and removes the new
motion test, preserving all earlier UI work. Its original unit suite passes93
cases. The runner excludes .env-prefixed files; the rollback copy needed the
tracked placeholder `.env.example`, not any real developer secret file.

Artifacts, exact commands, original/candidate hashes and retained failed-run
records are in `/private/tmp/lawcast-sheet-motion/VERIFICATION.txt`. The project
CLI still reports the pre-existing stale bundled design snapshot. No trusted
allowance, full commit-gate, physical-device, publication or deployment approval
is claimed. The preceding task's production worker suites are not rerun for this
motion-only follow-up.
