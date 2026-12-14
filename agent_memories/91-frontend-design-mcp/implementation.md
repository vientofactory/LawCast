# Frontend Design Guardrail MCP

## Ownership and source precedence

`frontend-mcp/` is an independent Node ESM stdio MCP server, registered as a root submodule with origin `https://github.com/vientofactory/lawcast-frontend-mcp.git`. It is tooling, not a production service: existing service-only CI/deploy checkout lists remain unchanged.

The frontend 3.2.0 snapshot includes shared CSS, 53 components, layout/theme and lifecycle helpers. Per-source SHA-256 and the combined fingerprint, not only Git HEAD, identify the actual checkout. The old frontend exploration document contains legacy Svelte information; current source, `repo/frontend-notes.md` and `65-ui-layout-redesign/` supersede it.

## Guardrails and limits

Tools expose tokens/classes/patterns/rules, exact component reference source, shared CSS declarations and AST-based Svelte review. Resources and a reusable prompt guide pre-change inspection. The CLI uses exit 1 for violations and exit 2 for manual review/input errors. MCP alone is advisory; no frontend CI/client configuration is silently changed.

Shared classes distinguish actual CSS definitions from observed markup hooks. Existing decorations/legacy implementations are reference data, not permission to add new exceptions. Runtime styling/spreads and custom CSS require independent review. Keep light/dark, keyboard/focus, 320px, 200% text, reduced motion and state-matrix browser acceptance separate from static checks.

## Verification and rollback

`frontend-mcp/test/` exercises rules, provenance, CLI exits and real SDK stdio discovery/calls/resources/prompts. `frontend-mcp/verification/VERIFICATION.txt` records literal baseline/modified/rollback results. The guarded executable rollback restores only a separate demo copy, never the actual frontend or the retained modified fixture.

Regenerate with `npm run snapshot -- ../frontend`, review snapshot/policy diffs and run format/lint/test. No production deployment is part of this work. Existing root memory/frontend pointer changes were preserved separately.

## Published bootstrap

The GPG-signed initial commit is `3f0ac386364eb8c82a8eda007a89c17b734f7e3d`. The empty remote was bootstrapped on the feature branch, then that first default branch was renamed to `main`; no existing shared history was overwritten. GitHub Actions run `45120382170` passed Node 22/24 lint/tests/audit. The root `.gitmodules` and gitlink are staged, not committed or pushed, keeping the owner's pre-existing root documentation commit and uncommitted memory/frontend pointer changes out of publication.

Local proof passes 31 MCP tests, frontend lint/check, backend lint/type/build and 105 suites/1,419 tests, semantic ruff and 421 tests, and the root guideline checker. Initial sandbox socket failures were rerun unchanged with loopback access. No frontend/backend/semantic tracked source was modified.

## TypeScript refactor

The follow-up keeps the MCP protocol, snapshots, rule results and CLI exit codes unchanged while moving implementation, scripts and tests into strict TypeScript. `tsconfig.json` builds NodeNext ESM into ignored `dist/`; npm's prepare hook builds on installation, and pretest rebuilds before running compiled tests. The four original server/CLI/script JavaScript paths remain thin launchers so existing MCP client commands keep working. Snapshot asset paths resolve from compiled module locations, not the process working directory.

Explicit snapshot/policy/finding/result types and Svelte's AST types replace implicit JavaScript shapes. Node/TypeScript dependencies are development-only; no runtime transpiler is added. CI now includes typechecking. README retains installation, client wiring, interfaces, CLI exits and development commands, linking detailed analysis rather than repeating it.

Baseline: 31 tests pass. Modified: 32 pass, including a real stdio launch from an unrelated working directory. Shared snapshot regeneration is byte-identical. Full-tree original/modified archives, diff and a guarded independent-copy rollback are stored locally in `_workspace/frontend-mcp-typescript/`. No release, commit or remote push is included in this follow-up.

## Main PR required-check workflow

The existing MCP workflow now runs for PRs targeting main and main pushes, without path-based omissions. Node 22/24 retain npm 11.13.0 locked installation, type/format checks, build-through-pretest, the full MCP tests and high-severity production dependency auditing. Matrix fail-fast is disabled; concurrency cancels superseded runs and job timeouts bound execution.

The stable `Required checks` job always evaluates the matrix result and passes only for `success`, rejecting failure/cancelled/skipped/empty states. Repository main branch protection must select that check to enforce merge blocking; no remote rule/settings changes or push are included in this request. The README documents this distinction.

Local proof includes actionlint 1.7.7, YAML contract controls against baseline/modified/restored copies, all five gate-result cases, type/format checks and 32 passing tests. Original hash, modified workflow, diff, literal commands/results and guarded independent-copy rollback live in `_workspace/frontend-mcp-ci/`.

## Root repository integration

MCP PR #1 merged at `798f8d021aa4e16d218da845e223f9f15e8b2e9a`; the root gitlink records that main commit rather than a feature-only SHA. The existing frontend checkout `139f664caf9d46af45694462ee718071e4563804` is byte-for-byte tree-equivalent to merged main `ad945b84d789b39ad2637967ba139a3b6ba0bb44`, so the root records the latter. Frontend dev fast-forwards to that main commit; the original feature branch is retained. MCP remains on a local integration branch at its merged main commit.

At the owner's request, the root README now lists the MCP development-tool submodule, links its detailed documentation, and includes npm installation and stdio startup/client guidance without adding it to production Compose or deployment. The root commit also includes existing memory index entries, sessions 90/91 and the previously staged submodule registration. Existing root deployment-trigger documentation is already tree-equivalent on origin/main and stays intact; the original local documentation commit remains on its original docs branch. No PR merge or production deployment is requested here.

Root precommit checks pass frontend lint/check, backend lint/type/build and 105 suites/1,419 tests, semantic ruff and 421 tests, MCP type/format and 32 tests, and the repository guideline checker. The pre-existing unsigned, tree-equivalent documentation-only commit is not republished: the integration branch starts from origin/main and consolidates all pending root changes into a new signed commit, while docs/deploy-trigger-guidance retains that original commit.


## Unified list and icon contract (2026-11-27, local changes)

The owner requested neutral, unadorned list titles and one interaction treatment across all lists, superseding the earlier underlined/colored title pattern. Frontend destinations now share `lc-list-link`, `lc-list-title` and `lc-flat-list-row`; separate timeline/comparison/download actions remain independent anchors or buttons. Hover and focus highlight one neutral row surface without recoloring/underlining the title. Focus outlines and 44px link targets remain.

The preceding FontAwesome backplate removal is included in the regenerated MCP snapshot. New `list-interaction` and `icon-backplate` rules reject title decoration/interaction overrides and icon-only plates without rejecting text status badges or button targets. Snapshots now include every Svelte route as well as shared components/CSS, so the change feed and semantic/announcement list examples are no longer absent. Source hashes are authoritative for local, uncommitted changes; a Git commit alone does not identify the working-source snapshot.

Regression evidence is in `/private/tmp/lawcast-list-system/VERIFICATION.txt`; previous icon/change-navigation work remains uncommitted and untouched beyond the requested list-style consolidation. No deployment or release is part of this change.

## Rule-based live validation (2026-12-12, local)

MCP 0.4.0 removes whole-snapshot fingerprint/version equality from `checkProject`. The existing Svelte compiler/PostCSS/AST rules now receive the current checkout's CSS/token inventory, including section-frame analysis. Fingerprints remain evidence identifiers. `LAWCAST_FRONTEND_ROOT` configures a read-only live root for tools/resources; each request rereads source, and `review_project` checks every Svelte file under `src`. Bundled references remain available without configuration, but whole-project MCP review requires an explicit root. CLI `--project` needs no baseline file when no exemptions are needed.

Trusted allowance records still authenticate against the separately bundled original hash/findings digest. Current diagnostics may consume only the same per-file rule/severity/message/fix occurrence budget; harmless edits and line shifts do not require snapshot refresh. Resolved findings/deleted files no longer fail for unused allowances. Additional occurrences, changed diagnostics, forged local approvals and section-divider errors still fail. This is lint-debt tracking, not renewed visual approval.

The frontend's vendored MCP dependency is updated to 0.4.0 (frontend 4.2.1); changing only the tooling checkout would leave `npm run check:design` on the old implementation. Both lockfiles were refreshed through actual offline installation with cached npm 11.13.0.

Verification: 77 MCP tests, actual SDK stdio calls against the current frontend's 82 Svelte files (zero errors, 444 review findings within 57 trusted file budgets), negative-control rejection, frontend ESLint and type checks. The real local mock-backed frontend home page passed the MCP-returned browser layout function at 390x844 and 1440x900 in both themes, with HTTP200 and zero page errors. These four states are smoke coverage, not the fixed 40-case responsive matrix or complete Playwright commit gate. No commit, publication or deployment is included. Raw evidence and isolated rollback copies are under ignored `_workspace/mcp-rule-check/`.

## Mechanical and agent review boundaries (2026-12-12, local follow-up)

MCP 0.5.0 shares one CSS declaration inspector across standalone CSS, Svelte local styles and literal inline styles. Project mode covers all 82 Svelte and three CSS files. Semantic token definitions are review decisions rather than consumer raw-color errors; token-only color-mix expressions are recognized. Pre-existing shared CSS diagnostics are exposed as declaration-scoped migration debt in `css-debt.json`, not new design approval. Selector/at-rule/property/value/importance identities and occurrence counts prevent new declarations or duplicates from borrowing that debt budget. Current inventory: 236 shared CSS error diagnostics and 106 review diagnostics, plus the previously approved 444 Svelte review diagnostics. No frontend CSS was changed to hide or repair unrelated legacy design debt.

Inherited Svelte review also requires the normalized syntax fingerprint in `review-subjects.json`, independently of snapshot refresh. Line offsets, comments and syntactic formatting trivia are ignored; actual CSS, expression and rendered-text changes invalidate inherited review. Significant whitespace inside element content remains part of the subject. The original `AIBriefingCard` `width: 99999px` reproduction now returns a pending review even though its five diagnostics remain identical.

Project results distinguish mechanicalPassed, activeFindings, legacyDebt, source-bound reviewTasks/requiredChecks, reviewComplete and approvalStatus. Tasks group by affected file/rule instead of repeating the entire global checklist for every diagnostic. MCP evidence inputs and CLI --evidence accept task/subject IDs, agent conclusion/rationale and real in-root artifact paths/SHA256s. Missing/escaped/stale/duplicate/hash-mismatched/fake-format submissions fail validation. Artifact hashes prove file integrity only, not test-runner provenance or subjective UI quality. Valid evidence becomes submitted and never auto-approves a pending task; independent review and existing protected gates remain mandatory. A JSON passed:true claim alone cannot close review.

Eight added regression tests plus expanded real-stdio coverage bring the MCP suite to 85 passes. The installed frontend bundle is updated to 0.5.0 (frontend 4.2.2), and actual SDK checks cover all 85 source files, activeErrors=0, inherited review subjects, exposed legacy debt and both Svelte/CSS negative controls. Frontend type checks, ESLint, check:design and 100 pure Node tests pass. Raw evidence and independent-copy rollback live under ignored `_workspace/mcp-balanced-review/`. No commit, remote publication or deployment is included; the full frontend test:e2e:all commit gate remains separate.

The installed MCP responsive runner completed all 40 fixed home-page cases in Chromium against the mock-backed local frontend, using the existing hydration wrapper after every reload. Both themes, phone/tablet/desktop, breakpoint neighbors, landscape and enlarged root text passed geometry checks with zero page errors; six complete representative screenshots were visually inspected on the same source. The first browser invocation completed 40 cases but its final zsh status-variable assignment failed; the corrected shell wrapper reran the full unchanged matrix to exit 0. This is home geometry/visual evidence, not all-route, all-state, cross-engine or real-backend integration coverage.


## Full design-debt inventory and Tailwind parity (2026-12-12)

See [the complete audit](design-debt-audit.md) for all 85 Svelte/CSS files, supplementary standalone/runtime consumers, priorities and remaining ownership work. MCP 0.6.0 retains the current `codex/rule-based-validation` branch and adds one shared utility inspector for markup and CSS `@apply`, including v4 functional token shorthand, variants and importance. Project output exposes source counts and per-rule total/active/legacy counts without renewing legacy approvals. Eight new regressions include real stdio and project rejection controls; all 93 MCP tests pass.

Frontend follow-up is on `codex/design-debt-audit`, retaining the earlier package changes. Existing tokens replace five raw switch colors and the thumb shadow; three unconsumed retired list-link rules are removed. No Svelte markup, geometry, handlers or API behavior changed. The installed 0.6.0 bundle and lock integrity match the working MCP. Existing diagnoses fall from 786 to 780; changed app CSS deliberately leaves two independent review tasks open. No approval catalog or snapshot was refreshed. Local rollback restores a separate copy and its 85-test baseline while keeping working sources modified.

Frontend checks, ESLint, 100 pure tests and 26 switch/webhook browser cases pass. The complete template matrix passes twice (16 tests/640 cases); the second run retains all PNGs outside Playwright's default cleanup path and all hashes verify. Home/webhook light/dark phone/tablet/desktop screenshots were inspected. Full commit gate still exits 1 at two independent CSS tasks, before later Playwright/live-backend stages. The existing long-lived MCP connector remains on old implementation behavior; reconnect it to load 0.6.0. Full audit/evidence disclose both boundaries, prior failed test-only probes and output-retention rerun.


## Draft PR publication (2026-12-12)

MCP [PR #22](https://github.com/vientofactory/lawcast-frontend-mcp/pull/22) targets main from the existing `codex/rule-based-validation` branch. Head `be453965709417b23c2dd58a7cbe4f85db9e76df` is signed by approved maintainer primary `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1`, signing subkey `04B8807C90356AD507038C9B5833CA6C4D52602A`. Remote SHA, saved main target/draft state and title/body validation were verified. Local strict types, formatting, 105 tests, root guidelines and runtime dependency audit pass. [Exact-head CI](https://github.com/vientofactory/lawcast-frontend-mcp/actions/runs/48957755099) passes Node 22/24, Required checks and GitGuardian checks. PR remains draft for review; no main merge or deployment occurred.

Frontend publication remains blocked before commit: the latest complete gate command passes 100 pure tests, then exits 1 on four independent CSS/Header review tasks, before the full Playwright/live-backend stages. The maintainer's independent review approval was requested rather than assumed. No frontend commit/PR was created, and no hook or approval-catalog bypass was used. Publication files and saved readback evidence are under `_workspace/publication-design-mcp/`.


## Independent review and frontend PR publication (2026-12-12)

The separate read-only reviewer accepted the exact four CSS/Header delta tasks and independently ran 44 browser tests and 107 MCP tests. The tracked review record is `frontend-mcp/docs/reviews/frontend-cursor-2026-12-12.md`; it is agent review, not human UI approval. MCP 0.7.1 permits only explicit trusted hash variants and retains original subjects and finding budgets. Only app.css and Header subjects were added. No snapshot, CSS debt or allowance budget was regenerated. The earlier four-task publication blocker above is resolved for these exact source hashes.

MCP PR #22 now has signed head `320e31955fa690fc87dcd8229733b33c83e98d46`; Node 22/24 and Required checks pass in run 48962408453. Frontend [Draft PR #248](https://github.com/vientofactory/LawCast-Frontend/pull/248) targets main at signed head `614900336ad55e388fefd6dfacb7cf6951156f52`. Both signatures identify approved primary `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1`. Publication title/body checks passed before submission and on saved readback.

The real frontend pre-commit hook ran the complete unchanged staged tree: 100 pure tests, design gate and all 26 Playwright suites, 2,052 passing tests with zero failures, flakes or skips. Both PWA runtimes and eight actual backend integration tests passed. The backend target was `http://127.0.0.1:3099/api`, actual Nest AppModule with a separate consistent SQLite copy and temporary Redis, collectors and external providers disabled. This is not production bootstrap or external-provider coverage. Only the owned API and Redis processes were stopped afterward. Original backend database and user services were untouched. Frontend types, ESLint and root guidelines passed. Both service worktrees are clean; root/backend unrelated work is preserved. No merge, release, deployment or root pointer commit was performed.

The inherited 320px/200% home AI-summary narrow wrapping remains a nonblocking separate readability investigation. Raw publication, gate reports and isolated archive rollback proof are under ignored `_workspace/independent-pr/`; no database/runtime artifacts are published.

## Reviewed release integration (2026-12-15 JST)

Frontend [PR248](https://github.com/vientofactory/LawCast-Frontend/pull/248) and MCP [PR22](https://github.com/vientofactory/lawcast-frontend-mcp/pull/22) were reviewed without a new blocking finding. Every original commit retains its approved maintainer OpenPGP signature. The user explicitly approved promoting only CI-passing signed merge candidates while retaining branch protection. Candidate PR251 and PR23 tested the exact two-parent merge SHAs before promotion; no platform merge, force push or protection change was used.

- Frontend release `frontend-v4.2.5`: `9d92937d0be670a01befb5e8a5eff5803fd77eba`, parents `baf6b5b82df4e7869a8ad32ce91f4e3cfd6d5d6a` / `faf74b94b0c87ab6d0bfad8fa0586323066b66ec`.
- MCP release `frontend-mcp-v0.7.4`: `43cec100d596d16381abac83a320178d62ab54da`, parents `b8505ef5a0b392103381c02865bfc66d68de0538` / `3b3794d3d9180f4e998425f6c7dd993b643302ca`.
- Both merge commits and signed tags identify primary `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1` and signing subkey `04B8807C90356AD507038C9B5833CA6C4D52602A`; remote main/tag object readbacks match local verified objects. Both local persistent dev branches were fast-forwarded, then npm11 installation left manifests/lockfiles unchanged.

The complete staged frontend pre-commit gate passes all 26 suites and 2,052 tests, including both PWA runtimes and eight real local Nest API integration cases. Local dependencies were clean-installed with npm11; lint, both compiler checks, build and runtime audit pass. The independent SQLite/Redis/API processes belonged to this task; external collectors/providers were disabled. After the API listener closed on TERM, a retained Redis reconnection handle required KILL of that owned process only. Production services and the background observer were untouched.

[Frontend candidate CI](https://github.com/vientofactory/LawCast-Frontend/actions/runs/49310056561) initially hit the 25-minute job timeout while Ubuntu APT installation stalled, before running its Cloudflare-challenge tests. Re-running failed jobs on the identical SHA passed all remaining tests and the required check. Source, tests, protection and timeout configuration were unchanged. MCP passes strict types, formatting and 134 tests; its [main Node22/24 CI](https://github.com/vientofactory/lawcast-frontend-mcp/actions/runs/49301961506) succeeds. The freshly packed MCP package has all 69 files byte-identical to the frontend's vendored 0.7.4 archive.

[Production Pages deployment CI](https://github.com/vientofactory/LawCast-Frontend/actions/runs/49317510744) succeeds. Cloudflare canonical production deployment `d2f170f5-fd99-4b8d-ba72-44508e366454` records the exact frontend merge SHA, main branch and clean source. Production binding names remain unchanged. All eight existing read-only browser integration tests pass against `https://law.viento.me` in desktop/touch Chromium. Home, notice list, version, health and offline URLs return HTTP200. The actual offline style blocks match source; full HTML has expected Cloudflare analytics/JavaScript-detection additions, so full response byte identity is not claimed. Main push regression CI is separately observable at [run49317510772](https://github.com/vientofactory/LawCast-Frontend/actions/runs/49317510772).

Previous frontend/MCP targets remain `baf6b5b82df4e7869a8ad32ce91f4e3cfd6d5d6a` / `b8505ef5a0b392103381c02865bfc66d68de0538`; previous Pages production deployment is `9627eded-df68-4700-9100-41d67fae3149`. Independent snapshot rollback restores both source versions and the complete baseline digest. Its first macOS tar attempt included AppleDouble metadata; rebuilding archives with standard Python tarfile eliminates those non-source entries and the repeated comparison passes. Working repositories retain released changes; production rollback was not run.

Root reconciliation includes all previously pending guideline, memory/index and observation notes with the two released pointers. Backend remains released `bb6b2b4672d9a49f2667d7303cf30dd6231b69da`; semantic-search remains `c2b2f9230c913b26a5af80d1ce392f3cbdc7db93`. Backend PR274 remains unmerged/HOLD and the observer continues healthy. The mandatory workspace-wide script reports pre-existing dirty, inaccessible and unborn historical checkouts outside these clean service trees. Those unrelated paths are preserved, not reset, pruned or deleted. Complete per-path output, literal test commands/results, source archives, hashes and copy-only rollback are under ignored `_workspace/frontend-mcp-merge-20261214/`.
