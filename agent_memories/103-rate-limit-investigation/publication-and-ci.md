# Publication and PR235 CI repair

## Scope

The user requested signed feature-branch commits, pushes and PR updates for all current meaningful changes, plus investigation and correction of frontend PR235 failures. No merge, release or deployment was requested. Service changes, MCP package changes and root session notes use separate main-targeted draft PRs. Generated Python bytecode is not source and is excluded. Root service pointers remain at released main revisions until service PRs are merged and released.

## PR235 diagnosis

Original frontend head: `e7172f061e5f12101900cd9fc6ad9b97bbce48b4`.
Run: https://github.com/vientofactory/LawCast-Frontend/actions/runs/47751179774

Default and framework-cloudflare each failed the same final action-coordinate assertion in `e2e/revision-workspace.spec.ts`; required-check failure was downstream aggregation, not a third independent defect.

The Cloudflare trace records the before coordinate as scroll2370/header65/action400.453125. After deferred fonts were released, it remained identical. After comparison clear restored focus, the immediate read saw scroll2370/header65/action416.453125: a16px transient after pane/style invalidation, not header-height compensation or the delayed-font guard. The test read focus completion before layout completion. The existing follow-up PR236 already waits for the same strict geometry invariant to settle.

Repair: backport only that existing final bounded `expect(...).toPass({timeout:5000})` wait into PR235. Preserve both <3px assertions, held-font coverage, focus verification, browser discovery, zero test retries and all production source. Full tracked pre-commit matrix must succeed before the signed commit. Compare pane switch code and retained trace separately from screenshots; no tolerance increase or skip is introduced.

## Backend

Version4.0.1, signed commit `448e734df995a7db756c455ce7ee58aec5401f9c`.
PR: https://github.com/vientofactory/LawCast-Backend/pull/265

Lint, TypeScript6/7/CI script checks, build,129 Jest suites/1721 tests and vendor3 passed after manifest/lock synchronization. This is a local backend result, not a production deploy.

## MCP approval

The user explicitly approved exact HomeChangeExample review and MCP refresh on2026-12-08. Only its source/findings digest changed in the trusted allowance set; no checker logic or other exception was loosened. Snapshot targets frontend4.1.1, MCP0.3.14.73 package tests, lint, typecheck, build and pack passed.

Signed commit `4f3e8006953f92861482e6de3b32ac25e9e3ec38`.
PR: https://github.com/vientofactory/lawcast-frontend-mcp/pull/13

Both authored commits were verified against primary fingerprint `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1` and signing subkey `04B8807C90356AD507038C9B5833CA6C4D52602A`. Saved remote PR title/body validation and GitHub commit-signature readback are mandatory.

## Verification evidence

Durable local logs and artifacts: `/private/tmp/lawcast-publication/`.
Earlier measured behavior and independent rollback: [implementation and verification](implementation-and-verification.md).

The records below distinguish observed results from pending remote checks. No pending or failed required gate authorizes a ready/merge transition.

## PR235 verified correction

Signed head `4e21af0b63e95b7768018764ec629c766d2433b8` passed the tracked24-suite/1582-case local gate (zero skips/unexpected/flaky/retries) and all28 remote checks. Previously failing default/framework-cloudflare and required checks are now SUCCESS. Run: https://github.com/vientofactory/LawCast-Frontend/actions/runs/47989148759. PGP/GitHub signature and saved PR title/body were revalidated.

## Frontend publication

Frontend4.1.1 signed head `5fb0ae5d9806f1c5f59d4ce9e31f653a4ba5070c` passed the exact staged tracked hook:25 suites,1650 cases, zero skipped/unexpected/flaky/test retries;78 unit cases also passed. Actual backend integration8 and separate contract fixture8 are distinct; both PWA runtimes and cross-engine mobile cases ran. Lint, both TypeScript checks, test-source checks and design CLI passed before staging. Hook execution used the new isolated snapshot runner.

PR: https://github.com/vientofactory/LawCast-Frontend/pull/237

The remote SHA matched, PGP primary/signing fingerprint matched and GitHub verification returned `verified=true, reason=valid`. The canonical template/title/body passed local and saved-remote validation. This is a main-targeted draft stacked above PR235/236; those existing PRs are not merged or replaced.

At this publication checkpoint, PR235's28 checks, backend265's4 checks and MCP13's4 checks are all SUCCESS. New PR237 CI has just started; consult its exact-head checks rather than treating earlier SHA results as current. All PRs remain draft. This record is a publication-time snapshot, not a production rollout assertion.

## Root notes and boundaries

Existing session101 reCAPTCHA notes, session102 PWA chronology and session103 investigation/implementation/publication notes are preserved in a separate root documentation PR. No service source or submodule pointer is staged in that root commit. Local service checkouts remain on feature heads, so root Git can show submodule pointer differences without any uncommitted service source.

Generated `tools/__pycache__/` files are excluded. Root main's service pointers remain unchanged until the owning service features are merged/released and a separate release-pointer PR is requested. No release tags, main pushes or deployment jobs are triggered by this publication task.
