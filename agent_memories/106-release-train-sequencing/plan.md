# Signed release-train sequencing

## Observed baseline (2026-12-08)

Live GitHub reads, rather than stale PR descriptions, established these refs:

- Root main `613552e83c7050b9bcbef0b236a0ba04924b45d4`: backend `ee583591`, frontend `76eeb356`, MCP `6a379faf`, semantic-search `4c0e9bbb`.
- Backend main 4.0.0; draft PR 265 `448e734d` prepares 4.0.1. Node 22/24 required checks were successful at that head.
- Frontend main 4.0.0; draft PRs 235 `4e21af0b`, 236 `0f364279`, 237 `5fb0ae5d`. PR 235 still declares 4.0.0, identical to main, so its required patch bump is not yet done. PRs 235/236 were green at the old heads; neither green run validates that future bump. PR 237's default UI job was cancelled, causing its required gate to fail.
- MCP main 0.3.9; draft PRs 11 `f0247e6b`, 12 `912fc538`, 13 `4f3e8006`. Their required checks were green at those exact heads.
- Root draft PR 102 `25f33e0e` held notes only. Its deployment jobs were skipped because it was a PR run, not a production push.
- No open semantic-search PR was returned. Renovate PRs target `dev` and are a separate release train.

The root main tree records all four current service-main heads, but this alone is not a fresh production health or Cloudflare deployment readback. Last observed main Actions runs succeeded. Capture fresh runtime release IDs before executing this plan.

## Nonlinear frontend history

PR 236 contains the initial header feature commit `e7172f06`, not the later PR 235 head `4e21af0b`. PR 237 contains PR 236 but also lacks that later test correction. The unique PR 235 change makes the original reading-position assertion wait for actual restored geometry; it must not be lost by merging only the newest PR.

MCP heads form a genuine chain: PR 11 is an ancestor of PR 12, which is an ancestor of PR 13. Preserve the original authored commits and signatures. Use signed non-fast-forward merge commits; do not squash, rebase or rewrite their SHAs.

## Publication before deployment

The owner's follow-up requests all meaningful pending source changes be committed and pushed before finalizing the roadmap. It also explicitly approves exact-source loading/offline review inventory updates, conditional on browser, complete responsive and whole-screen proof.

- Frontend candidate 4.1.2 combines the pending async loading feedback, offline panel/reader, original local Pretendard files and required template suite. MCP candidate 0.3.16 matches its exact sources and protected findings.
- Publish the final validated feature commit as a fast-forward update to existing frontend PR 237 and MCP PR 13, retaining their authored history. Update saved PR titles/bodies and validate their publication contract. Do not add another overlapping deployment PR just for the same cumulative source.
- Preserve the older CI-only worktrees and their evidence; they are not proof of the final combined tree and must not later overwrite the newer PR heads with their 0.3.15 candidate.
- Root PR 102 can carry the pending notes, public-key/signing policy and this roadmap. Keep source-owning submodule commits out of the root source diff.
- Generated Python bytecode is not source. Keep it ignored rather than publishing it.
- Do not stage working submodule pointers to unreleased feature heads. Root release-pointer PRs are prepared only after exact service main/release SHAs exist. A root worktree showing those newer feature HEADs is expected until release integration.

## Ordered merge and deployment gates

1. **Freeze and reconcile publication.** Record every PR's latest head, base, version, tarball checksum, source fingerprint, signer and required-check run. Verify the full primary identity per actual author. Keep drafts until exact-head checks and publication validation pass. No dependency-upgrade PR joins this train.
2. **Root PR 102: signing policy and notes.** Integrate with a maintainer-signed two-parent `--no-ff` commit. The root workflow currently deploys semantic-search and backend on every main push, even when this docs-only PR leaves pointers unchanged. Wait for that unchanged-version deployment and capability guard before the next root main push; do not describe its PR's skipped jobs as deployment proof.
3. **Backend PR 265: rate-window fix.** Validate the exact merge candidate, merge with maintainer PGP, verify parents and remote SHA, then create and verify the signed `backend-v4.0.1` tag and release. A service merge/release alone does not ship backend.
4. **New backend root-pointer PR.** Advance only backend to the verified release/main SHA; keep semantic-search at the approved served release. Verify root CI, merge the signed candidate and watch the resulting push run: semantic-search capability guard and deploy first, then backend deploy. Record runtime version/health, 429/Retry-After behavior, bounded counters and API request measurements. Block frontend production integration until this is healthy.
5. **MCP PR 11, then frontend PR 235.** First add a signed frontend patch bump from 4.0.0 to 4.0.1, refresh MCP PR 11 snapshot frontendVersion and regenerate its still-unreleased 0.3.12 consumer tarball/lockfile. Preserve original commits, re-review the source/package pair and rerun both complete gates. Then release verified MCP 0.3.12 and check frontend's pinned 0.3.12 tarball against that source. Revalidate the full frontend merge candidate, then merge header 4.0.1. Frontend main push deploys immediately; verify Actions plus the exact Cloudflare production SHA and header behavior before proceeding.
6. **MCP PR 12, then frontend PR 236.** Bring current main into the feature branches using signed merges, never by rewriting original commits. In frontend, explicitly verify PR 235's geometry correction is retained. Release MCP 0.3.13, validate frontend's matching tarball, rerun all owning gates and deploy frontend 4.1.0. Verify normal browser versus standalone behavior and user-selected offline storage, without persisting comments/authors/transmission requests.
7. **Updated MCP PR 13, then updated frontend PR 237.** Release the final matching MCP 0.3.16 and frontend 4.1.2 candidates only after the conditional review proof and complete unchanged staged-source gate pass. Do not publish unshipped intermediate 0.3.14/0.3.15 or frontend 4.1.1 releases merely because their metadata appeared in older drafts. Verify the local-font regression, every required template case, loading phases, reduced motion and Node/Cloudflare offline read/recovery. Rerun required GitHub checks on the pushed head; old green runs are not evidence for the new commit.
8. **Final root-pointer PR and inventory closure.** Record the exact released frontend and MCP main heads, retaining the already deployed backend/semantic heads. This root push triggers both backend deploy jobs again; serialize it and observe them. Verify root tree, service heads, tags, runtime identities, Pages deployment and saved PR/release bodies agree. Keep `dev` and shared branches. Do not clean up old branches or worktrees until all unique commits and preserved artifacts are accounted for.

## Merge-candidate invariants

Use `docs/publication-guidelines.md` as the canonical signed merge procedure. Repository settings currently allow merge commits, squash and rebase; the document change does not disable the latter methods remotely. Backend/frontend main use strict required checks with admin enforcement and no linear-history requirement. Root/MCP returned no classic branch-protection rule; rulesets were not inspected by that endpoint.

Create the two-parent maintainer-signed candidate with the current main first and reviewed PR head second. If branch protection needs checks on that exact signed SHA, publish/review the candidate through an approved feature/candidate PR and run the owning CI without changing protection. Never force-push main or use an unsigned platform merge as a substitute. After each main advance, bring it into later feature branches via signed merges, rerun the exact-source gates and refresh the release manifest.

## Stop and rollback conditions

The original upstream OFL license has one trailing space. The current lint/commit gate preserves its original bytes; the stricter canonical merged-tree `git diff --cached --check` must be resolved before frontend PR 237 integration, by preserving the legal text while normalizing that whitespace and rerunning the complete source gate. Do not ignore authored whitespace failures.

Stop on an unexpected head/base change, missing original signature, stale design snapshot, wrong tarball/source pair, any required suite failure, missing real-backend integration, lost index capability or deployment/runtime mismatch. Fix and rerun; do not skip cases, loosen assertions or promote an old run.

For each frontend deployment, verify hydration and primary controls in a fresh real browser and inspect immutable JS/CSS/font subresources for cached 404s. A successful Pages upload or ordinary curl response does not prove a fresh installed/browser client can use those assets. See the production-cache pitfall in [frontend notes](../repo/frontend-notes.md).

Record the currently served backend/semantic image SHAs and frontend deployment/cache version before each phase. Roll back with a maintainer-signed revert PR; merge reverts use an explicitly reviewed first-parent selection. Restore matching MCP snapshot/tarball/lockfile together. Frontend service-worker rollback requires a new forward cache version and actual installed-app recovery verification, not just redeploying an older HTML file. Preserve user-selected offline records and do not infer data rollback from a code rollback.

## Evidence location

Read-only GitHub snapshots: `/private/tmp/lawcast-deployment-roadmap/`.
Combined publication/gate evidence: `/private/tmp/lawcast-publish-all/`.
Earlier CI root cause and blocked commit: [PR 237 investigation](../105-pr237-shared-ui-ci/verification.md).
Final signatures, remote heads, publication URLs and exact gate outcomes are recorded separately after the publication operation; this plan does not claim a deployment occurred.
