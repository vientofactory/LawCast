# Comprehensive backend simplification and regression diagnosis

## Scope and baseline

Completed on 2026-12-03, on backend branch `codex/backend-feature-deslop` and root
notes branch `codex/backend-feature-deslop-notes`. Changes remain local and
uncommitted; no release, dependency/version bump or deployment was performed.
The baseline is the working tree at the start of this request, including the
previous summary/filter/FTS/notification simplification. Rollback preserves those
earlier changes rather than resetting to Git HEAD.

The traversal inventories every original TypeScript file (336) and every final
file (347: 212 non-spec files and 135 test files), plus 34 tracked non-src files.
Per-file hashes, imports/methods, inspection level, retained responsibilities and
patch decisions are in `_workspace/backend-comprehensive-20261203/SCOPE_COVERAGE.json`.
All 34 non-src tracked files are unchanged. Static traversal is complete for the
listed files; this is not a claim that every possible runtime input was executed.

There are 47 incremental backend file changes: 25 non-spec and 22 test files.
The whole unit matrix grows from 118 suites / 1,589 tests to 125 suites / 1,669
tests, with no removed/skipped unit cases. Existing vendor tests also pass.

## Responsibility and concrete repairs

### Archive reads, writes and artifact selection

- `notice-archive.reader.ts` owns lists, ranked hydration, detail overlays and
  revision reads. Immutable upserts, lifecycle transitions and append coordination
  remain in `NoticeArchiveService`. Its public constructor and existing entry
  points remain valid; the service shrinks from 4,366 to 3,371 lines in this pass.
- Five list paths share one summary-state/chain projection pipeline. The four
  ordinary list-only paths now omit unused proposal-body fields, like the existing
  ranked-card path. Detail and restart-cache reads retain proposal reasons.
- Default detail reads the union of required chain fields once, rather than making
  separate list/detail requests. Existing NULL, alias precedence, period and
  canonicalization behavior is retained.
- `notice-archive-artifact-candidate.reader.ts` owns bounded keyset selection and
  per-source rotation. Excluded PAL-enriched/blank-link heads and repeatedly
  failing eligible rows cannot monopolize every subsequent run. The cursor tracks
  the last processed row, not merely the last fetched row, and yields while
  continuing. Active/current-Assembly scope and chain-head identity exclusions stay.
- Independent review found an integration defect in the first selector patch:
  advancing over 200 returned NSM candidates while the orchestrator attempted only
  20 could still starve the tail. The existing selector now accepts an optional
  NSM consumption cap and the orchestrator forwards its actual cap. Existing
  one-argument callers retain their contract. A real-SQLite 200-row test fails all
  captures and proves three runs attempt 60 distinct rows.
- The existing artifact support now owns the screenshot read used by both export
  and service APIs, eliminating an exact duplicate implementation.

### Change-chain invariants

The append baseline and chain auditor use one identical tracked-value coercion
function from the existing diff utility owner. Legacy number/boolean/string/NULL
semantics are unchanged. Historical hash versions, canonical field sets, serialized
SQLite append, duplicate-event handling, source-notification exclusions and worker
supervision remain intact. No entity or migration definition changed.

### Crawling and search

- All/pending NSM list scans share one scanner rather than inert duplicate retry
  loops. Browser fallback resumes at the next undelivered page and observes the
  remaining whole-scan page budget. Negative retry configuration, upstream
  zero/fractional page-limit semantics, filtering and cleanup retain regression
  coverage. Buffering and close-before-yield browser lease lifetime remain unchanged.
- Search singleflight uses JSON tuple keys: delimiter-containing query/proposer
  pairs no longer share an unrelated concurrent response.
- Screenshot failure classification now compares a lowercased maximum-listener
  signature with its lowercased input. Shared delay/SHA helpers replace redundant
  local implementations.

### Notification transport and registration

- A feature-owned admission helper reserves send starts across all producers,
  coalesces hydration and handles aborts. Neither network transport nor a
  same-webhook cooldown holds the readiness mutex and blocks another ready webhook.
- Timestamp persistence uses 60,000 / 3,600,000 millisecond TTLs, retaining keys and
  restart persistence rather than accidentally expiring after 60 / 3,600 ms.
- Shared change-category policy makes source deletion precede `isDone` for both
  batch classification and single web-push delivery. The whole-input deletion
  prescan and generic/ended/transition/deleted batch order remain intact.
- Explicit NULL optional web-push `threadId` and `previousSubscription` values are
  rejected; omission and valid values retain their intended contracts. This is an
  intentional invalid-input validation correction, not a claim of identical
  malformed-input behavior.
- Real provider replay instruments the service-owned real client rather than a
  readonly ESM export. Namespace/default import fallback works in both the Node 22
  Babel bridge and Node 24 native ESM path. Real localhost HTTPS, VAPID, encryption,
  retry and SQLite bookkeeping assertions remain in place. The expected stored
  failure includes the already-existing exact `HTTP <status>:` prefix.

### Discussions, cache, health and bridge

- API-read and discussion rate limiters share a process-local keyed serialization
  primitive. Concurrent read/check/write admissions no longer lose increments.
  Key dimensions, limits, TTL units and structured errors remain unchanged; failed
  operations release their keys and other keys proceed independently.
- Invalid idle-close configuration falls back to 24 hours; valid numeric values
  retain the existing minimum-one-hour clamp.
- Idle closure rechecks OPEN status and the original timestamp cutoff inside the
  write transaction before sequence allocation. Three real-SQLite interleavings
  prove newly commented, administratively closed and closed/reopened threads are
  not overwritten by a stale initial candidate list. The genuine idle-close
  control still closes exactly as before.
- The Redis health probe uses its intended 30,000 ms lifetime rather than 30 ms.
  Cache TTL docstrings now accurately describe milliseconds.
- Runtime telemetry owns/disables its native event-loop histogram and initializes
  idempotently, avoiding leaked monitors/duplicate intervals.
- Discord bridge success/error marker recovery shares one bounded six-page scanner
  while preserving author checks, markers and ordering.
- A repeated identical SQLite driver predicate was removed without broadening
  supported drivers; its pragma/disabled/non-SQLite behavior is characterized.

## Contract and test diagnosis

63 controller, entity, historical migration and module files are byte-identical to
the start-of-request snapshot. Public routes/response wiring, stored schema and
module injection are retained. That byte check does not replace dynamic tests:
the full suites exercise HTTP/OpenAPI/export, real SQLite triggers/query plans,
chain hashes, cache adapters, child workers, digest shutdown and failure paths.

Original full unit tests pass on Node 24.22.1 and Node 22.23.4: 118 suites / 1,589
cases on each. Final unit tests pass on both: 125 suites / 1,669 cases on each.
Both TypeScript compilers, lint and build pass. The final late change is only the
provider E2E import fixture; production/unit input hashes remain identical to the
full unit proof, its final form passes both compilers, and the complete E2E matrix
was rerun on both runtimes.

Initial default E2E exposes existing failures: recovery fixtures below the current
Assembly floor and the readonly ESM export spy. The recovery numbers were moved
into the established active scope without dropping assertions. A later full-unit
failure exposed that the migration parity test reused a stateful rotating scanner;
it now compares fresh equivalent scan starts across up/down/up and keeps all
original row, trigger, payload and query-plan assertions. The first Node 22 replay
attempt additionally exposed default-import interop; that was repaired rather than
removing a runtime or weakening transport checks. Original failure logs remain.

Final complete E2E on each runtime: seven suites / 49 tests pass; three suites /
nine tests retain their existing opt-in skips (real screenshot browser, real
Ollama and live end-user web push). No new skip was added. PAL ongoing/completed
and LIKMS list/detail compatibility cases execute real upstream read requests;
this does not verify the mocked 307 browser-resume path against a live browser.

The legacy SQL performance E2E auto-detected the local database during an initial
run and issued its existing runtime-profile pragmas. It performs SELECTs rather
than application DML; do not describe that initial invocation as a no-database-access
run. The test is now explicitly readonly/fileMustExist, asserts the actual native
connection's readonly flag and leaves journal mode unchanged. Every final E2E run
sets DATABASE_PATH to an eight-row disposable full-schema fixture; its SHA-256
remains unchanged. No production-latency improvement is inferred from that fixture.

Real isolated Redis verification passes: legacy envelopes, namespace, round trip,
TTL expiry, cache-wrap hit and unrelated-key-preserving clear. Frontend checks pass
with zero Svelte errors/warnings. Agent-guideline and diff checks pass.

## Retained boundaries and material limits

- Process-local admission is not distributed atomicity across multiple servers.
- Browser fallback still buffers until its lease closes; streaming would alter
  cancellation/ownership semantics and was not introduced.
- Full revision/timeline behavior and changesCount remain the existing contract;
  history was not silently truncated for a superficial speedup.
- Existing immutable triggers, source-deletion confirmations, PoW/auth/IP handling,
  worker deadlines/reaping and cache-to-archive direction were not removed as slop.
- Equivalent bodies in two exception filters remain separate because their typed
  `@Catch` boundaries are different. Public service delegates remain where callers
  depend on them. Large size alone did not justify new services or a framework.
- The three opt-in external suites remain unexecuted. Passing the described matrix
  is not a proof of all possible inputs or production throughput.

## Artifacts and rollback

Evidence directory: `_workspace/backend-comprehensive-20261203/` (ignored).

- `MODIFIED_FILE.tar.gz`: all 47 incremental changed/new backend paths.
- `DIFF_FILE.patch`: patch relative to the start-of-request working snapshot.
- `VERIFICATION.txt`: exact commands, inputs, literal summaries, exits, hashes and
  preserved/intentional behavior changes.
- `ROLLBACK.sh`: explicit-target restoration, validating all files before writing.
  It requires adjacent `manifest.json` and `original/` and preserves earlier work.
- `SCOPE_COVERAGE.json`, per-domain ledgers and `contract-preservation.json` record
  scope rather than implying that all paths were dynamically executed.

A separate rollback copy restores every original source byte and passes the full
118-suite / 1,589-test baseline. The final manifest is also exercised on another
final-candidate copy and restores the same test-proven tree. An unrelated-edit
fixture is rejected before any write. The actual backend stays modified, with its
final hashes matching the source bundle. No Git reset, unsigned commit, root
pointer update or deployment is part of this task.

## Reusable next-pass prompt

```text
Read the comprehensive verification and coverage ledger before changing LawCast.
Use the final source hashes as the baseline and preserve unrelated working changes.
Do not refactor retained trust boundaries, historical hashes or lifecycle writes
merely to reduce lines. Reproduce a concrete remaining symptom in the owning Jest
runner, patch the responsible owner, and preserve public response/ordering/error
contracts. Validate affected Node 22 and 24 paths, both TypeScript compilers,
real-SQLite invariants and copy-only rollback. Report opt-in skips explicitly.
```

## Publication preparation on 2026-12-04

Backend [Draft PR #262](https://github.com/vientofactory/LawCast-Backend/pull/262)
targets main from `codex/backend-feature-deslop`. Authored commit
`35c27d158e4d693afbe1f8cf3bf5c1883fcea442` is maintainer-PGP-signed and GitHub
verified. Version3.4.1 and its lockfile are synchronized with npm11.13.0; the
dependency resolution tree is unchanged. Both runtime unit/E2E matrices pass
again after the version bump. The current unchanged dependency tree reports14
audit advisories (11moderate/3high); the PR remains draft for that review.
The repository has no Actions workflows; the external GitGuardian check passed,
but that is not backend CI coverage. Saved title/body validation passed after creation. No merge, release
or deployment occurred; root notes and unreleased backend gitlink are unstaged.
Exact publication evidence is in ignored `_workspace/backend-pr-20261204/`.
