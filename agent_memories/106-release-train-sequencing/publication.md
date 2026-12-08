# Pending-source publication proof

## Validated feature commits

- Frontend 4.1.2: `cb5b971c15d2454e134494a3a5890c1d50642468`, branch `codex/async-offline-release`.
- MCP 0.3.16: `fe3228896650a074a377674885ee6173a25c3ab4`, branch `codex/async-offline-review`.
- Backend 4.0.1 remains the already published PR 265 commit `448e734df995a7db756c455ce7ee58aec5401f9c`; its working tree has no new source changes.

The frontend tracked pre-commit hook passed all 26 required suites and 1,710 cases on unchanged staged source. Every JSON report has zero unexpected, skipped and flaky cases; the runner forbids retries and expected failures. Node-only frontend tests: 79 passed. Real integration target: `http://127.0.0.1:3001/api`, health version 4.0.1; this is local integration, not a production deployment claim. Node and Cloudflare PWA each passed 61 cases. The formerly failing installed-home full responsive matrix passed in this complete run.

## Other quality gates

- Frontend lint and full Svelte/TypeScript 6/7 checks: passed, zero Svelte errors/warnings.
- MCP format/lint/typecheck/build/pack and 73 tests: passed. Source fingerprint, approved findings, consumer tarball and lockfile match.
- Backend lint, tsc, build and all 129 Jest suites / 1,721 tests: passed.
- Semantic-search ruff check/format and 421 tests: passed. Local index integrity: 126,809 rows equals id-map rows; capability report captured. No production capability baseline was substituted with this local report.
- Root 34 Python tool tests, three guideline-checker Node tests and guideline scan: passed. The original upstream OFL license's one trailing space is preserved; the plan records its resolution before the stricter merged-tree diff gate.

Sandboxed attempts that could not bind local service sockets are retained as failed evidence. The complete backend and sidecar suites passed after rerunning with local service execution available; no tests were skipped or relaxed.

## Signing and source preservation

The approved maintainer primary fingerprint is `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1`, with signing subkey `04B8807C90356AD507038C9B5833CA6C4D52602A`. Every new authored commit uses explicit OpenPGP signing and is checked before publication. The public key is included at `docs/keys/maintainer.asc`; secret material and ownertrust are not published.

The earlier CI-only frontend worktree has 26 byte-identical pending source/assets in the combined tree. Its remaining differences are intentional package/lockfile version advancement and routing the new async tests to their dedicated consumer suite. Its unused 0.3.15 tarball is preserved locally but superseded by 0.3.16; do not republish the older worktree over the new heads. Original authored commits and all failure evidence remain available.

Root commits deliberately exclude unreleased working gitlinks. The root's changed submodule HEAD display is not an uncommitted service source change; deployment pointers advance in the later release-only root PRs described by the plan. Generated tooling bytecode is ignored.

## Publication and deployment distinction

Publish as normal fast-forward updates to the existing draft PR branches 237, 13 and 102, and read back their exact new heads and saved publication bodies. The corresponding feature branch names above remain available. A remote CI result is valid only for its exact latest SHA; publication does not by itself mark a draft ready.

No main merge, release tag, GitHub Release or production deployment is part of this operation. Follow [the ordered plan](plan.md), including the missing PR235 version bump, exact signed two-parent merge candidates, real root push deployments and fresh Pages/hydration checks.

## Evidence and independent rollback

`/private/tmp/lawcast-publish-all/` retains the original pending-source archive and hashes, complete commit-gate log, suite reports, signatures, publication readbacks, modified archive, diff and guarded rollback script. The independent copy passes the new design check, restores all original pending-source hashes, then reproduces the original stale-design exit2 status. The active workspaces retain the new committed source; rollback never targets them.
