# AOSP-informed sheet motion refinement

## Public references and limits

This 2026-12-10 follow-up uses pinned public sources, not an assumption that all
Android transitions share one animation. Android16 `android-16.0.0_r1` was checked
against the Android15 resources previously fetched during research.

- [AOSP16 dialog entry](https://android.googlesource.com/platform/frameworks/base/+/android-16.0.0_r1/core/res/res/anim/dialog_enter.xml)
  scales0.9 to1 around the center using decelerate-quint, alongside a separately
  timed alpha channel. [Dialog exit](https://android.googlesource.com/platform/frameworks/base/+/android-16.0.0_r1/core/res/res/anim/dialog_exit.xml)
  reverses scale/alpha. The owning [config](https://android.googlesource.com/platform/frameworks/base/+/android-16.0.0_r1/core/res/res/values/config.xml)
  resolves activity-default duration to220ms and activity-short to150ms.
- [AOSP linear-out-slow-in](https://android.googlesource.com/platform/frameworks/base/+/android-16.0.0_r1/core/res/res/interpolator/linear_out_slow_in.xml)
  defines cubic control points `(0,0,0.2,1)`.
  [Fast-out-linear-in](https://android.googlesource.com/platform/frameworks/base/+/android-16.0.0_r1/core/res/res/interpolator/fast_out_linear_in.xml)
  defines `(0.4,0,1,1)`. These resource files are byte-identical across the fetched
  Android15/16 release tags.
- [AOSP15 activity entry](https://android.googlesource.com/platform/frameworks/base/+/android-15.0.0_r1/core/res/res/anim/activity_open_enter.xml)
  instead combines96dp horizontal translation lasting450ms with a separately
  delayed83ms alpha animation. That resource is evidence of role-specific motion,
  not a bottom-sheet recipe or a complete modern WindowManager execution trace.
- [Material Components1.12.0 bottom-sheet window entry](https://github.com/material-components/material-components-android/blob/1.12.0/lib/java/com/google/android/material/bottomsheet/res/anim/mtrl_bottom_sheet_slide_in.xml)
  specifies250ms, accelerate-decelerate,20% parent translation and alpha0 to1.
  [Exit](https://github.com/material-components/material-components-android/blob/1.12.0/lib/java/com/google/android/material/bottomsheet/res/anim/mtrl_bottom_sheet_slide_out.xml)
  specifies200ms, acceleration,20% parent translation and alpha1 to0. This is a
  separately versioned library's window-animation resource, not an AOSP framework
  default, universal Material3 behavior, drag-settling implementation or an OEM
  animation guarantee.

## Adaptation, not literal replication

Keep the existing full-height, opaque bottom sheets: copying center-dialog scale
or the library's partial-distance alpha animation would contradict the previous
readability and geometric-preservation decisions. Instead, adopt250/200ms as an
application timing choice informed by the window resources, and use the two AOSP
path-interpolator curves for direction-specific motion. This intentionally
combines reference principles rather than claiming to reproduce a stock Android
component exactly. Desktop centered modals and ordinary-browser top menus remain.

The prior filter entered with a different CSS curve at320ms and exited at240ms;
the Svelte menu used quint-out at320ms in both directions. The new deferred menu
config uses Svelte's actual in/out direction:250ms entry,200ms exit. Its custom
numeric easing and native WAAPI CSS easing derive from the same control-point
constants. A20-step monotonic x-axis inversion is performed when Svelte builds
keyframes, not by reading layout on every animation frame. No dependency or OS
user-agent branch is introduced. The filter backdrop timing follows250/200ms;
the existing independent menu backdrop fade remains.

## Regression proof

The new reference contract fails on the saved previous source: four modal unit
cases pass and two fail (old320ms direction reuse and the new250ms requirement).
The modified full unit suite passes99 cases. Browser tests compare actual native
and Svelte midpoint displacement: entry progress is approximately0.839245 and
exit progress0.324815 at half duration, with unchanged opacity1 and scale1.

A first midpoint check raced a finished intro while waiting for the next outro.
The snapshot fixture now waits specifically for the paused, nonzero, transform
animation, not a finished prior effect. The original close/focus/locking assertions
remain. Existing interrupted-close, reduced-motion and full responsive coverage
are retained. Screenshots are real browser frames paused for deterministic capture.

Final browser counts, exact commands, source checksums, reverse patch and
independent-copy rollback evidence are retained under
`/private/tmp/lawcast-aosp-motion/VERIFICATION.txt`.

## Publication boundary

The previously stale bundled project design snapshot is not refreshed or approved
by this task. Source-level Svelte review and runtime tests do not authorize a new
trusted allowance. No commit, release, deployment or physical Android device
verification is implied by these public-source and browser tests.

Final local results: Chromium21 and Firefox/WebKit72 pass with0 failures/skips;
all120 responsive cases pass. Strict source/test checks and99 unit cases pass.
Independent rollback restores all4 original hashes and passes the original98
unit cases. All four final artifacts were reopened and tar members verified
against the unchanged modified workspace. No publication or deployment occurred.
