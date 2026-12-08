# PR 237 shared UI gate repair

## Observed failure

Frontend PR237 at `5fb0ae5d9806f1c5f59d4ce9e31f653a4ba5070c` ran713 default cases in one worker. GitHub job147232178734 in run47993609758 was cancelled at its25-minute job limit after601 cases. Before cancellation, the complete `/license` responsive audit exceeded its360-second test timeout. Its uploaded evidence contains only the first320px PNG and a `page.evaluate` page/context-closed error, not a rendered overflow finding.

The test runner awaits font readiness across reloads. `frontend/src/lib/styles/pretendard.css:1` originally used public cdnjs WOFF2/WOFF resources for all nine weights. A stalled-CDN test initially passed on the developer Mac because installed local Pretendard masked remote loading. Disabling local fonts through Chromium's `CSS.setLocalFontsEnabled` reproduces the original stalled responsive audit (90-second regression timeout). Keeping that fault injection while serving identical font bytes locally completes all40 cases in15.8 seconds. The artifact does not establish the provider/network's precise historical outage mechanism; it establishes the external font-readiness dependency and its reproducible blocking behavior.

## Repair ownership and invariants

- Serve unmodified Pretendard1.3.9 subsets from `frontend/static/fonts/pretendard/1.3.9/`; retain all nine weights, both formats, local-font preference and `font-display: swap`. Preserve OFL license and original-byte SHA256 sums. No typeface redesign or added dependency resolver is required.
- Delegate the existing14 complete template audits to `playwright.templates.config.ts`, required through the existing dynamic matrix. Keep one worker and25-minute job budgets. Use an isolated local port4219 for that suite.
- Preserve all test cases and assertions. Real discovery comparison: baseline plus new regression714 = default700 + templates14; missing0, duplicate0, extra0. `npm run test:e2e` also executes templates explicitly.
- Update only the CSS source hash in MCP's59-component snapshot and version the local package0.3.15. Existing Svelte source hashes, palette, class catalog and protected review allowances remain unchanged. The prior UI loading/offline-layout edits are excluded from the PR worktrees.

## Validation in progress

The PR-only source copy passed default700 cases in10.4 minutes, templates14 in3.7 minutes, the stalled-CDN regression's40 cases, frontend79 Node tests and strict TypeScript/Svelte checks. MCP73 tests pass and the new bundled CLI accepts the exact PR candidate. These selected runs do not authorize a frontend commit: its tracked pre-commit hook is executing the full matrix on the exact staged source against local real backend `http://127.0.0.1:3001/api` (reported version4.0.1).

Publication worktrees are under `/Users/doyeonkim/.codex/worktrees/pr237-ci/lawcast-frontend` and `/Users/doyeonkim/.codex/worktrees/pr237-mcp/lawcast-frontend-mcp`. Owner approved CI-only commits/pushes to PR237 and its required MCP update. No merge, release, tag or deployment is requested. Final signatures, gate results, remote SHA/checks and rollback proof will be recorded after execution.

Evidence directory: `/private/tmp/lawcast-pr237-ci/`; retain failed attempts rather than replacing them with successful reports.

## Superseding combined-source validation

The earlier CI-only hook attempt failed the installed-home full responsive audit (699 passed, one failed), so it produced no commit. The owner's later request publishes all pending UI and CI changes together, with explicit conditional design/MCP approval. The combined exact staged source subsequently passed all26 required suites /1,710 cases, including that responsive case, real backend integration and both PWA runtimes. Frontend commit `cb5b971c15d2454e134494a3a5890c1d50642468` and MCP commit `fe3228896650a074a377674885ee6173a25c3ab4` supersede the unpublished0.3.15 candidate. See [combined publication proof](../106-release-train-sequencing/publication.md); earlier failures remain evidence rather than being relabeled as passes.
