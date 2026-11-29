# Notice Discussion Refresh Motion

## Cause and change

The notice detail `NoticeDiscussions.svelte` refresh icon used `animate-spin` whenever `RealtimeRead.loading` was true, including the initial read and automatic 30-second revalidation. This linked decorative motion to network duration rather than pointer interaction. The user's November27 screenshot/request asks for a static icon normally and exactly one natural turn on hover.

The icon now sits in a scoped inline-flex wrapper. A component-local keyframe rotates it360 degrees over500ms with ease-out and one iteration. The rule applies only under hover-capable fine-pointer/no-reduced-motion media and while the button is hovered. It does not depend on loading/disabled state, so request completion cannot restart the animation during the same hover. A fresh pointer re-entry replays one turn. Touch, keyboard focus and reduced-motion visitors remain static.

The existing refresh handler, request coalescing, initial loading/polling/cooldown behavior and disabled control are untouched. Explicit accessible name, busy state and primary-control test hooks were added. No sibling thread refresh, global spinner style, API, cache rule or runtime binding was changed.

## Regression proof

Five browser cases in the existing `e2e/discussions.spec.ts` owner cover both themes, finite duration/iteration/stop/re-entry, refresh completion under a held hover, blocked initial read, keyboard refresh, reduced motion and the dedicated real Pixel7 touch project. Measurements select the icon wrapper/original SVG and CSS animations only; unrelated inherited color transitions are not rotations. Both themes retain a44px control.

The final source passes all five. The original release and a separate copy restored through `ROLLBACK.sh` each fail the four intended motion regressions and pass reduced-motion compatibility. All four original source/metadata hashes match after copy rollback; actual optimized source stays changed.

Frontend lint/check and both TypeScript compilers pass, including a strict standalone check of the edited complete discussion spec. MCP/CLI review has zero errors and three manual style review findings (two unchanged text-xs utilities, local CSS); real light/dark, control geometry and interaction checks address these findings. An independent read-only reviewer found no issues.

## Release status

Frontend3.3.4 is released through PR224; the full staged-source gate, actual Pages deployment, live browser behavior and final frontend/root main workflows have completed successfully. The detailed evidence trail follows below.

Raw evidence remains in ignored `_workspace/discussion-refresh-hover-20261127/`: original hashes, MODIFIED_FILE, DIFF_FILE, VERIFICATION.txt, executable ROLLBACK.sh, the separate frontend fixture and exact baseline/modified/rollback/gate logs. No live rollback was performed.


The full gate first stopped on an unchanged comparison-panel1px geometry sample (expected1, observed0); all five new motion cases passed. That unchanged case passed five consecutive rechecks. The complete matrix was then rerun from the beginning on identical staged source: all23 commands succeeded,1371 Playwright passes/97 existing conditional skips,44 Node unit passes and8 real-backend integration passes. No comparison source, spacing assertion, test discovery, skip or retry setting was altered. The original failure is retained and is not claimed as a uniquely diagnosed/fixed product defect.

Signed feature commit `79a7419` contains only the scoped component, existing discussion test suite and patch version/lockfile. Remote checks and actual deployment still require observed completion.


Frontend PR[224](https://github.com/vientofactory/LawCast-Frontend/pull/224) passed every check in45921264046 and merged at `1c08334d24e81e67a92af97cc716c1b97168f51a`; `frontend-v3.3.4` matches exactly. Feature commit79a7419 is maintainer PGP-signed and GitHub-verified. The merged tree equals the fully validated staged source. Frontend/backend remain clean on dev after actual npm11.13.0 installs, with only frontend dev advanced to the new release. Pages main push45922852952 and main regression45922853028 are still being watched.


### Live deployment and browser verification

Pages main push[45922852952](https://github.com/vientofactory/LawCast-Frontend/actions/runs/45922852952) succeeded (1m21s). Canonical deployment `38cd599e-a8cc-4503-b793-d3c33e363ed4` reports main/clean/exact release SHA. Full before/after comparison confirms unchanged cache rules and all nine encrypted binding names/types.

Actual connected Chrome on real notice2219321 shows frontend3.3.4, static idle icon, one500ms full turn, stopped held hover, no replay after a real refresh, and a new single turn on pointer re-entry. The actual discussion API GET returns200, with no network failure. The44px button and90x44 screenshot retain readable label/icon alignment. Computed CSS/keyframe easing is ease-out; Web Animations effect-level easing is linear by CSS design. The owned browser tab was closed after verification. Final root/main workflow outcomes remain to be appended after observed success.


Root pointer-only PR[80](https://github.com/vientofactory/LawCast/pull/80) passed CI45922958725 and merged as `778f67f66436923f6b4333f02e615333dd965152`. The frontend pointer matches frontend-v3.3.4/main/dev exactly; backend, sidecar and MCP pointers are unchanged. The root feature commit has a good maintainer PGP signature and GitHub verification=true. Root actual main push45923403125, not the PR's skipped deployment jobs, is being watched for final success.


Root main first attempt failed an unchanged backend Node22 real-clock fixture (expected10000ms/actual9999ms at semantic-search.service.spec.ts:733). Source deadline arithmetic explains the1ms difference; Node24 and both PR jobs passed the same SHA. The original log is preserved and failed/dependent jobs are rerunning unchanged, with no backend code or assertion change. The cross-cutting fixture pitfall is recorded in `agent_memories/repo/backend-testing-notes.md`. Final main success remains pending observed completion.


### Final success

Frontend main regression[45922853028](https://github.com/vientofactory/LawCast-Frontend/actions/runs/45922853028) succeeded on its first attempt. Root actual main push[45923403125](https://github.com/vientofactory/LawCast/actions/runs/45923403125) succeeded on the unchanged retry, including CI gate and both deployment workflows (backend17s, semantic-search20s). No assertion/skip/workflow/source change was used for that retry. Final live SSR again contains frontend3.3.4/new refresh wrapper and no loading-spin class inside the button. Final control-plane GET confirms the exact release SHA, unchanged full cache rules object and all nine encrypted binding names/types.

All four named artifacts were reopened and verified against released source/diff, and original hashes remain preserved. The copy-only rollback still reproduces the old motion regressions; actual production/source stay modified. Every submodule matches its root release pointer; frontend/backend are clean on dev. Only local agent notes remain uncommitted outside the pointer-only release PR.


### Loading feedback follow-up (local, not released)

The next user request adds visible loading feedback without changing the one-shot hover contract. Existing functional disabled/cooldown logic is reused; the scoped button gains disabled opacity0.5 and a forbidden cursor. Desktop switches its caption to `불러오는 중…`; the accessible name also reflects the read state, including on icon-only mobile. The full loading content width is reserved in an aria-hidden sizing cell; the actual icon and caption are centered together in the same grid area. This keeps the button width stable without leaving extra space after the shorter ready caption. Completion restores the ready appearance/name. Hover keyframes, API/polling and cooldown conditions are unchanged.

Six focused browser cases pass (including held initial desktop read and held manual touch refresh), and all26 cases in the owning discussion suite pass. Original/independent-copy rollback each reproduce two intended feedback failures with four motion cases passing. Frontend check and both strict test compilers pass; design CLI has zero errors/three manual review findings addressed by actual theme/geometry/interaction checks. Evidence is in `_workspace/discussion-refresh-loading-20261127/`.

This follow-up is uncommitted on `codex/discussion-refresh-loading`; no package/version bump, push, PR or deployment occurred. Production is still the previously verified frontend3.3.4. Do not describe the new loading feedback as live until an actual release and its full commit gate have completed.


### Padding correction (local, not released)

The user screenshot exposed a regression in the initial loading-feedback layout: reserving only the widest caption left the shorter ready caption left-aligned inside that track. Actual text-range/SVG bounds measured13.4375px of left/right padding imbalance in both themes. Centering just the text would enlarge the icon-to-text gap rather than center the visible group.

The button now overlays a noninteractive, aria-hidden sizing cell and a centered actual-content flex group. A shared local loading-label constant prevents the sizing text from drifting. There is still only one real SVG/icon animation target. The actual label has a test hook so assertions do not accidentally select the decorative sizing text. Both loading and ready states keep equal left/right visible padding within0.5px, a6px icon/text gap and identical outer width. Screenshots were inspected in both themes; loading feedback, reduced motion, keyboard/touch and one-shot hover remain intact.

All28 owning discussion cases pass, including two new geometry cases; baseline and separate-copy rollback reproduce the13.4375px imbalance. Frontend check and both strict test compilers pass. Task-specific source hashes, diff, copy-only rollback and native screenshots are in `_workspace/discussion-refresh-spacing-20261127/`. Branch `codex/discussion-refresh-spacing` is uncommitted and unreleased; production remains3.3.4.
