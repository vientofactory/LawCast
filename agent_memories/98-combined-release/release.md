# Backend and frontend combined patch release

## Scope and ordering

Date: 2026-11-29 (Asia/Tokyo). The owner requested release of every current backend/frontend working-tree change, not unrelated Renovate PRs or local root notes.

- Backend 3.2.12 aligns pinned Puppeteer/protobufjs installer approvals and denies Scarf telemetry.
- Frontend 3.3.5 includes the pending loading/disabled feedback and stable refresh-button sizing, opinion-section spacing, installer approvals, and narrowly corrected existing detail-page design-rule errors (test hooks, semantic warning/surface styles, decorative shadows).
- Original pending work is preserved in a hash-indexed backup. No runtime binding, cache rule, API contract, schema or semantic-search source change belongs to this release.

Backend must be live before the frontend merge. Backend PR [256](https://github.com/vientofactory/LawCast-Backend/pull/256) merged and [backend-v3.2.12](https://github.com/vientofactory/LawCast-Backend/releases/tag/backend-v3.2.12) points to `3230ac31619b342f203d4fa774147f65e6c3114e` (main/dev).
Root gitlink-only PR [81](https://github.com/vientofactory/LawCast/pull/81) merged at `47bf7d8f15061368d6021538a6fb655f6241d864`.
Actual main **push** [46161604698](https://github.com/vientofactory/LawCast/actions/runs/46161604698) completed success, including both deployment jobs. The unchanged semantic-search job used its existing change guard, not a capability-loss override.

## Proof before frontend release

- Backend baseline and final: lint, both TypeScript compiler paths, build, **112 suites / 1,461 tests** passed.
- Frontend final lint/check, strict test checking, vendor/license tests and the actual staged-source pre-commit gate passed. All **23 Playwright commands** completed: **1,386 passed / 97 existing conditional skips**, plus **44 Node unit tests**. All **8 real-backend integration cases** used `https://lawcast-backend.viento.me/api`; mock results are not live coverage.
- Both PWA runtimes and every dedicated browser/fixture configuration ran. No assertion/discovery/retry/skip was weakened. The first complete final gate passed.
- Design MCP/CLI findings: initial detail-page 12 errors corrected, final zero errors, 3/25 manual findings. Browser theme/geometry/accessibility coverage and inspected light/dark desktop/mobile screenshots address manual findings; static review alone is not acceptance.
- Semantic-search: ruff clean, 75 files already formatted, **421 pytest tests**; capability report integrity OK, 126,322 chunks / 22,938 indexed notices.
- Agent guidelines: zero violations.
- A disposable copy restores all nine original source/metadata hashes and versions 3.2.11/3.3.4; **44 unit tests** pass. Live sources remain changed; no live rollback was run.

The first sandbox-only backend attempt encountered local socket `listen EPERM`; unchanged tests passed after execution with loopback access. A single public version probe during container restart returned HTTP502 at 00:52:49 JST. Final post-deploy version/health/archive-filter/change-list probes all returned HTTP200: backend 3.2.12, healthy, Redis up, Ollama healthy. The deploy verified Node v24.22.1 and two compiled worker entrypoints without a TypeScript loader. The integration suite also logs cancelled background reads during navigation; final live interaction verification remains separate.

## Evidence and completion status

Ignored local evidence: `_workspace/deploy-20261129/` contains `MODIFIED_FILE.tar.gz`, `DIFF_FILE.patch`, `VERIFICATION.txt`, executable `ROLLBACK.sh`, originals/hashes, separate rollback source, full test/gate/deploy logs and screenshots.

Frontend feature commit `a971b1b807641116c3d36e05c78c79b1666383fd` has a good maintainer GPG signature and tree `2db5d9bf5d5800e0ff37f798e3d02330c1495818`. PR [225](https://github.com/vientofactory/LawCast-Frontend/pull/225) passed every remote check and merged. Final observed completion follows.


## Final completed rollout

- Frontend [frontend-v3.3.5](https://github.com/vientofactory/LawCast-Frontend/releases/tag/frontend-v3.3.5), main/dev/tag/root pointer: `437e99fa8801525f39497ebaf1a42f1841b53916`. Merged tree equals the fully validated source tree.
- Actual [Pages main push 46164365407](https://github.com/vientofactory/LawCast-Frontend/actions/runs/46164365407) succeeded. Canonical production deployment `5807d619-6a1a-4479-9700-773c78bf6c08` is clean/main/exact release SHA. Nine encrypted binding names/types match the baseline; no binding or cache-rule write occurred.
- Final frontend [main regressions 46164365438](https://github.com/vientofactory/LawCast-Frontend/actions/runs/46164365438) passed on the first attempt, including all shared-browser jobs and web-vitals.
- Root gitlink-only PR [82](https://github.com/vientofactory/LawCast/pull/82) passed CI, merged as `e58c78e48d19c7a8664992404635610103019a78`, and its distinct [main push 46164815390](https://github.com/vientofactory/LawCast/actions/runs/46164815390) passed **both deployment jobs**, not PR skips. Backend/semantic-search pointers are unchanged from the already deployed releases.
- Actual public browser checks on notice2219321 pass at1280px/390px, light/dark: frontend3.3.5, real discussion GET200, disabled loading feedback/accessibility, unchanged loading/ready width, successful refresh completion, no horizontal overflow. Measured opinion spacing is exactly16px top/bottom,12px button-to-guidance,8px between paragraphs. Saved screenshots were reopened and inspected.
- Final public API recheck returns HTTP200, backend3.2.12, healthy/Redisup/Ollamahealthy. This is a read-only deployment smoke, not an exhaustive production write test or latency SLO.
- Both services remain clean on persistent dev; main/dev/tag/gitlink agree. Real npm11.13.0 installs leave lockfiles clean. Unrelated root agent notes stay outside the release commits.
- Final independent-copy rollback again restores all nine original hashes and passes44 unit tests. All four evidence artifacts were reopened, and the modified archive still exactly matches released source. No live rollback was executed.
