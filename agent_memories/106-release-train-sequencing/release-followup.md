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
