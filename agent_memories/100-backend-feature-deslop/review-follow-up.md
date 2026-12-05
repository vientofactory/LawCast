# Bugbot and security review follow-up

## Scope and findings

The user requested Bugbot and security review of backend PR262 and patches for confirmed issues. Exactly one read-only Bugbot agent reviewed the complete branch against main. Its sole high-confidence finding was P2 at `.github/workflows/ci.yml:4`: default PR activities omit edited/ready_for_review, leaving title/body publication validation stale after metadata edits. The workflow now declares the canonical five activities and has a Jest source-policy regression. No additional introduced runtime defects were reported.

Security review traced changed query/filter/overlay, rate-admission, push DTO, notification, crawler and CI boundaries. SQL values remain bound; FTS terms are quoted; dynamic ordering remains allowlisted; revision overlay writers are fixed-field; DTO validation rejects explicit null; CI is pull_request rather than pull_request_target, read-only, SHA-pinned, credentials-free after checkout and has no deployment path. No high-confidence newly introduced exploitable vulnerability was identified. This is not a whole-system penetration-test certification.

The existing dependency audit reproduced14 advisories (11 moderate, three high). glob14.0.7, minimatch11.0.10 and terser5.51.4 remove the corresponding advisory chains. tar8.0.2 initially produced a clean advisory report but **failed real node-gyp header extraction**, and the test compiler also caught its changed streaming API. That attempt was rejected, not published.

## Root-cause repair

The only direct sqlite3 consumer was `src/scripts/proposal-reason-drain-observation.ts`; the application already uses better-sqlite3. The observer now uses the installed app driver instead of retaining a parallel native driver and vulnerable archive installer chain. SQLite SQL, parameter values, pool/tick/verdict logic and asynchronous exported interface remain unchanged. Its native handle is explicitly read-only and requires an existing file. The sqlite3 dependency, obsolete approval, tar and node-gyp overrides are removed. No compatibility wrapper, audit suppression or skipped test hides the issue.

The original fixture assertions are preserved. New tests prove WAL visibility, unchanged DB/WAL bytes, absent-DB noncreation and native rejection of an injected write query. SQLite WAL read marks in the shared-memory file are deliberately not mistaken for writes to the DB/WAL; even read-only SQLite readers may update that coordination memory. A dependency policy suite prevents the removed driver/archive chain from returning and checks the patched versions.

## Evidence

Evidence lives under `_workspace/backend-review-20261204/`, including pre-change hashes, baseline failing regressions, rejected tar8 compatibility failure, final dependency audit, both runtime gates, a copy-only rollback script and original ABI-compatible modules. The live backend remains modified. Root notes are separate from the backend submodule PR and no root deployment pointer is published.

## Additional failures reproduced during validation

The first fresh-install Node22 run reproduced the previously recorded dump recovery flake: the unlocked recovery child inherited the test-only500ms deadline. The timeout-injection helper now supplies500ms only to the locked attempt and the normal configuration to recovery on the same service instance. The timeout code, reserved-file cleanup, retry success and instance reuse assertions remain, with a two-read configuration assertion. No production deadline was increased and no retry/skip hides a failure.

Native better-sqlite3 errors may originate outside Jest's VM realm, so `rejects.toThrow` is not a reliable instanceof assertion across both loaders. The new negative observer cases assert the stronger native `SQLITE_CANTOPEN` and `SQLITE_READONLY` codes instead. The actual native rejection and missing-file noncreation are preserved, not replaced by mocks.

One concurrent local Node24 run exceeded the unchanged API-isolation20ms average assertion (observed20.47ms) while the other ABI was compiling/testing. No API source, performance threshold or assertion was changed for this host-scheduling variance; final validation runs serially to avoid self-induced contention and remote jobs run on separate hosts. Preserve the failed log rather than treating it as a passing run.

## Observed final publication

Signed patch `3c8bd71f31c270c9bf27cc51a5beda064f50121c` is pushed to PR262, with local approved-maintainer PGP and GitHub verified/valid signatures. Final edited-event Actions run47164246314 passes both runtimes (127 suites /1,697 unit cases and6 suites /47 integration cases each), actual Chromium, Redis and fresh npm-ci audit0. The metadata edits actually dispatch new runs; intended concurrency cancels prior runs. Raw check-run history retains their failed aggregates, but GitHub's current required-check query returns only the final gate as SUCCESS, exit0, and mergeStateStatus is CLEAN. Existing main strict/admin-enforced protection is unchanged. PR stays Draft for maintainer review; no source or body change follows the final passing event, and no merge/release/deployment occurs.
