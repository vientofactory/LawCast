# Documentation and attached-navigation release follow-up

## Reconciled starting state

The remote root main `0364259` records backend `123316f` (4.0.2), frontend `44350f2` (4.1.2), MCP `c4a1744` (0.3.16), and semantic-search `4c0e9bb` (3.1.3). The root push run 48208826349 completed both actual deployment jobs successfully. Cloudflare Pages production deployment `9332dc64-d051-4abe-9faa-b4568a3bbc94` serves frontend `44350f2386f51a2bf3ac2442a89f458a490128d5`. No earlier service release is missing from the deployed pointer set.

## Pending changes and preservation

The unique unpublished changes are the README/document-structure work and the attached comparison-navigation UI with its exact-source MCP snapshot. These are consolidated into owning service feature PRs. Existing local preflight worktrees remain preserved: their source is already in remote main or superseded by later hydration/font/design-package fixes. Do not reintroduce old 0.3.14/0.3.15 packages, pre-hydration responsive helpers, trailing font-license whitespace or old source snapshots merely to empty those worktrees. The history-navigation test edit already matches deployed main exactly. Renovate PRs targeting persistent dev are separate dependency work, not omitted deployment changes.

## Release sequence and gates

Target patches are MCP 0.3.17, backend 4.0.3, semantic-search 3.1.4 and frontend 4.1.3. Each source commit and two-parent merge candidate requires the approved maintainer OpenPGP primary fingerprint `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1`. Keep original source PRs and separate signed-candidate CI evidence. No force pushes, unsigned platform merges or protection changes are part of this work.

Frontend commits and the final merge candidate must pass the entire tracked pre-commit gate against an isolated real Nest backend at `http://127.0.0.1:3001/api`, copied SQLite data and dedicated Redis 6389. No notification/collection jobs run in that local integration process; user Redis 6379 and the original database are untouched. The broad optional Firefox comparison audit still has original-source axe crashes; retain those failures instead of claiming universal browser certification.

Publish signed service tags/releases, then advance all exact root pointers in one final PR. A frontend main push deploys Pages immediately. Root main push deploys semantic-search, enforces the served-index capability comparison, then deploys backend. Verify exact CI and production identities after both triggers; a PR's skipped deployment jobs are not production evidence.

## Evidence and final state

The local/remote inventories, source diffs, publication readbacks, signatures, complete gates and final deployment results are recorded under `/private/tmp/lawcast-deploy-current/`. Pending execution is not a deployment claim; this record will be updated with exact merged heads and observed deployment outcomes before final root publication.

## Verified service release heads

- `backend`: `123316fbcfe0072967012fb6d47b967f2a0487b7` -> `cd7d69c05d0e0b424716e6295ac091462b796468`; [backend-v4.0.3](https://github.com/vientofactory/LawCast-Backend/releases/tag/backend-v4.0.3).
- `semantic-search`: `4c0e9bbb2b4acec156230d2ae997ed11b07e97bd` -> `c2b2f9230c913b26a5af80d1ce392f3cbdc7db93`; [semantic-search-v3.1.4](https://github.com/vientofactory/semantic-search/releases/tag/semantic-search-v3.1.4).
- `frontend`: `44350f2386f51a2bf3ac2442a89f458a490128d5` -> `fb64589114fb4df29eb742467859239f6bc19c78`; [frontend-v4.1.3](https://github.com/vientofactory/LawCast-Frontend/releases/tag/frontend-v4.1.3).
- `frontend-mcp`: `c4a1744080b4c382c6541f680734b66f6b4e8924` -> `b6e141a6b8b6eedb32559e7c9ce760a0ee1d75f6`; [frontend-mcp-v0.3.17](https://github.com/vientofactory/lawcast-frontend-mcp/releases/tag/frontend-mcp-v0.3.17).

The frontend original and exact two-parent merge candidate each passed the complete tracked 26-suite/1739-test local gate with 8 actual-backend integration cases, zero skips/flakes/failures. The released MCP archive was rebuilt from its signed main tree and matched the frontend pin byte-for-byte. Owning source/candidate CI and signatures were independently verified. Frontend Pages deployment is checked at the exact frontend merge SHA. Backend/semantic-search production remains pending until this root pointer PR is integrated and its push deployment jobs finish; final remote execution evidence is retained externally instead of creating another deployment merely to update this note.

## Root candidate health fixture failure

The first root signed candidate PR111 (`6d1bf3cd7c9b70ac411d70075ab264f9a31501ae`) failed CI48276765499 on Node22: the coalescing-only Ollama test expected one server probe but observed zero. Its80ms deadline can expire before the loopback request reaches the fixture under CI startup load. It was not merged or reported as success. Backend PR272 and signed candidate PR273 separate coalescing from deadline measurement: a real HTTP503 under the production2000ms budget must be shared by16 callers and followed by forced recovery. Existing hang/trickle80ms, elapsed800ms, closed-connection and generation-isolation assertions remain unchanged, with no retry/skip/runtime budget change.

Both backend source and merged tree passed129 suites/1721 tests with coverage, lint, strict checks and build; exact Node22/24 CI passed. The replacement backend release is [backend-v4.0.4](https://github.com/vientofactory/LawCast-Backend/releases/tag/backend-v4.0.4) at `bb6b2b4672d9a49f2667d7303cf30dd6231b69da`, superseding the prepared4.0.3 pointer `cd7d69c05d0e0b424716e6295ac091462b796468` before production deployment. The failed root candidate remains preserved for evidence; the new candidate is validated independently.
