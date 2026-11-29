# Frontend validation gates

## Ownership and invariants

The frontend and MCP are separate repositories. The frontend consumes a generated local npm tarball of the MCP rather than a floating sibling checkout or an unpublished Git reference. The lockfile integrity fixes the exact checker, policy and snapshot for standalone CI. No production import or runtime service is added.

`frontend/scripts/playwright-matrix.ts` owns all 23 required suite invocations, including both PWA runtimes and real-backend integration. `run-playwright.ts` only orchestrates the existing Playwright CLI; it adds no runner/loader/compiler. Local `test:e2e:all` runs unit tests, the project design CLI and the whole manifest. CI derives its matrix from that same manifest and uses an always-evaluated final check. The existing staged-tree pre-commit guard remains intact.

The required reporter rejects skipped/fixme/expected-failure/retried/empty execution as well as ordinary failures. Default discovery excludes only fixture-dependent specs that their dedicated configs execute with the required flags. Existing assertions are preserved. Suite environments discard inherited fixture flags and external frontend/report targets.

## Design checker adoption

The pre-existing frontend has 254 static errors and 439 manual-review findings across 63 files. The adoption inventory does not declare those findings fixed or visually approved. The checked-in baseline allows only the exact unchanged file SHA-256 and full finding array, with a reason and evidence. Missing/changed/unused allowances fail. Changed components must resolve findings or undergo explicit exception review; do not bulk-regenerate approvals to make CI green.

MCP snapshot construction is shared by regeneration and the freshness gate. Source hashes cover added/deleted/modified Svelte routes/components and selected shared CSS/helpers; frontend version is checked separately. The snapshot now reflects frontend 3.3.5. List-row hover overrides are inspected directly, while independent secondary buttons and keyboard feedback remain valid.

## Remote main gate

The owner explicitly approved applying main protection. Before the change, classic branch protection returned HTTP404 and evaluated rules were empty. The new required context is `Frontend required checks`, bound to GitHub Actions app15368, with strict/up-to-date checks and admin enforcement. Force-push and deletion remain disabled. The workflow source still needs publication through the normal signed-commit/PR process; this task does not itself request a release or deployment.

## Verification

Evidence is stored in `/private/tmp/lawcast-validation-repair/`, including original/modified source archives, a diff, literal commands/results and an independent-copy rollback. Final run counts and outcomes are recorded in `VERIFICATION.txt`; incomplete or failed browser runs are not acceptance. See `frontend/docs/design-validation.md` for operating commands and baseline ownership.

## Existing gate failures surfaced during adoption

The first full browser run stopped on a one-shot responsive geometry sample in `frontend/e2e/revision-text-diff.spec.ts:166`. The failure screenshot already displayed the final divider, and eight unchanged focused repeats passed. The test now waits for all the original exact spacing assertions to hold together after resizing; no expected value, discovery, skip or Playwright retry was weakened.

The next full run stopped on seven settled-state axe audits in `frontend/e2e/open-layout.spec.ts:43`: the real unavailable upstream produced a web-push error notification whose 160ms fly intro was still in flight. The dedicated notification suite already waits for that motion before contrast checks. The general audit now awaits the actual public-key response and loading completion, then notification animations. It keeps the real error request, visible alert and full axe scan. All eight width/theme diagnostic cases pass. Both edited E2E files and their helpers are included in the existing dual-compiler strict test check, with explicit TypeScript import extensions.

A clean standalone frontend copy, without a sibling MCP checkout, completes npm 11.13.0 `ci` and the project design gate. MCP final type/format checks and 45 tests pass; original and independently rolled-back MCP copies each pass 41 tests. The unchanged backend passes lint, both compiler checks, build, 112 suites and 1,461 tests. Final whole-matrix results are recorded only after every suite completes, not inferred from these focused diagnostics.

The project CLI initially returned exit 0 but truncated a piped JSON response at 65,536 bytes by calling `process.exit` before stdout drained. A failing real child-process pipe test reproduces the defect. The final CLI awaits the stdout write callback before exiting; the installed checker emits and parses the complete 302,775-byte JSON response. The final frontend matrix is rerun after repackaging this last checker change.

Final acceptance on the final tarball/lockfile: all 23 required Playwright suite invocations pass, totaling 1,386 cases, zero skipped/flaky/unexpected cases and zero test retries. Both PWA runtimes and all eight real-backend integration cases pass against `https://lawcast-backend.viento.me/api`. Frontend lint/check and 47 Node unit tests pass; MCP type/format checks and 45 tests pass. The final independent checkout again passes clean npm 11.13.0 installation and the project design gate without a sibling MCP directory. No source commit, push or deployment was performed.


## Bugbot follow-up: class authority and complete source discovery

The follow-up fixes two reproduced false passes without changing frontend Svelte/CSS source or the exact-source finding baseline:

- `frontend-mcp/src/review.ts` previously authorized every `observedClasses` name. A candidate typo therefore entered its own allowlist when the snapshot was regenerated. Class authorization now uses real CSS definitions, component-local CSS or explicitly maintained `design/policy.json` `classHooks`. The 15 pre-existing markup/cross-component hooks have individual reasons and evidence; blank reasons/evidence are rejected. Observations remain diagnostic only and never populate policy hooks.
- `frontend-mcp/src/snapshot.ts` previously collected only `src/lib/components` and `src/routes`. A route could import an unchecked component from `src/lib/Unchecked.svelte`. Collection now traverses all Svelte and CSS below `src`, keeps the existing symlink/path guards and deduplicates files with a Set. This also includes the existing Pretendard CSS reference in the source fingerprint.

Regressions exercise a real regenerated snapshot, the CLI and fresh MCP stdio: an undefined observed class now fails with `unknown-class` after refresh; an imported off-directory button now fails `missing-testid` and `raw-color`. Valid off-directory components and genuinely defined CSS classes still pass. Editing, deleting or symlinking those sources invalidates the gate. MCP 0.1.4 passes strict type/format checks and 51 tests. The pinned frontend tarball/lockfile, fresh installed MCP protocol, frontend lint/type checks, 47 Node tests and standalone clean npm 11.13.0 installation/project gate pass. The existing 63-file finding baseline is byte-identical; no allowance was regenerated.

Current proof and independent-copy rollback are in `/private/tmp/lawcast-mcp-bugfix/`. Baseline/rollback copies reproduce both old false passes; the live patched and installed checkers reject both cases. No commit, push, deployment or renewed whole Playwright matrix is included in this MCP-focused follow-up. The prior 1,386-case run is historical evidence, not authorization for a new frontend commit; the unchanged pre-commit hook must run the entire matrix on the next exact staged source. Reconnect existing MCP sessions to load the rebuilt server and assets.

## First published PR CI repair

Frontend PR226's first run46255533872 failed the default suite on two test-isolation races and all eight integration checks on Cloudflare Bot Fight Mode, rather than a NestJS authorization failure. The final required check correctly failed with its dependencies. MCP PR4 passed both runtime jobs and its final check.

- `e2e/rate-limit-client.spec.ts` now reuses the context-level Hashguard fixture already used by discussion tests. Previously the unmocked PoW service could fail before the intercepted POST returned429. A deliberately unavailable PoW URL reproduces the original failure; the patched case reaches429 and verifies the submitted proof. The countdown/disabled-state assertions remain intact.
- `e2e/navigation.spec.ts` samples all footer social-link rectangles together. Comparing one earlier bounding box with later boxes confused a whole-footer shift during home loading with unequal link alignment. Exact44px dimensions, equal Y positions and accessible-link assertions remain intact.
- Real integration has its own credentialed CI job using the existing authenticated service-origin path. The owner approved `ci-integration`; its deployment rules allow only `main` and the exact current PR merge ref. New PR refs require explicit review. Public Bot Fight Mode remains enabled. The regular22-suite fixture matrix excludes only integration, and the final check explicitly requires both jobs. `suiteEnvironment` removes service credentials from every non-integration suite, including local full-matrix runs.

Verification and remote setup evidence are recorded in `/private/tmp/lawcast-ci-repair-20261129/`; final full-gate and remote outcomes must be taken from the completed logs, not inferred from focused tests. No product Svelte/CSS source, snapshot allowance or existing assertion was weakened.

The repair candidate passed frontend lint/check,49 Node tests,10 focused browser repetitions with an unavailable external PoW URL, and the actual staged-source pre-commit gate:23 suites,1386 passed, zero skipped/unexpected/flaky/retried cases. All8 real-backend integration cases passed locally against `https://lawcast-backend.viento.me/api`. Signed commit `1620ba152689a2f85e89f16a17b32ccae5aa9d0a` updates PR226. The CI-only origin Environment and exact ref policies are created; its credential population still requires operating-host SSH/VPN access. These local public-path successes do not prove that the authenticated CI path works. Do not claim the original remote integration failure is resolved until its credentialed job actually passes.

Remote run46261859995 on signed commit1620ba1 confirms all22 fixture suites (including the formerly failing default suite), quality checks and browser preparation pass. Only Real backend integration and its final required dependency check fail: the credential precondition sees an empty API_SERVICE_TOKEN. The URL and exact-PR environment branch restriction are active. No fallback or test skip was introduced. Both private and public SSH connection attempts timed out; the pending VPN request must be resolved before reading the existing key into the Environment Secret and rerunning failed jobs. No credential value was printed or written to evidence artifacts. MCP checks remain successful.

## CI-only local backend contract

The owner subsequently requested mocked server communication in web-vitals CI because operating-server access is impractical. This supersedes the credentialed CI job above: the workflow no longer references the ci-integration Environment, operating URLs or secrets. That unused remote Environment holds no service key and is not required for CI.

The existing consumer HTTP fixture now has an explicit backend-contract mode with a marked version/health envelope, four paginated bills and corresponding detail paths. A dedicated Playwright config reuses the real integration spec and desktop/touch projects with in-process UI mocks disabled. Both backend and frontend start on loopback with fixed endpoints and empty service credentials. The spec checks the fixture response marker, so mocked success is never described as live integration coverage.

The shared manifest contains24 suites: CI runs all23 fixture/browser suites and explicitly excludes only live integration. The unchanged local commit hook still runs all24, including real-backend integration, as required by project policy. Assertions, required reporter and failure propagation remain intact. The new config is included in dual-compiler strict test checking. Evidence is in /private/tmp/lawcast-ci-mock-20261129; final run outcomes are recorded only after completion.

The mocked-CI candidate passes frontend lint/check and49 Node tests. With both service-origin and live-backend inputs set to unreachable addresses, the local contract suite passes all8 desktop/touch cases. The actual staged-source commit hook passes all24 suites:1394 cases, zero skipped/flaky/unexpected/retried results, including8 local real-backend cases. Signed commit d543d46c1bf06b43de6ff62b1f2fb8077845975e is pushed to PR226 and GitHub verifies its signature. Remote mocked-CI acceptance is recorded only after the new run completes; previous failed authenticated-CI runs are historical evidence, not current success.

Remote run46270197724 on d543d46 completed SUCCESS: all23 fixture/browser suites and Frontend required checks passed. All28 current PR checks are successful. The local HTTP backend-contract job passed without any operating URL, Environment or secret dependency. This supersedes the earlier VPN/credential blocker for web-vitals CI. The PR remains open targeting main; no merge, release or deployment occurred.

## Authorized final release and root consolidation

The owner requested including the pending MCP LICENSE change before release and batching every root working-tree note with the released gitlinks. This explicit request supersedes the earlier gitlink-only scope for this consolidation.

- Final read-only Bugbot review found no additional functional bugs. MCP source, frontend tarball and installed LICENSE all carry the requested Viento MIT attribution. Only package/LICENSE changed inside the tarball; npm11.13.0 installation updated its lockfile integrity. Independent-copy rollback restores all original source hashes and reproduces the original source/vendor attribution mismatch without touching production.
- MCP PR4 merged at6d42dccc21aecebfe9b56a3278e979909b2caaa1; frontend-mcp-v0.1.4 matches it. The refreshed PR checks and actual main run46272141846 passed. Strict type/format checks,51 tests and runtime audit passed.
- Frontend PR226 merged atf22534e43a6c39c426c8f646469efa7f5a224cb6; frontend-v3.3.6 matches it. Its tree equals the exact staged candidate that passed the real24-suite commit hook:1394 passed, zero skipped/flaky/unexpected/retried results, including8 local real-backend cases. The final package-specific PR run46274501993 passed all28 checks. Source commits were explicitly maintainer-GPG-signed and GitHub verified.
- Actual main-push Pages deployment46275696986 succeeded. Canonical production deployment965d2af5-1db6-47d9-a585-2223a04cad6e records main, clean commit f22534e43a6c39c426c8f646469efa7f5a224cb6 and success. All9 encrypted binding names/types remain unchanged; no binding/cache/security configuration write occurred. A real browser observes frontend3.3.6/API3.2.12, a rendered home and a real bill detail with original text, loaded discussion list and legal guidance. A plain Python pre-deploy request received403 while the browser rendered normally; it was not treated as an application outage or grounds to weaken protection.
- Backend/semantic-search code and pointers are unchanged. Fresh backend lint, both compilers, build,112 suites/1461 tests, semantic ruff/421 tests, capability integrity and39 operational tests passed. Initial sandbox socket EPERM failures passed unchanged with loopback access. Both persistent service dev workspaces were synchronized without merge commits; actual npm11.13.0 installs left lockfiles clean. MCP stays on a release integration branch, semantic-search on its existing main exception.

The root consolidation records the two merged release SHAs, all pre-existing pending notes/index/testing additions, and this release record in one signed feature-branch commit. Its PR CI and distinct main-push deployment results are recorded in the external final verification file only after completion, not inferred from skipped PR deployment jobs. Evidence: /private/tmp/lawcast-final-release-20261129/VERIFICATION.txt.
