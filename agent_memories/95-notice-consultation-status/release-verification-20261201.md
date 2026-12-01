# Consultation release verification (2026-12-01)

## Scope and review

This release consolidates consultation classification, detailed-filter placement, SQL short-circuiting and combined-condition regressions. The release review additionally fixed two responsible-layer issues: clearing only the legacy completion chip must preserve the independent consultation choice, and archive backfill mappings must omit an unloaded completion field rather than invent `false`.

The earlier implementation notes describe local-only historical checkpoints. This document records the subsequent authorized release. The user explicitly requested committing and pushing every root agent-memory change, including investigations unrelated to this release; those notes retain their original conclusions and scope.

## Backend production release

- Backend PR [260](https://github.com/vientofactory/LawCast-Backend/pull/260), version `3.3.0`, signed feature commit `41d288e22987ecadf39b2c6c58ab5b142949d472`.
- Merged main/release SHA: `3cb831ed5b18ece43b7ce22aa664e1d2646a196b`; release `backend-v3.3.0`.
- Root pointer PR [90](https://github.com/vientofactory/LawCast/pull/90), merged root SHA `f458e83856582e616ddcbaa245787cfe929c5427`.
- Actual root main-push [run 46663189777](https://github.com/vientofactory/LawCast/actions/runs/46663189777), attempt 2: success, including both backend and semantic-search deployment jobs. Attempt 1 hit an unchanged injected 500ms database-dump retry test; the same-SHA retry passed. No test threshold, assertion or workflow was weakened.
- Public `/api/version` returned `3.3.0`. Read-only production smoke verified all five statuses, an ended/completion/keyword/date intersection, ascending pagination and HTTP400 for an invalid status. Post-release frontend integration passed 8/8 tests against `https://law.viento.me/api`.
- Final backend checks: lint, TypeScript 6 and native TypeScript 7, build and 117 Jest suites / 1,570 tests passed. Production dependency audit: zero vulnerabilities. A targeted development transitive `cross-spawn` update removed the critical advisory; ten moderate development-only advisories remain.

## Frontend portability regression

The original local complete matrix passed 1,473 tests, but remote Linux default CI exposed five test-only failures: two screenshots used a macOS-specific `/private/tmp` directory, and three clear/cancel expectations assumed semantic search was enabled by a local `.env`. The product intentionally removes inert `searchMode` parameters when that feature is disabled.

The repair uses `testInfo.outputPath(...)` and checks the effective mode contract with and without controls. Seven selected tests passed with each explicit flag value (`0` and `1`). Lint and type checks passed. The intermediate whole-matrix rerun was deliberately interrupted after discovering the screenshot issue and is not counted as final proof. The final complete staged commit hook passed all 24 configurations and 1,473 Playwright tests, with zero failed, flaky or skipped cases, including both PWA runtimes and actual production-backend integration. It ran with `PUBLIC_SEMANTIC_SEARCH_ENABLED=0` for the default suite; dedicated semantic suites retained their explicit enabled flag. Signed commit `647af11` was verified and pushed to frontend PR231 after that gate. Remote checks and actual Pages deployment are separate release gates recorded below.

## Frontend production release

- Frontend PR [231](https://github.com/vientofactory/LawCast-Frontend/pull/231), version `3.4.0`, main/release SHA `7e86a4ca05dba6e5256c254731649c68f8a55234`, tag `frontend-v3.4.0`.
- Final PR [run 46676422373](https://github.com/vientofactory/LawCast-Frontend/actions/runs/46676422373): all checks passed, including the Linux default matrix that originally exposed the five portability errors. No unresolved review threads remained before merge.
- Actual main-push [Pages run 46679143864](https://github.com/vientofactory/LawCast-Frontend/actions/runs/46679143864): success. Cloudflare canonical production deployment `feaf5ef1-44b0-4281-bf56-bf8cb2bbfc25` matches the exact merged SHA. All nine encrypted runtime binding names/types remain unchanged; native Git integration remains disconnected.
- Actual production browser checks passed at 390px: selector only inside detailed filters, unapplied draft leaves URL unchanged, apply yields ten ended cards, cancel restores the draft, Escape closes the dialog and no horizontal overflow occurs. No page errors remained. The public footer reports frontend `3.4.0` / API `3.3.0`.

### Deployment-time negative cache

The first production browser smoke failed because new immutable JS/CSS requests received cached HTTP404 responses, preventing hydration. A repeat diagnostic showed `CF-Cache-Status: HIT`, positive `Age`, a one-year cache header and a nine-byte response. Ordinary curl requests for the same entry asset returned HTTP200 while browser requests still hit cached404 responses; this was not merely an early click before hydration. The initial request that populated those cache entries was not retained, so its precise origin is unproven.

A scoped Cloudflare purge covered only `law.viento.me/_app/immutable/`; it did not purge API/search HTML, change cache rules, credentials, bindings or deployment configuration. The subsequent fresh browser run passed all production interactions with ten correctly classified ended cards and an empty page-error list. Keep actual browser validation after Pages reports success; a canonical deployment SHA alone does not prove its asset delivery works.

## Root memory preservation and release pointer

All twelve original changed memory files were committed in signed commit `3e3ea2b` and pushed on `codex/consultation-release-final`. Their captured original bytes and the original frontend-testing notes were independently checked as unchanged prefixes of the final documents; subsequent release/cross-reference additions do not replace the user's existing investigations.

The final root PR includes every changed memory document (fourteen files relative to the backend-release root main), plus the frontend gitlink at the merged release SHA above. The backend gitlink already points to `3cb831ed5b18ece43b7ce22aa664e1d2646a196b`. Both service workspaces are clean persistent `dev` branches, fast-forwarded to their released main heads; actual npm11.13.0 installs left no lockfile diff. The final root main-push deployment run must still be checked separately from its PR; its actual result is appended to the persistent verification report after merge.

## Evidence location

Execution logs are under `/private/tmp/lawcast-consultation-release/`. Persistent source archives, original SHA-256 hashes, binary-capable diff, verification report and a hash-guarded independent-copy rollback script are under `_workspace/consultation-release-20261201/`. Rollback testing restores only a separate source copy; it does not roll back production or erase the user's working notes.
