# Backend pull-request validation

## Ownership and invariants

The backend submodule owns `.github/workflows/ci.yml`; root deployment triggers are unchanged. The workflow runs on PRs and pushes to `main` with read-only permissions and no production credentials. It mirrors the frontend's local/CI execution policy and aggregate required-status pattern, using the existing backend Jest runner rather than adding another test framework.

- `scripts/run-ci-tests.ts` owns the required/operational E2E classification and strict result validation. `npm run test:ci` runs every unit suite and six deterministic integration suites, including actual Chromium capture. New E2E files must be classified explicitly.
- Required reports reject missing/empty suites, pending/todo, failed/interrupted results, retries and expected failures. The AST precheck rejects direct Jest focused/expected-failure/retry directives, including computed string/template names. It intentionally distinguishes ordinary data properties from Jest receivers. This is not a claim that arbitrary JavaScript metaprogramming is statically decidable.
- `tsconfig.scripts.json` strictly checks the orchestration script with both TypeScript compilers; production builds exclude the script. Existing Node 22 dependency transforms and Node 24 VM loading remain intact.
- Node 22.23.4 and 24.22.1 both run lint/dual compiler/build/unit coverage/integration. Node 24 also runs the existing real Redis migration probe through a foreground `redis:8.8.0` Docker wrapper.
- The backend must be checked out into `backend/`, with the actual pinned semantic-search source in sibling `semantic-search/`, because the unit contract test reads its Python and protobuf source. CI also checks out the canonical root policy tools at a fixed commit. Update these pins deliberately when their contracts/policies change; do not replace the source contract with mocks.
- Chromium installation uses the installed Puppeteer version. Ubuntu dependency installation requires sudo; the cache path and Node PATH are explicitly preserved so the non-root Jest process can find the downloaded browser.

## Test boundaries and fixes

Four operational suites stay outside the deterministic required gate: actual legislative portal crawling, real Ollama, user-targeted web push and selected live-database performance. Their existing manual runner and opt-in controls remain. No required cases are skipped and no production requests are needed by the required gate.

The screenshot fixture used IDs below `BACKFILL_MIN_NOTICE_NUM`. The baseline real-browser run reproduced one failure and one pass: the failure notice was excluded from retry candidates. Fixtures now derive IDs from the current minimum; all screenshot, pixel, navigation failure, retry and lease-cleanup assertions remain.

The new gate has 21 Jest policy cases, including failed subprocesses, missing fresh reports after removing stale evidence, expected-failure JSON, template-literal focus syntax and an ordinary-data-property false-positive control. Independent review findings were repaired before the final local gates.

## Verification and publication

Local final Node 22/24 results: 126 unit suites / 1,690 cases and six integration suites / 47 cases, all passed with no required skips. Real Redis, frontend type checks, source guidelines and actionlint also pass. A separate rollback copy restores the predecessor's hashes and 125 suites / 1,669 unit cases, together with the original real-browser fixture failure. Live modified files remain changed.

Evidence is under `_workspace/backend-ci-20261204/`, including original hashes, patch, executable copy-only rollback, original remote protection response and detailed command/results. PR remains Draft because the unchanged dependency tree's prior audit still reports 14 advisories (11 moderate, three high). No merge, release, root gitlink advance or deployment is authorized by this task.

The user explicitly approved registering `Backend required checks` on backend `main`. Apply only after observing the real Actions gate, preserve/re-read existing protection first, bind the actual Actions app ID, require up-to-date checks and enforce the same administrator behavior as frontend. Original main protection was absent (404). Removing the workflow in a later rollback also requires coordinating its required-status configuration, otherwise merging will wait forever for a nonexistent check.

## Observed remote completion

Signed commit `ac227ff7c3ed284802f45009f6b9146e88776731` is pushed to the existing PR262 branch. GitHub verifies its maintainer signature (`verified=true`, `reason=valid`). Actions run47146524414 succeeded on both runtime jobs and the aggregate gate. The required status was subsequently registered and re-read: `Backend required checks`, GitHub Actions app15368, strict=true, enforce_admins=true, no new review/restriction requirements. The root pointer remains unpublished and PR remains Draft for the previously disclosed dependency audit.
