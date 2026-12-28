# AGENTS.md — LawCast Project Guidelines for Coding Agents

> **This file is the single source of truth for all coding agents** (GitHub Copilot, Claude Code, Codebuff, Cursor, etc.).
> Every agent MUST read this file before making any code change in this repository.

---

## 1. Project Overview

LawCast is a self-hosted platform that collects Korean National Assembly legislative notices (입법예고) and provides Discord webhook notifications and a web UI.

### Tech Stack

| Layer          | Technology                                                   |
| -------------- | ------------------------------------------------------------ |
| Backend        | NestJS 12.x, TypeORM 1.x, SQLite (better-sqlite3), Redis (Keyv 6), Jest     |
| Frontend       | SvelteKit 3.x, Svelte 5.x, Tailwind CSS v4, FontAwesome v7   |
| Infrastructure | Docker Compose, Cloudflare (frontend), Ollama (AI summaries) |

### Repository Structure

- **Root**: Orchestration layer (docker-compose, deploy scripts)
- **`backend/`**: NestJS API server (submodule)
- **`frontend/`**: SvelteKit web app (submodule)
- **`embedding-map/`**: Embedding-map visualization tool. **Not a submodule** — an independent sibling checkout at the same path, ignored by this repo and versioned in its own repository (`vientofactory/embedding-map`), which has no CI or deploy role
- **`agent_memories/`**: Agent exploration notes, bug findings, implementation plans
  - `01-project-exploration-and-discussion-plan/`: Architecture exploration + discussion system plan
  - `02-security-bugs-and-pagination/`: Security audits, bug investigations, pagination plans
  - `03-quote-notification-plan/`: Quote notification system implementation plan
  - `repo/`: Cross-cutting testing notes shared across all agents

---

## 2. Mandatory: Read Agent Memories First

**Before making any non-trivial code change**, agents MUST read the relevant notes in `agent_memories/`:

1. **Always read**: `agent_memories/README.md` (index of all notes)
2. **For backend work**: `agent_memories/repo/backend-testing-notes.md`
3. **For frontend work**: `agent_memories/repo/frontend-notes.md`
4. **For architecture context**: `agent_memories/01-project-exploration-and-discussion-plan/lawcast-backend-exploration.md` and `lawcast-frontend-exploration.md`
5. **For security/pagination context**: `agent_memories/02-security-bugs-and-pagination/` files
6. **For discussion/notification context**: `agent_memories/03-quote-notification-plan/plan.md`

These notes contain **critical findings** from prior agent sessions including production bugs, security vulnerabilities, and architectural decisions. Ignoring them will result in regressions.

---

## 3. Agent Memory Writing Structure

### When to Create a New Memory

Create a new agent memory file when **any** of the following is true:

| Situation                                                 | Where                                                    | Example                                |
| --------------------------------------------------------- | -------------------------------------------------------- | -------------------------------------- |
| Found a production bug or root cause                      | `XX-security-bugs-and-pagination/` or new session folder | `bug-investigation-findings.md`        |
| Completed a security or performance audit                 | `XX-security-bugs-and-pagination/` or new session folder | `security-audit-unbounded-requests.md` |
| Designed an implementation plan for a new feature         | New session folder                                       | `plan.md`                              |
| Explored project architecture and gathered context        | New session folder                                       | `lawcast-backend-exploration.md`       |
| Discovered a cross-cutting pitfall all agents should know | `repo/`                                                  | `backend-testing-notes.md`             |

**Do NOT create a memory when:**

- A code comment or TODO in the source file is sufficient
- The finding is a trivial typo or formatting fix
- The information is already covered by an existing memory file (update it instead)

### Folder Naming Rules

Session folders follow this pattern:

```
{NN}-{descriptive-english-name}/
```

- **`NN`**: Two-digit zero-padded sequence number (e.g., `01`, `02`, `03`)
- **`descriptive-english-name`**: Lowercase kebab-case describing the session topic
- Max ~5 words; be specific but concise

**Examples:**
| Good | Bad |
|---------|--------|
| `01-project-exploration-and-discussion-plan/` | `notes/` |
| `02-security-bugs-and-pagination/` | `temp/` |
| `03-quote-notification-plan/` | `copilot-session-2026-09-14/` |
| `04-api-rate-limiting/` | `backend/` (conflicts with real backend dir) |

**`repo/` folder**: Reserved for cross-cutting notes that apply to ALL agents regardless of session. Never create numbered subfolders inside `repo/`.

### File Naming

- Format: `kebab-case-english.md` (e.g., `pagination-implementation-plan.md`)
- One topic per file; split if a file exceeds ~500 lines
- Place session-specific notes in the appropriate session folder under `agent_memories/`
- Place cross-cutting notes in `agent_memories/repo/`

### Document Structure

````markdown
# Title (H1 — single topic)

## Section (H2 — major divisions)

### Subsection (H3 — detailed points)

**Bold emphasis** for critical/urgent findings.

- Bullet points for lists
- `backtick` for file paths, function names, variables

```typescript
// Code blocks for examples
```

| Table | For structured data |
| ----- | ------------------- |

````

### Key Rules
- **H1 title**: One per file, describing the single topic
- **H2/H3 sections**: Logical grouping of findings
- **File paths**: Use relative paths from repo root (e.g., `backend/src/modules/...`)
- **Language**: Technical docs in English; user-facing descriptions may use Korean
- **Importance markers**: `**CRITICAL**`, `**URGENT**`, `**HIGH**`, `**MEDIUM**`, `**LOW**`
- **Cross-references**: Link to related files and sections explicitly
- **Evidence trails**: Include line numbers and code snippets for bug findings

---

## 4. Backend Coding Conventions (`backend/`)

### File & Folder Naming
- **Modules**: `backend/src/modules/{feature-name}/` (e.g., `discussions/`, `notification/`)
- **Entities**: `{entity-name}.entity.ts` (e.g., `discussion-thread.entity.ts`)
- **Services**: `{feature-name}.service.ts` (e.g., `discussions.service.ts`)
- **Controllers**: `{feature-name}.controller.ts` or `api.controller.ts`
- **DTOs**: `dto/{action-name}.dto.ts` (e.g., `create-thread.dto.ts`)
- **Migrations**: `YYYYMMDDHHMM-description.migration.ts` (e.g., `202609080001-add-indexes.migration.ts`)
- **Utilities**: `{utility-name}.util.ts` (e.g., `ip-masking.util.ts`)
- **Tests**: `{filename}.spec.ts` (co-located or in `test/`)

### Code Style
- **Module system**: CommonJS (`require`/`module.exports`)
- **Prettier**: `singleQuote: true`, `trailingComma: "all"`, 2-space indent
- **TypeScript**: `strictNullChecks: false`, `noImplicitAny: false`, ES2023 target
- **Decorators**: NestJS standard (`@Injectable()`, `@InjectRepository()`, etc.)
- **DI pattern**: Constructor injection with `@InjectRepository()` for TypeORM
- **Error handling**: NestJS exceptions (`NotFoundException`, `BadRequestException`, `UnauthorizedException`)
- **Transactions**: `DataSource.transaction(async (manager) => { ... })`

### Comment Format (English Only)

**Every comment and docstring MUST be written in English — never mix Korean into English
comments, and never leave an explanatory clause un-translated.** This covers `//`, `/* */`,
`/** */` JSDoc blocks, Python docstrings and `#` comments, CSS comments, HTML/Svelte comments and
YAML/shell comments in all three submodules. The rule is machine-checked from the repo root:

```bash
python3 tools/check-agent-guidelines.py     # exit 1 on any C1/T1/T2/E1 violation (comments, test titles, emojis)
```

`tools/check-agent-guidelines.py` is the recommended checker: C1 covers this
comment rule (superset of the legacy `tools/check-comment-language.py`), T1
covers test-description language, and E1 covers emojis in comments.

- Write the explanation in English. A Korean sentence, fragment or aside inside a comment is a
  violation even when the rest of the comment is English.
- **Only exception — cited literals.** A value that exists verbatim in the code, the data or the
  UI may appear in Korean when it is quoted: an identifier or enum value, a DB column value, a
  Notion property name, a corpus sample, or a user-facing label. Quote it with backticks
  (`` `제안이유` ``) or quotation marks (`"안건정보가 없습니다"`). Quoting marks it as data instead of
  prose and is what the checker accepts.
- **User-facing text is not a comment** and stays Korean: UI strings, API error messages, i18n
  copy, and fixture data. Never translate them.
- **Test descriptions are English ONLY.** `describe(...)` / `it(...)` / `test(...)` titles, including
  unit tests, Jest specs, and Playwright e2e specs, MUST be written in English. Korean may appear
  only as a quoted literal copied from the code, the data, or the UI (same quoting rule as
  comments). Fixture data, request payloads, and `expect(...)` values stay in their original
  language and are not translated.

```typescript
/**
 * Brief description of the method's purpose.
 * Detailed explanation of behavior when non-obvious.
 */
async myMethod(): Promise<Result> {
  // Inline comments explain WHY, not WHAT
  // `proposalReason` (`제안이유`) is matched through the FTS index, so the
  // keyword the reader sees in the UI resolves to the archived column.
  // TODO: prefix known issues with TODO:
}
```

Wrong: `// 제안이유는 FTS 인덱스로 매칭된다` / `// 제안이유 is matched, LIKE 폴백으로도 찾는다`

Right: `` // `proposalReason` (`제안이유`) is matched through the FTS index, with a LIKE fallback ``

### Naming Conventions

- **Classes**: PascalCase (`DiscussionsService`, `IpMaskingUtil`)
- **Methods**: camelCase (`getThreadDetail`, `createThread`, `addComment`)
- **Variables**: camelCase (`savedComment`, `nextSequence`)
- **Constants**: UPPER_SNAKE_CASE (`NOTICE_LIFECYCLE_STATUS`, `CHANGE_EVENT_TYPE`)
- **Interface names**: No `I` prefix for internal types (e.g., `SanitizedComment` not `ISanitizedComment`)
- **Entity fields**: camelCase in TS, snake_case in DB (TypeORM handles mapping)
- **Unused params**: Prefix with `_` (eslint enforced)

### Testing

- Jest configuration lives in `backend/jest.config.cjs`. Node 24 uses native ESM VM loading; Node 22 uses the test-only Babel compatibility transform. Do not remove either runtime's tests to hide an ESM loading failure.
- TypeScript 6 remains the compiler API for Nest/ts-jest; TypeScript 7 is installed as `typescript-native` for the explicit native check. Keep both checks.
- Framework: Jest (run with `cd backend && npm test`)
- Mock pattern: `jest.fn()` with explicit method names matching the real service
- Run specific tests: `npm test -- --testPathPatterns=discussions`
- Run in band: `npm test -- --runInBand`
- **Test descriptions in English ONLY**: `describe(...)` / `it(...)` titles MUST be English; cite Korean
  domain values only as quoted literals, e.g. `it('treats both NSM `발의` and LIKMS `접수` as pending-like')`.
  Fully Korean titles are violations and MUST be rewritten.
- **Critical**: When adding methods to services (e.g., `CacheService`), update ALL test mocks immediately

---

## 5. Frontend Coding Conventions (`frontend/`)

### File & Folder Naming

- **Routes**: `frontend/src/routes/{path}/+page.svelte` and `+page.server.ts`
- **Components**: `frontend/src/lib/components/{FeatureName}.svelte` (PascalCase)
- **Feature components**: `frontend/src/lib/components/{feature}/` subfolder
- **Lib utilities**: `frontend/src/lib/api/client.ts`, `frontend/src/lib/types/api.ts`
- **Styles**: `frontend/src/app.css` (Tailwind base)
- **Tests**: `frontend/e2e/{feature}.spec.ts` (Playwright)

### Code Style

- **Module system**: ES modules (`import`/`export`)
- **Prettier**: `useTabs: true`, `singleQuote: true`, `trailingComma: "none"`, `printWidth: 100`
- **Indentation**: Tabs (NOT spaces)
- **TypeScript**: Strict mode enabled
- **Svelte**: Svelte 5 with runes mode (`$state`, `$derived`, `$effect`)

### Svelte Component Patterns

```svelte
<script lang="ts">
  // Props with $state rune
  let { isOpen, onClose }: { isOpen: boolean; onClose: () => void } = $props();

  // Derived state with $derived
  let isReady = $derived(someCondition && anotherCondition);

  // Side effects with $effect
  $effect(() => {
    // react to state changes
  });
</script>

{#if isReady}
  <div class="lc-panel-card">Content</div>
{/if}
```

### Styling Conventions

- **Utility-first**: Tailwind CSS classes
- **Custom prefix**: `lc-` prefix for custom component classes (e.g., `lc-button-primary`, `lc-text-primary`)
- **CSS variables**: `--lc-*` namespace (e.g., `--lc-text-primary`, `--lc-surface-primary`)
- **Dark mode**: `html[data-theme='dark']` selector
- **Border radius**: Custom override — all `rounded-*` resolves to `0.5rem`
- **Transitions**: `transition-all duration-200`, `hover:-translate-y-0.5`
- **Responsive**: `sm:`, `lg:` breakpoints frequently used

### Comment Format (English Only)

**English only, no Korean/English mix** — the same rule as backend §4, and the same checker:
`python3 tools/check-agent-guidelines.py`. It covers `<script>` comments, `<!-- -->` markup
comments, Playwright spec comments and CSS comments. Korean may only appear as a quoted literal
copied from the code, the data or the UI (`` `제안이유(원문)` ``, `'제도적 기반'`, `"다시 시도"`), never
as an explanation.

- Test descriptions are English ONLY (`describe(...)` / `it(...)` / `test(...)` titles), including
  Playwright e2e specs. Korean may appear only as a quoted literal copied from the code, the data,
  or the UI, e.g. `test('shows "기록 없음" when the engine has no recorded update times')`.
  A fully Korean title such as `test('전체 유형 옵션을 보여준다')` is a violation — rewrite it in English.
- `expect(...)` values, fixture data, and assertion messages keep their original language and are
  not translated; the *comment above them* must still be English.

```svelte
<script lang="ts">
  // Brief inline comments for non-obvious logic
  // The chip shows the raw label `마감 D-3` supplied by the deadline util.
  // TODO: this needs optimization for large datasets
</script>

<!-- Accessible markup with ARIA labels -->
<nav aria-label="Main navigation">
  ...
</nav>
```

### Testing

- **Type check**: `cd frontend && npm run check`
- **E2E**: `cd frontend && npx playwright test`
- **With mock data**: `DIFFCHAIN_UI_MOCK=1 npx playwright test`
- **data-testid**: Always add on primary regions and interactive elements
- **Test descriptions in English ONLY**: `test(...)` / `test.describe(...)` titles MUST be English; cite
  Korean UI copy only as a quoted literal, e.g. `test('shows "기록 없음" when the engine has no recorded update times')`.
  Fully Korean titles are violations and MUST be rewritten.

---

## 6. General Project Rules

### Language Policy

- **Code**: All code comments, variable names, API responses, and test descriptions
  (`describe(...)` / `it(...)` / `test(...)` titles, Jest and Playwright) in **English**
- **Comments and docstrings: English ONLY.** Never mix Korean into an English comment, and never
  write the comment itself in Korean. The single exception is a **quoted** literal copied from the
  code, the data or the UI (`` `제안이유` ``, `"안건정보가 없습니다"`), quoted precisely so a reviewer can
  tell data from prose. See §4 Comment Format for the full rule and examples, and run
  `python3 tools/check-agent-guidelines.py` (exit 1 on any C1/T1/T2/E1 violation) before committing —
  the checker is part of the Step 0 verification block below.
- **Test descriptions**: English ONLY for every `describe(...)` / `it(...)` / `test(...)` title
  across backend Jest specs, frontend Playwright specs, and semantic-search pytest docstrings.
  Korean is allowed only as a quoted literal (`"정상"`, `` `제안이유` ``, `'노출 순서'`) naming the exact
  UI string, DB value, or fixture under test. Fully Korean titles must be rewritten in English.
  Fixture data, payloads, and expected UI copy stay in their original language.
- **User-facing text**: Korean for UI strings, error messages, and documentation — `README.md`,
  `.env.example`, route copy and `agent_memories/` notes are **documentation, not code comments**,
  and keep the language their readers use. The English-only rule above applies to comments,
  docstrings, and test descriptions inside source files, not to prose documentation.
- **Agent notes**: Technical docs in English; exploration notes may mix Korean
- **No emojis**: Never use emojis in code, commit messages, documentation, or PR descriptions

### README Scope and Writing Rules

- Keep each project README focused on its purpose, prerequisites, installation, connection/configuration, common run/test commands and links needed to start using it. Root README links to the relevant project instead of repeating its manual.
- Organize project READMEs in the reader's workflow: purpose/features and project context, prerequisites and installation, configuration/connections, usage, tests/development, deployment/operations, code structure and related documentation. Adapt the order to the project; an asset guide or document index does not need empty installation/deployment sections.
- When a README has a license section, make it the final top-level section and the end of the document. Do not append references, project details, operational notes or lower-level headings after it. Put references with project context or related documentation, and put operational/development topics under their owning sections, never under the license.
- Link the owning license file and preserve its actual terms and third-party attribution. Do not invent a license or infer one from a sibling project when the owning repository has no declaration. Keep asset provenance and checksums with asset documentation, with the license information at the end.
- Keep the README as the entry point: move lengthy implementation or recovery details to a focused document in the owning project's `docs/` and link it from the relevant README section. Maintain document indexes and inbound links when moving content; do not relocate historical records merely to enforce a project README template.
- Keep design-system rules, styling prescriptions, coding/test-authoring conventions and agent instructions in their owning policy, guide or `AGENTS.md`. README may link to that source; do not restate or paste its rules and examples.
- Do not put PR required-check lists, branch-protection configuration, internal CI matrices, merge policies, historical run logs or task verification reports in README. Keep operator-facing deployment/recovery commands that are necessary to run the service, with detailed procedures linked separately.
- Edit the relevant existing section instead of appending unrelated policy sections. Remove duplicated or superseded prose, keep commands/paths/values accurate, and preserve useful limitations without repeating generic warnings.
- Use concise, natural prose in the README's existing language. Preserve technical names, code examples, environment variables, URLs and factual qualifiers when editing wording; do not translate an English README merely for consistency.
- Before completion, inspect every changed README's heading hierarchy and final license position, check command examples against package scripts/current deployment configuration, and validate local links and anchors. Preserve applicable commands, limitations and attribution when reorganizing content. The MCP README has a TypeScript regression test to keep design/PR policy out of its usage guide.

### Test Source Format and Runner Ownership

- **Author first-party JavaScript/TypeScript tests, test helpers and executable fixtures in TypeScript `.ts` files.** Do not introduce standalone ESM test sources (`.mjs` or `.mts`) or handwritten `.js`/`.cjs` test wrappers. Do not merely rename an untyped test: include it in strict TypeScript checking.
- Reuse the owning package's existing test runner and module system: backend Jest (`*.spec.ts`), frontend Playwright (`e2e/*.spec.ts`), frontend Node-only checks (`scripts/*.test.ts`, `node --test`) and MCP's compiled TypeScript `node:test` suites. TypeScript imports follow the package's existing module mode; this rule does not convert the frontend/MCP to CommonJS or change the backend runtime.
- Frontend Node suites and executable `e2e/fixtures/*.ts` use Node's native TypeScript support on the declared Node versions and are checked by both TypeScript compilers through `npm run check:tests`. Run all pure suites with `npm run test:unit`. Update npm commands, CI, fixture launchers and references in the same change.
- Preserve assertions, fault injection, discovery and CI failure propagation. Do not add a parallel runner, loader or compile wrapper just to execute a new test.
- **Exceptions:** Python/shell tests retain their native framework; generated JavaScript under build/dist and vendored upstream regression tests retain their required format. In particular, keep `vendor/deepmerge/security.test.cjs` and both supported backend Jest loading paths.
- `python3 tools/check-agent-guidelines.py` enforces **T2** for first-party test source extensions, in addition to comment/test-title/emoji checks. When changing the checker, also run `node --test tools/check-agent-guidelines.spec.ts` from the repo root.

### Frontend Playwright commit gate

- Before any frontend-related commit, run `cd frontend && npm run test:e2e:all`. This runs the complete Playwright matrix, including every dedicated browser/fixture configuration, both PWA runtimes and real-backend integration. Selected files, `--grep`, project filters, static MCP approval and old CI output do not replace this gate.
- A failed suite, missing prerequisite or source change after a passing run blocks the commit. Fix the cause, preserve assertions/discovery, and rerun the entire matrix from the beginning after the last edit. Do not add skips or weaken tests to hide a failure.
- Activate the tracked frontend hook with `git -C frontend config core.hooksPath .githooks`; never use `--no-verify` or disable the hook to bypass validation. Stage the complete intended source first: the hook rejects unstaged/untracked files and source/index changes during its run.
- Real-backend integration is part of the same gate. Set `PLAYWRIGHT_BACKEND_URL` to its API base, including `/api` (otherwise the local backend default is used). A missing or unavailable backend blocks the commit; record the target and result and never describe mock results as live integration coverage. The gate starts an isolated frontend rather than reusing a caller-supplied frontend URL.
- MCP instructions, prompt and policy repeat this repair-and-rerun loop; README remains a usage guide rather than a policy copy.

### npm Package Update Requests

When the user requests npm package updates, agents MUST follow this workflow in every affected npm package/repository (including `backend`, `frontend` and `frontend-mcp` when in scope):

1. **Collect both local and remote evidence before choosing updates.** Run `npm outdated --json` in each affected package and retrieve **all open remote Renovate PRs** from its owning repository, across all target branches and pages. Inspect each relevant PR's proposed versions, manifest/lockfile diff, release notes, migration guidance and CI status. Record package name, current/wanted/latest versions and related PR links; combine both sources into one update inventory, including packages missing from either source. Do not treat `npm outdated` exit 1 (outdated packages found) as a command failure; distinguish it from registry/authentication/network errors. If either source is unavailable, report the missing evidence and resolve it before claiming the assessment is complete.
2. **Choose compatible updates from the combined inventory.** Check peer dependencies, Node/npm engines, framework/toolchain compatibility, security fixes and local vendor/override constraints. Do not blindly apply `latest`, limit the assessment to semver ranges, or merge Renovate PRs solely because CI is green. Identify breaking changes from upstream release notes and actual API/runtime/configuration changes, not only major version numbers; minor/patch and pre-1.0 updates may also break compatibility.
3. **Ask once before applying breaking changes.** Present all identified breaking updates together in **one consolidated confirmation** with current/target versions, impact and the required migration/compatibility work. Wait for the user's approval before changing those dependencies or dependent code. A general npm-update request is not breaking-change approval. Proceed with approved breaking updates **together with the required code, configuration and test adaptations**; do not merely bump versions or silently omit approved migrations. Keep declined/deferred updates unchanged and report them. Do not ask again for the same approved scope; seek renewed approval only if newly discovered breaking changes materially expand that scope.
4. **Install and verify the complete change.** Update manifests and lockfiles together using the CI-matched npm version below, preserve reviewed vendor patches, and review install-script approvals in [npm install-script approvals](agent_memories/repo/npm-install-scripts.md). Run the affected package's required lint, typecheck, build and tests, including runtime-specific migration regressions and the full frontend Playwright commit gate when applicable. Re-run `npm outdated --json` and reconcile the final state with the remote Renovate PR inventory. Report updated versions, breaking-change adaptations, verification results and remaining/deferred updates with reasons and PR links. Existing signing, PR, release and deployment rules still apply; an update request alone does not authorize merging or deploying.

### Git & CI

- CI runs on push/PR to `main`: backend lint/typecheck/build/test, frontend typecheck/build
- Always verify locally: `cd backend && npm run lint && npx tsc --noEmit && npm run build && npm test`
- Always verify frontend: `cd frontend && npm run check`
- Always verify agent guidelines: `python3 tools/check-agent-guidelines.py` (repo root; exit 0 required)

### Branching & Merging

- **`dev` is the persistent development workspace** — NEVER delete it
- **Never author feature commits directly on `main` or `dev`** — use feature branches. The only normal `main` update is the reviewed, maintainer-signed PR merge described below.
- PRs target `main` through a 3-way **`--no-ff` merge**. Always retain a two-parent merge commit, including when a fast-forward is possible. Do not squash or use rebase-and-merge; preserve feature commits and their original signatures.
- When merging PRs, **never use `--delete-branch`** on `dev` or any shared branch
- Only delete short-lived feature branches (e.g. `feat/xxx`) that are not targets for other PRs
- **Why**: Deleting a branch that serves as a PR base (like `dev`) causes GitHub to auto-close all PRs targeting it (e.g. Renovate dependency updates)

### Working Checkout and Completion

- **Use the current working checkout by default.** Create or switch to the required feature branch in the workspace the user is using. Do not create a separate publication worktree merely to leave that workspace unchanged or dirty.
- **Retain an old checkout or worktree only when the user explicitly requests it.** A general commit, push, PR or cleanup request does not imply a request to preserve the original workspace as a separate snapshot.
- **Reconcile the active checkout after publishing.** Verify the remote commit SHA and the published file contents, then make already committed and pushed task files clean in the active workspace. A clean auxiliary worktree alone is not completion. Keep the active branch aligned with the verified published branch; do not leave duplicate task changes as modified or untracked files.
- **Do not discard unpublished work.** Inventory staged, unstaged and untracked changes before reconciliation. Carry unrelated unpublished edits forward in place, including overlapping lockfile changes; resolve overlaps explicitly instead of overwriting them. Do not use a blanket reset, clean, discard or stash to conceal unresolved work.
- **Distinguish submodule contents from gitlink changes.** A clean submodule checkout can still differ from the root's recorded pointer. Do not publish unreleased submodule pointers merely to remove that root status; report such differences separately.
- **Temporary worktrees are not the default completion location.** If an isolated check requires one, reconcile the active checkout afterward and remove only task-created auxiliary worktrees that are verified clean and fully published, unless the user explicitly asks to retain them. Do not remove other worktrees as incidental cleanup.

### Commit Rules

- **Always create a feature branch** before making changes (e.g. `feat/color-scheme-fix`, `fix/theme-conflict`)
- **Never author feature commits directly on `main` or `dev`**. Reviewed PR integration creates a maintainer-signed merge commit on `main`; it is not an exception for unreviewed source changes.
- **Commit message format**: Use conventional commits (`feat:`, `fix:`, `chore:`, etc.)
- **Signed authored commits are mandatory**: Maintainers sign their own authored commits with the approved maintainer OpenPGP key. External contributors sign their authored commits with their own OpenPGP key; verify and preserve those commits, SHAs and signatures. A maintainer must not impersonate or re-sign a contributor. Unsigned contributions return to their author for signing and renewed review.
- **Approved maintainer identity**: public key [docs/keys/maintainer.asc](docs/keys/maintainer.asc); full primary fingerprint `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1`. Current signing subkey: `04B8807C90356AD507038C9B5833CA6C4D52602A`. Confirm key ownership and validity as specified in [the signing guide](docs/publication-guidelines.md#유지보수자-공개키); configuration or a short key ID is not an approval record.
- **Explicit signing and verification**: pass `git commit -S<full-fingerprint>` explicitly. Rewritten authored commits require their author's new signature and renewed validation. Verify every PR commit against its actual author's approved primary fingerprint, not the maintainer fingerprint for all contributors. Never use `--no-gpg-sign` or push unsigned authored commits. `Signed-off-by` is not a cryptographic signature.
- **Main merge signature and history**: use `git merge --no-ff --no-commit` and a commit signed with the maintainer key. Verify exactly two parents: current `origin/main` first, reviewed PR head second; verify the maintainer primary fingerprint before pushing. Record the PR number/link and head SHA, and inspect `git log --first-parent --merges` / `git log --graph` to locate integration in history. Run the owning quality gates on the merged tree; protect branches and required checks without bypasses.
- **No platform-signature substitute**: the former GitHub platform-signature/squash exception is superseded by the maintainer-signed merge rule. A GitHub Verified badge alone does not identify the approved maintainer or contributor key. Do not rewrite historical merges to apply this policy retroactively.
- **After committing**: create or update a PR targeting `main`; keep it draft until its requirements pass. Follow the canonical signed-merge procedure in [docs/publication-guidelines.md](docs/publication-guidelines.md), including remote SHA readback. Do not automatically delete `dev` or shared feature branches.
- **Exception**: only maintainers may author a direct hotfix on `main` with separate explicit approval; it still requires the maintainer PGP signature and quality gates. This does not waive the normal PR merge requirements.

### Publication Rules (Issues, PRs and Releases)

- **PR scope**: Service changes use PRs in the owning submodule (`frontend/`, `backend/`, `semantic-search/`, `frontend-mcp/`). Root operations, project guidelines and release-pointer changes use separate root PRs; never bundle service source changes into a root PR.
- **Mandatory publication contract**: Every issue, PR and release follows [docs/publication-guidelines.md](docs/publication-guidelines.md), including title syntax, evidence and signing requirements. PR bodies require only a summary (`요약`) and verification (`검증`); add other sections only when relevant to review. Keep issue/release fixed sections and checklists. Avoid repeated background, generic process narration and self-certification; link long evidence instead. Canonical templates are `.github/ISSUE_TEMPLATE/standard.md`, `.github/pull_request_template.md` and `.github/release_template.md`. Dependency updates and root-pointer PRs are included.
- **Submission gate**: Validate both title and body with `python3 <lawcast-root>/tools/check-publication.py --kind <issue|pr|release> --title <title> [--tag <release-tag>] <body-file>`. Submit/edit only with `--body-file` (issue/PR) or `--notes-file` (release); retrieve and validate the saved title and body after every change. Never replace the contract with `--fill*`, free-form text or auto-generated release notes. Before ready/merge/publish, compare the latest SHA, actual evidence and required signatures. Keep incomplete PRs draft; disclose failed/unrun checks. Local and remote-readback validation is mandatory even without submodule CI enforcement.
- **Release scope**: Releases are created per submodule (including `frontend-mcp`), tagged with the submodule's version (e.g. `frontend-v1.0.3`, `backend-v1.2.0`, `semantic-search-v1.0.0`)
- **Workflow**: feature branch -> commit -> open PR -> review -> merge -> create GitHub Release with matching tag
- **Version bump before merge**: Before the final merge, agents MUST verify that the submodule's version has been appropriately bumped:
  - **Where the version lives**: `frontend/package.json`, `backend/package.json` and `frontend-mcp/package.json` (`version` field). `semantic-search` has no `package.json` — its version is `semantic-search/pyproject.toml` `[project].version`, a metadata-only manifest (dependencies stay owned by `requirements.txt` / `requirements.lock`, lint settings by `ruff.toml`)
  - **Patch** (`x.x.N`): bug fixes, dependency updates, internal refactors
  - **Minor** (`x.N.0`): new features, non-breaking API changes
  - **Major** (`N.0.0`): breaking changes, architecture rewrites
- **No version conflicts**: Before bumping, check the existing version tags (`git tag -l`) to ensure no collision with already-released versions
- **Release creation**: After merge to `main`, verify the merged commit, create and verify a maintainer-PGP-signed annotated tag at the exact release SHA, push that tag, then use `gh release create --verify-tag --title "$TAG" --notes-file "$RELEASE_BODY"`. Release title equals the version tag. Never auto-create an unsigned tag or overwrite a published tag. `--verify-tag` checks existence, not signature identity. Follow the unified rules for fingerprint/remote-tag verification and saved-notes readback.

### **MANDATORY: Deployment & Release Workflow**

When releasing changes across submodules, agents MUST follow these steps **in exact order**. Skipping steps causes broken deployments.

> **On any deploy / release directive ("deploy", "release", "ship it", "merge and deploy"):** the `backend` and `semantic-search` deploys are triggered **only by a push to the root repo's `main` that advances the submodule pointers** — *not* by merging a submodule PR. Steps 1–4 (feature PR → version bump → GitHub Release) only *prepare* the release; **Step 6 (advance root pointers + push to main) is the step that actually ships it.** Always run Step 6 and watch the post-merge `push` run to green — a green PR does NOT mean production is updated. `frontend` is the exception: it ships on its own `main` push (see triggers below).

**Deployment triggers — what actually ships each piece**
- **Frontend: automatic via GitHub Actions on `main` push.** The frontend repository's `.github/workflows/deploy-pages.yml` checks and builds the app, then uploads to the existing Cloudflare Pages project with an explicit `main` branch and release SHA. The native Pages Git connection is disconnected so non-main pushes create no deployment records, including skipped entries. GitHub's `production` environment allows only `main`; its Pages Write token is stored as an environment Secret. Repository Variables provide `CLOUDFLARE_ACCOUNT_ID` and the existing public `PUBLIC_GTM_CONTAINER_ID`. Preserve encrypted Pages runtime bindings. There is no frontend Docker Compose service. Verify the Actions run and Pages deployment after the merge; merging alone does not confirm deployment success.
- **Backend / semantic-search: root repository CI — the push-to-main trigger.** In `ci.yml`, `deploy-backend` and `deploy-semantic-search` are gated `if: github.event_name == 'push' && github.ref == 'refs/heads/main'`, so they run **only when the root `main` advances** — never on a `pull_request`. The single action that ships them is **advancing the root repo's submodule pointers to the new main heads and pushing to root `main`** (Step 6). Merging a submodule PR does nothing to production. After Step 6's push, watch the resulting `push` run until those two jobs report `success`; on a PR they show as `skipping`/`skipped`, so a green PR is NOT proof of deployment.
- **Mandatory index-capability guard (semantic-search).** Every semantic-search deploy runs an index capability comparison inside `deploy-semantic-search.yml`: it saves a capability baseline of the artifact set being served *before* the release, then, after the new image is up, rebuilds the chunk set with the deployed code and **fails the release** if any capability class (`indexed`, `title_text`, `section:<label>`, `derived:<field>`) was lost. Aggregate recall/MRR are blind to this class (a 405-notice `title_text` regression rode a metric improvement — `agent_memories/24-ai-summary-chunking` §4), so the guard is a hard gate; to ship an intentional loss, re-run the workflow manually with the `allow_capability_loss` break-glass input and record why. Commands and rationale: `semantic-search/README.md` → "릴리스 절차".
- **Submodule checkout scope.** CI and both deploy workflows initialise only the three service submodules (`backend`, `frontend`, `semantic-search`) by explicit path. `embedding-map` is deliberately **not** a submodule: it is an independent sibling checkout at `embedding-map/`, listed in this repo's `.gitignore` and versioned in its own repository, so it has no CI or deploy role and is never synced by the deploy hosts' `git submodule update --recursive --remote`.
- **`frontend-mcp` is out-of-band of root gating.** It is a tracked submodule, but unlike `embedding-map` it is *not* wired into root `ci.yml`: it runs its own CI in `frontend-mcp/.github/workflows/ci.yml` on its own pushes, and root `ci-gate` does not require it. Root PRs and deploys never gate on `frontend-mcp`; it is released per submodule like the others, but a green root CI says nothing about it.
- **Ordering warning**: because the frontend deploys the moment its `main` is pushed, any backend change a frontend release depends on must already be live in production (backend released, root pointer pushed, deploy job green) *before* merging the frontend PR.

**Step 0 — Lint, format, typecheck, and lockfile sync (BEFORE any commit)**
Before creating a commit or bumping versions, agents MUST run all quality checks and fix any issues:
```bash
# Frontend
cd frontend && npm run lint && npm run check

# Backend
cd backend && npm run lint && npx tsc --noEmit && npm run build && npm test

# Semantic search (Python sidecar)
cd semantic-search && .venv/bin/ruff check . && .venv/bin/ruff format --check .
cd semantic-search && .venv/bin/python -m pytest tests/ -q
# Index-capability release guard (mandatory; the deploy workflow re-runs this in the container):
#   baseline the served set, then diff a candidate chunk set — exit 1 on a lost class
cd semantic-search && .venv/bin/python scripts/07_capability_report.py --db ../backend/lawcast.db
```
- `npm run lint` runs Prettier auto-fix + ESLint fix — all files MUST be `(unchanged)` or auto-fixed
- `npm run check` (frontend) / `npx tsc --noEmit` (backend) MUST pass with 0 errors
- `semantic-search` MUST pass ruff (check + format) and pytest; the version manifest guard is `tests/test_version.py`
- Agent guidelines MUST be clean (see §4/§5/§6): `python3 tools/check-agent-guidelines.py` from the repo root exits 0 (C1 comments, T1 test titles, E1 emojis in comments)
- **NEVER commit without running these first** — unformatted code will cause CI failures and unnecessary version bumps
- If lint or check produces changes, include those changes in the same commit as the feature/fix

**CI-matched package tooling:** use npm 11.13.0 for reproducible installs/lockfile updates (`npx --yes npm@11.13.0 install` when the global npm differs). Both services use local `vendor/deepmerge`; frontend also uses `vendor/harfbuzz-edge`. Preserve vendor files/licenses in Git and Docker install/runtime stages. Public API envelopes and archived SQLite schema are unchanged by the 2.0 migrations.

**CRITICAL: Lockfile sync after any package change**
If ANY package-related file was modified (`package.json`, overrides, resolutions, dependency additions/removals), agents MUST run `npm install` in the affected submodule and verify no `package-lock.json` diff remains **before committing**:
```bash
cd <backend|frontend> && npm install
git diff --stat package-lock.json  # must be empty or included in commit
```
- `npm install --package-lock-only` is NOT sufficient — it only updates the top-level version field, not the resolved dependency tree. Always use `npm install`.
- If `package-lock.json` has changes after `npm install`, those changes MUST be included in the same commit as the `package.json` change.
- **Why**: CI runs `npm ci` which installs from the lockfile exactly. A mismatched lockfile causes silent dependency resolution differences between local and CI, leading to test failures like `Cannot find module` errors.

**Step 1 — Version bump**
- Bump the affected submodule's version: `package.json` for `frontend`/`backend`/`frontend-mcp`, `pyproject.toml` `[project].version` for `semantic-search`
- Check existing tags first (`git tag -l`) to avoid collisions

**Step 2 — Commit on feature branch, push, open PR**
Prepare and validate the body using the mandatory publication contract above. `PR_BODY` is the completed file for this submodule PR; set `LAWCAST_ROOT` to the root checkout. Retrieve and validate the saved body after creation as documented in `docs/publication-guidelines.md`.
```bash
git checkout -b fix/your-branch
git add <files> && git commit -S"$MAINTAINER_PRIMARY_FINGERPRINT" -m "fix: description"
git push -u origin fix/your-branch
python3 "$LAWCAST_ROOT/tools/check-publication.py" --kind pr --title "$PR_TITLE" "$PR_BODY" &&
  gh pr create --base main --head fix/your-branch --title "$PR_TITLE" --body-file "$PR_BODY"
```

**Step 3 — Create and verify a maintainer-signed `--no-ff` merge**
Use the complete procedure in `docs/publication-guidelines.md`: verify contributor signatures, exact reviewed head and current base; prepare the merged tree; run the owning quality gates; sign and verify both parents before pushing. Define `MAINTAINER_PRIMARY_FINGERPRINT` from the approved identity above. The essential merge commands are:
```bash
git merge --no-ff --no-commit "$PR_HEAD_SHA"
# Resolve and stage conflicts, then complete the merged-tree quality gates.
git -c gpg.format=openpgp commit -S"$MAINTAINER_PRIMARY_FINGERPRINT" \
  -m "$MERGE_TITLE (#$PR_NUMBER)"
# Verify the maintainer signature, both exact parents and remote base/head before pushing.
```
Only delete an explicitly approved short-lived branch after remote merge verification; keep `dev` and shared/PR-base branches.

**Step 4 — Create GitHub Release**
```bash
# Tag format: <submodule>-vX.Y.Z — frontend-v1.0.3 / backend-v1.2.0 / semantic-search-v1.0.0
# First complete signed-tag creation, fingerprint/target verification and remote-tag checks
# in docs/publication-guidelines.md. Never continue after a failed prerequisite.
python3 "$LAWCAST_ROOT/tools/check-publication.py" --kind release --title "$TAG" --tag "$TAG" "$RELEASE_BODY" &&
  gh release create "$TAG" --verify-tag --title "$TAG" --notes-file "$RELEASE_BODY"
# Retrieve the saved release title/body and validate them before reporting completion.
```
- The tag MUST equal the bumped version. For `semantic-search` that means `semantic-search-v$(python3 -c "import tomllib;print(tomllib.load(open('pyproject.toml','rb'))['project']['version'])")` — `tests/test_version.py` guards the file format but cannot see the tag, so check the match explicitly before releasing.

**Step 5 — Sync local `dev` branch in BOTH submodules**
```bash
# In each submodule directory:
cd backend && git checkout dev && git pull origin dev
cd ../frontend && git checkout dev && git pull origin dev
```
**Why**: After merge, submodules may be in detached HEAD on `main`. Always return to `dev`.
**Exception**: `semantic-search` has **no `dev` branch** — it tracks `main` directly. After its merge, leave it on `main` and run `git pull origin main`.

**CRITICAL: Sync main into dev with --ff-only ONLY**
`dev` must never accumulate merge commits from `main`. Sync with a fast-forward only:
```bash
cd <backend|frontend> && git merge --ff-only origin/main && npm install
git diff --stat package-lock.json  # if changed, commit and push
```
- **NEVER use `git merge main --no-edit` (or any non-ff merge) on `dev`.** Regular merges create commits whose net diff against `main` is zero, so `main...dev` comparisons show meaningless commits with 0 changed files.
- If `--ff-only` fails, `dev` has diverged. Check first:
  ```bash
  git diff --stat origin/main origin/dev   # must be empty
  ```
  - Empty → `dev` holds no unique work; reset it: `git reset --hard origin/main` then `git push --force-with-lease origin dev`
  - Non-empty → `dev` has real unique work; do NOT reset. Rebase or open a PR from `dev` instead.
- After the sync, run `npm install` to re-resolve the dependency tree (`git diff --stat package-lock.json`; if changed, commit and push to `dev`).
- Fast-forwarding `package.json`/`package-lock.json` alone is NOT enough — the lockfile may reference dependency versions resolved in a different context.

**Step 6 — Commit all root changes with the release pointers and push to main (THIS IS THE DEPLOY TRIGGER)**
This step is what actually ships `backend` / `semantic-search`: pointing each changed submodule at its new main head and pushing to root `main` fires the `deploy-backend` / `deploy-semantic-search` jobs. Point at the **release commit** (the submodule's `main` HEAD after the Step 2–3 merge), **not** `dev`. Do it via a feature branch + PR, because root `main` is PR-gated.

Before preparing the root PR, inventory all staged, unstaged and untracked root changes with `git status --short --untracked-files=all` and review their diffs/content. Include **all root-repository changes**, including `agent_memories/`, its index, project guidelines and other documentation, in the **same signed commit as the released submodule pointers**. Do not leave root changes behind as unrelated WIP or move them into a separate follow-up commit. Review existing work with its author when needed; unresolved content or publication-sensitive files block completion rather than being silently omitted. Ignored files, secrets and generated local artifacts remain excluded. Service source changes still belong in their owning repository's reviewed PR; never record an unreleased submodule HEAD merely to clear root status. This root reconciliation also applies to frontend-only deployments.

```bash
# From the root repo. Move only the submodules whose release landed this round.
git fetch --all --prune
git checkout -b chore/update-<submodule>-vX.Y.Z origin/main
cd backend && git fetch origin main && git checkout <release-sha>     # e.g. ff176b3 = the merged main HEAD
# cd frontend && git fetch origin main && git checkout <release-sha>  # only if frontend also changed
cd ..
# Replace the placeholders with every reviewed root path (including additions/deletions)
# and only the released gitlinks. Inspect the complete staged diff before signing.
git add -A -- <released-submodule-paths> <all-reviewed-root-paths>
git diff --cached --stat
git diff --cached --submodule=log
git commit -S"$MAINTAINER_PRIMARY_FINGERPRINT" -m "chore: update backend submodule to backend-vX.Y.Z"
git push -u origin chore/update-<submodule>-vX.Y.Z
# Prepare a root PR body with all root changes, old/new SHAs, release links and deploy/rollback evidence.
python3 tools/check-publication.py --kind pr --title "$ROOT_PR_TITLE" "$ROOT_PR_BODY" &&
  gh pr create --base main --head chore/update-<submodule>-vX.Y.Z \
    --title "$ROOT_PR_TITLE" --body-file "$ROOT_PR_BODY"
# Retrieve and validate the saved body, then verify the latest head and evidence before merging.
# Integrate the reviewed root PR using Step 3 and the canonical signed --no-ff procedure.
```
**Critical**:
- The recorded commit MUST be the submodule's **`main` HEAD / release commit** (reachable from `origin/main`, matching the release tag). Never record a commit that lives only on a short-lived branch you are about to delete — a fresh clone would then fail to check out the submodule.
- Verify the pointer: `git ls-tree HEAD backend` (root) must print the release SHA.
- **After the push to main, watch the resulting `push` run** — `gh run list --repo vientofactory/lawcast --branch main` — until `Deploy backend` (and `Deploy semantic-search`) report `success`. On the PR itself these jobs show `skipping`/`skipped` (PRs are `pull_request` events), so a green PR is NOT proof the containers rebuilt; only the post-merge `push` run proves it.
- Reconcile every root change into the pointer commit before review/merge. If deployment verification creates further root notes, publish them through a signed follow-up root PR, then repeat the final clean check; do not leave verification notes uncommitted.
- `dev` is a local workspace kept in sync by Step 5; it is **not** the deploy target. The root pointer tracks the release/main HEAD.

**Step 7 — Verify the deploy landed**
```bash
# Root pointer must point at the release commit (no +/- prefix means working tree matches it):
git ls-tree HEAD backend frontend   # the printed SHA must equal the release SHA(s)
git submodule status                # no '+'/'-' prefix on the changed submodules

# The deploy is only "done" when the post-merge push run is green:
gh run list --repo vientofactory/lawcast --branch main --limit 3
# open the top (push) run and confirm "Deploy backend" / "Deploy semantic-search" = success
```
- `git ls-tree HEAD backend` (root) MUST print the release SHA; otherwise the deploy will pull the wrong commit.
- A green **PR** is NOT sufficient — its deploy jobs are `skipped`. Only the **post-merge `push` run** proves production rebuilt.
- Step 5's local `dev` sync is a workspace convenience only; it is **not** the deploy target and does not affect production.
- **Final completion gate — every local worktree must be clean.** After deployment verification, branch synchronization and any evidence updates, run the tracked script below. Do not substitute an agent-written loop, selected repositories or remembered results:

```bash
./tools/check-deployment-worktrees.sh
```

- The script deterministically discovers the root and all repositories beneath the workspace, including ignored independent checkouts such as `embedding-map`, then checks every linked worktree, including paths outside this workspace. It checks recursive submodule initialization/pointer consistency and staged, unstaged and untracked changes. It continues after dirty/error results to report the remaining repositories; it never changes Git state or files in the repositories.
- Exit 0 and `RESULT CLEAN` are required. Exit 1 means dirty state or an inspection error; exit 2 means invalid invocation/setup. Missing/inaccessible worktrees, unborn HEADs and discovery errors fail closed. Include the script command, exit status and complete path/HEAD/result output in the completion report. A healthy production deployment does not waive this gate. The optional workspace-root argument exists for fixture tests or an explicit alternate workspace, not to narrow the deployment inventory.
- Follow [Working Checkout and Completion](#working-checkout-and-completion): reconcile published work into the active checkout rather than retaining a stale dirty workspace by default. Do not erase unpublished work with reset, clean, discard, stash or worktree removal merely to make this gate pass. Publish remaining changes through their owning reviewed/signed workflow, or report the unresolved paths and wait for their owner's resolution. If a final check or report creates new tracked/untracked files, reconcile them and rerun the complete gate before reporting completion.

> **NEVER commit directly to `main` in submodules.**
> **NEVER skip the root repo submodule update — production deploys pull from root `main`.**
> **NEVER leave submodules in detached HEAD or on `main` after operations complete.**

### Docker

- Build: `docker compose up -d --build`
- Default ports: Backend 3001, Redis 6399, Ollama 11434 (the frontend has no Compose service — it deploys via Cloudflare Pages on `main` push, see **Deployment triggers** above)

### Important Patterns to Preserve

1. **Immutable archive snapshots**: `notice_archives` has immutability triggers; never mutate archived rows directly
2. **Diffchain integrity**: Event hashes must be computed consistently; see `backend-testing-notes.md`
3. **Lifecycle status**: Use `NOTICE_LIFECYCLE_STATUS` const, not raw strings
4. **Browser lease management**: Use `BrowserLeaseManagerService` for all browser operations
5. **Web push dispatch**: Bounded concurrency with retry/backoff (429/5xx aware)
6. **NSM deletion detection**: Always double-confirm with HTTP probe before marking `source_deleted`

### Common Pitfalls (from `agent_memories/repo/`)

- CacheService mock must include ALL methods used by the code under test
- `proposalReason` must preserve `\n` line breaks — do not use `/\s+/g` collapse
- `source_deleted` detection requires two independent confirmations
- `isDone` filtering needs lifecycle status filters on all candidate queries
- Frontend Playwright tests hit real backend by default — use `DIFFCHAIN_UI_MOCK=1` for isolated testing

---

## 7. Quick Reference Commands

```bash
# Backend
cd backend && npm install
cd backend && npm run start:dev          # Development server
cd backend && npm run lint               # Lint
cd backend && npx tsc --noEmit           # Type check
cd backend && npm run build              # Build
cd backend && npm test                   # Unit tests
cd backend && npm test -- --runInBand    # Tests sequentially

# Frontend
cd frontend && npm install
cd frontend && npm run dev               # Development server
cd frontend && npm run check             # Type check
cd frontend && npm run build             # Build
cd frontend && npx playwright test       # E2E tests

# Semantic search (Python sidecar)
cd semantic-search && .venv/bin/ruff check . && .venv/bin/ruff format --check .   # Lint
cd semantic-search && .venv/bin/python -m pytest tests/ -q                       # Unit tests
cd semantic-search && .venv/bin/python scripts/07_capability_report.py --db ../backend/lawcast.db   # Capability line (release guard)
cd semantic-search && python3 -c "import tomllib;print(tomllib.load(open('pyproject.toml','rb'))['project']['version'])"   # Version
cd semantic-search && git tag -l 'semantic-search-v*'                           # Released versions

# Agent guidelines (English-only rules, see AGENTS.md §4/§5/§6)
python3 tools/check-agent-guidelines.py                                          # Exit 1 on any C1/T1/T2/E1 violation
python3 tools/check-agent-guidelines.py --all                                    # List cited Korean literals too
python3 tools/check-agent-guidelines.py --only=C1,T1                            # Subset of checks
python3 tools/check-comment-language.py                                          # Legacy comment-only checker (C1 subset)

# Docker
docker compose up -d --build             # Start all services
docker compose down                      # Stop all services

# Deploy
./deploy.sh                              # Rolling update all
./deploy.sh backend                      # Update backend only
./deploy.sh frontend                     # Update frontend only
./deploy.sh semantic-search              # Update semantic search only (aligns artifacts ownership first)
```
