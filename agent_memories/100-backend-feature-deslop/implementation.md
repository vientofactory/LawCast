# Backend feature-owned simplification

## Research and decision

Reviewed on 2026-12-03:

- [The Big List of Slop](https://ohadravid.github.io/posts/2026-11-list-of-slop/) (linked by [GeekNews](https://news.hada.io/topic?id=38212)): distinguish unnecessary abstractions, side-channel data, redundant checks and superficial tests from actual correctness requirements. These are review heuristics, not evidence that this project was AI-generated.
- [Anthropic code-simplifier](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/code-simplifier/agents/code-simplifier.md): preserve behavior and favor clarity. Its ES-module/React preferences do not override this backend's CommonJS/Jest conventions.
- [Addy Osmani code-simplification](https://github.com/addyosmani/agent-skills/blob/main/skills/code-simplification/SKILL.md): understand callers and failure semantics before restructuring. The skills.sh listing showed 86.9K installs; ecosystem metrics are point-in-time indicators, not correctness proof.
- [Official NestJS skills](https://github.com/nestjs/agent-skills), especially the existing-project/module ownership rules: retain current Nest 12, TypeORM, CommonJS and Jest setup. No package or global skill installation was required. CLI skill discovery hit registry DNS failure; web source inspection succeeded.

The backend already has feature modules. This change separates responsibilities within those owners instead of introducing microservices, another DI graph, repositories wrapping repositories, or a universal dispatch framework.

## Feature boundaries and completed changes

- **Archive summaries:** `backend/src/modules/notice/notice-archive-summary-backfill.reader.ts` owns candidate cursor reads, hydration and proposal-reason recovery. `NoticeArchiveService` preserves its four public summary-page entry points and constructor API. The existing artifact-support pattern establishes this reader's local ownership.
- **Archive search:** `backend/src/modules/notice/notice-archive-search-filters.ts` owns date, proposer, consultation and keyword predicates. Callers invoke the function directly; no compatibility wrapper remains solely for tests.
- **Shared search grammar:** `backend/src/utils/fts-query.utils.ts` replaces identical private FTS builders in archive and change tracking. Quoting/prefix semantics and punctuation-only LIKE fallback are unchanged.
- **Change notifications:** `NotificationBatchService.executeChangeCategory` owns delivery and result accounting for regular, ended, transition and deletion categories. Category-specific methods, Korean text and push flags remain explicit. Four repeated single/digest implementations now share the dispatch path.
- **Crawler/scheduler, event appends, discussions, cache, mirror and web-push transport:** retain their existing feature owners. No browser-lease, retry policy, authorization, archive mutation, schema or infrastructure changes. The reviewed crawler retry loops need separate failure-path characterization before consolidation.

## Preservation invariants

- Summary cursor counts refer to summary-state rows, not the surviving archive subset. Missing, deleted and renumbered rows do not truncate scanning; continuing pages yield to the event loop.
- Hydration seeks the selected notice IDs and filters active lifecycle state afterwards. Do not reintroduce the full lifecycle-index scan. Preserve the legacy no-state-repository path, batch-to-single chain fallback, warning behavior, NULL reasons and category ordering.
- Search preserves bound parameters, reversed date ranges, proposer alternatives, Korean substring LIKE semantics and FTS conjunctions. No new regex parser was introduced; the existing regex only normalizes plain search terms for FTS, not structured JSON/XML.
- Deletion candidates are detected across the entire notification input before other categories are selected. Other events for the same deleted notice stay excluded even if they precede the deletion event. Keep regular/ended/transition/deleted job order, event-versus-distinct-notice counts, abort forwarding, retry options, Discord-before-push and subscription-load failure behavior.
- Keep digest buffers, deadlines, shutdown, immutable snapshots, diffchain append/hash and notification-exclusion gates unchanged.

See [backfill recovery](../38-summary-backfill-recovery-wedge/), [statistics release invariants](../86-stats-timeout-bottlenecks/release.md), [SQL optimization](../97-backend-sql-optimization/) and [backend testing notes](../repo/backend-testing-notes.md).

## Verification

Backend branch: `codex/backend-feature-deslop`; root documentation branch: `codex/backend-feature-deslop-notes`. Local changes only; no commit, version bump or deployment.

- Original source in a disposable runtime copy: full Jest 117 suites / 1,575 tests passed, exit 0.
- Notification characterization added before production edits: the same 22 tests passed before and after. Notification-wide verification: 11 suites / 118 tests passed.
- Archive/search characterization on both original and modified source: 18 suites / 271 tests passed, including multilingual/operator-literal real SQLite FTS checks and real-schema ID-plan/cursor tests. Only private implementation test entry points moved to their new owner; assertions stayed intact.
- Modified full Jest: 118 suites / 1,589 tests passed. Lint, TypeScript 6 and native TypeScript 7 checks, and Nest build passed.
- Initial sandbox-only full run failed on localhost binding. Successful original/modified full runs used the same approved local-server execution conditions. Injected fault logs are expected assertions, not ignored failures.
- The guideline checker exposed a pre-existing unquoted Korean JSDoc literal on the archive repair method. It is now quoted as data; no runtime logic changed.
- Copy-only rollback: original source tree restored byte-for-byte; full Jest 117 suites / 1,575 tests passed, exit 0. Unrelated-edit guard rejects before any write. Frontend `npm run check` and final agent-guideline check passed, exit 0.
- Independent body/call-site review found no actionable issue. Runtime performance improvement is not claimed: this is a measured responsibility/duplication reduction, not a production latency benchmark.

Reproducible commands, hashes, patch, modified-source bundle, logs and copy-only rollback proof are in ignored `_workspace/backend-deslop-20261203/VERIFICATION.txt`. The executable rollback validates all affected hashes before restoring files and does not reset Git, remove unrelated edits or touch the live database.

## Reusable follow-up prompt

```text
Inspect one LawCast backend feature owner. Read AGENTS.md and relevant memories.
Trace public callers, writes, ordering and failure paths before editing.
Identify concrete duplication or mixed responsibility; do not label code slop by size alone.
Reuse the existing owner and preserve all public APIs, SQL parameters, lifecycle guards,
immutable snapshots, event hashes, retry/lease/shutdown behavior and Korean UI copy.
Add behavior characterization, run it on the original, then make one coherent change.
Run the same proof after the change; retain baseline, diff, hashes and copy-only rollback.
Report structural improvement separately from measured runtime performance.
```
