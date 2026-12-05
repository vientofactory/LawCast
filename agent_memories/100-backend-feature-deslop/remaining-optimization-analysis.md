# Remaining backend optimization opportunities

Status: this is the earlier analysis snapshot. See [comprehensive implementation](comprehensive-implementation.md) for subsequent patches, retained contracts and final regression evidence.

## Scope and status

Analysis date: 2026-12-03 Asia/Tokyo. Baseline is the existing uncommitted
`codex/backend-feature-deslop` candidate, not the released backend. This follow-up
changes no backend source, tests, package files, database or runtime configuration.
It examines archive reads/candidate selection/revisions, change-history reads,
notification delivery/limiting and NSM list fallback. It is a targeted follow-up,
not a complete performance or security audit of every backend feature.

The previous change removed duplication and assigned three read responsibilities;
it did not establish a production latency improvement or finish decomposition of
`NoticeArchiveService` (still 4,366 lines). Large size is a navigation signal,
not proof of waste. The next changes should address concrete behavior first.

## Recommended order

1. P1: guarantee forward progress in snapshot-artifact candidate selection.
2. P1: avoid proposal-body projection for list-only consumers.
3. P2: share the default detail's latest-field read.
4. P2: reserve Discord send slots across overlapping producers.
5. P2: preserve resume position and whole-scan page budget in browser fallback.
6. P3: specialize revision-only reads before restructuring the remaining service.

P1/P2/P3 here are implementation priorities, not production incident severities.
The first, second, third and fourth items have fixture reproductions. The fifth
and sixth are source-derived mechanisms whose production cost is unmeasured.

## 1. Snapshot candidate starvation

### Evidence

`backend/src/modules/notice/notice-archive.service.ts:3189-3236` fetches PAL and NSM
rows with `take: limit` before filtering blank PAL links and NSM rows whose latest
chain-head `contentId` is already PAL-enriched. Immutable snapshot `contentId`
remains NULL for those NSM rows. The excluded rows therefore remain at the head
of the next source query.

`backend/src/modules/crawling/archive-orchestrator.service.ts:271-278` consumes
that filtered result and further limits NSM captures to 20 per run. A smaller
filtered result can be mistaken for lack of work, although later eligible rows
exist. Failed captures can additionally retain the same missing-artifact head;
that fairness hypothesis needs its own repeated-run test.

The disposable probe uses the actual compiled selector with repository doubles
that honor ordering and `take`. Six source rows have four newly PAL-enriched head
rows and two eligible tail rows. `limit=3` returns `{pal:[],nsm:[]}` twice, selecting
the same excluded head both times. A wider control reaches notice numbers
2200102 and 2200101. This proves the fixture mechanism, not current production
backlog size. No live database was opened.

### Narrow change and acceptance

Own this in archive artifact-candidate selection, next to the existing artifact
support. Walk bounded ID/keyset pages while preserving the original source cursor
until enough eligible rows or real exhaustion. A hard scan budget must expose
continuation/progress across runs; simply increasing `limit` or oversampling by a
fixed factor does not guarantee progress. If pushing eligibility into SQL, retain
latest-event-height/detail-ID and explicit NULL/blank semantics; an ANY-history
contentId predicate is not equivalent.

Prove real-SQLite filtered-head/eligible-tail behavior, repeated-run progress,
active/current-Assembly scope, absent/cleared chain values, PAL blank links,
failed-capture fairness, request caps, bounded scans, event-loop yield and index
plans. Do not remove chain-head exclusions or weaken immutable artifact fills.

## 2. List reads fetch an unused proposal body

### Evidence

`notice-archive.service.ts:1969-1999` includes `proposalReason` by default in the
latest-field projection. List-only callers at lines 2130, 2167, 2325 and 2409 use
the default, then map through `notice-archive.helpers.ts:39-65`, whose output has no
proposal-reason field. The ranked-card path at line 2280 already passes `false`;
this is an existing fitting pattern, not a new abstraction requirement.

The actual `getArchiveNoticesByNoticeNums` method requests eight fields including
the body, then returns no body field. A separate in-memory SQLite fixture invokes
the actual latest-field SQL for 20 notices with one 64 KiB reason each. Returned
string-value bytes are 1,310,860 with the body versus 140 without it: exactly
1,310,720 bytes (1.25 MiB) of unnecessary selected values for that fixture. This
is not a production latency/RSS/CPU measurement and does not imply every real
notice has a latest body of that size.

### Narrow change and acceptance

Use the existing list projection option for the four list-only consumers. Keep
body reads for default detail and restart-cache reconstruction (`:2585`, `:4290`)
and for exports/revisions where content is part of the contract. Do not make the
helper default false globally without tracing those consumers.

Prove all list return payloads, order, totals, lifecycle, explicit NULL clears and
summary state remain identical; assert the requested field list excludes the
body only on list paths. Extend the existing ranked-page projection regression
at `notice-archive.service.spec.ts:4494-4540` to the other list variants. Measure
selected bytes and warm/cold latency separately before claiming speed gains.

## 3. Default detail reads latest fields twice

### Evidence

`notice-archive.service.ts:2567-2615` first invokes the list overlay, which reads
eight fields, then calls `getLatestFieldValuesForFields` again for 13 detail/alias
fields. Both reads concern the same notice; `noticePeriod` overlaps. The fixture
records exactly two latest-field reader calls. This is not a claim that the whole
detail endpoint makes only two SQL calls: artifact, summary, integrity and revision
metadata have separate reads.

### Narrow change and acceptance

Read the union of required fields once, then apply the existing list and detail
field semantics from the same map. Keep domain-specific application explicit;
do not introduce a general-purpose overlay framework. Preserve canonical/legacy
alias precedence, absent versus explicit NULL fields, proposer/period/session
repairs and snapshot authority for fields with no event. State/metadata snapshot
consistency should be tested under an interleaved append; do not accidentally
promise transaction-level consistency that the endpoint never had.

Prove one latest-field call for the default-detail path, unchanged response
fixtures, repaired chain-head fields, historical revisions and legacy boundaries.
The existing detail-chain-head specs are a starting point, not complete proof.

## 4. Notification rate limiting lacks a shared reservation

### Evidence

`notification.service.ts:319-349` awaits `waitForRateLimit` before send; the check
at lines 1109-1141 only reads timestamps and sleeps. Timestamps update at
1147-1163 after successful send. Two overlapping calls can both pass before either
send updates state. The mocked-send probe runs the actual common delivery method:
for the same webhook, both sends start before either completes, despite the
configured 1,000 ms per-webhook interval. The measured sub-millisecond gap is a
fixture observation, not a Discord throughput benchmark. Network send count is 0.

Do not blame only the four-category batch concurrency: the normal change producer
explicitly sets `concurrency:1` in `change-tracking.service.ts:974-984`. That does
not serialize the separate new-notice and change buffers or a next window while a
previous send is in flight. `notification-batch.service.ts:61-75` has independent
buffers, and `notification-digest-buffer.ts:45-60` detaches pending before dispatch.

### Narrow change and acceptance

The common NotificationService transport boundary should reserve global and
per-webhook slots atomically within the process, with abortable waits and cleanup.
Do not improve apparent throughput by simply parallelizing webhook sends. Do not
assume Redis timestamp persistence provides atomic reservation across processes;
a multi-instance guarantee is a separate architectural requirement.

Use a controlled clock and delayed transport to test overlapping new/change
batches, same/different webhook IDs, global spacing, failures, abort-before-slot,
abort-during-wait and shutdown. Preserve permanent-versus-temporary failure
classification, 429 handling and existing digest aggregation. Current evidence
does not establish production 429 frequency or duplicate delivery.

## 5. NSM browser fallback repeats pages and resets its budget

### Evidence

`crawling-core.service.ts:438-513` starts a browser fallback at page one after
HTTP pages were already yielded. Lines 470-478 fetch/parse/delay those earlier
pages before discarding them. The browser helper initializes `pagesCollected=0`
and compares only that fallback count with the original `maxPages` (449,486,496).
All/pending callers pass the original options at 940-945 and 1244-1252.

Source-derived example, with sufficient source pages: two HTTP pages already
yielded and `maxPages=3` can yield three more fallback pages (five total), while
navigating the already-delivered first two pages again. This was not executed
against a live portal. Any required initial session/challenge warm-up must be
established before removing a first-page navigation.

The helper also buffers all fallback results, closes the browser lease, and only
then yields. That delays first downstream consumption and grows memory with
remaining pages, but streaming would alter lease lifetime and cancellation; it
should not be bundled casually with the page-budget correction.

### Narrow change and acceptance

First make resume position and remaining whole-scan budget explicit in the
existing list/fallback owner. Then evaluate streaming independently. Verify a
307 after k successful pages, actual requested URLs, exact yielded page count,
zero/undefined budgets, empty/last pages, partial failure, cancellation and browser
cleanup. Existing core tests cover source/config/disabled behavior; the focused
inspection found no direct 307-list/maxPages regression.

The duplicate all/pending retry loops at 909/1217 are lower-priority scaffolding:
every entered first iteration returns or throws, so they do not themselves make
repeated attempts. Negative configured retry counts currently suppress scanning;
removing the loop changes that edge behavior. Label cleanup as structural work,
not a measured retry speedup.

## 6. Revision-only requests load the entire timeline

### Evidence

The default no-revision/no-timeline detail path is already optimized and should
stay so. But `notice-archive.service.ts:2483-2506` calls
`getCompleteNoticeChangeTimeline` whenever a revision is requested, even if
`includeTimeline` is false. `change-tracking.service.ts:1082-1116` loads all events
for that notice and all their details; the archive path clones/sorts them before
folding the requested revision. The controller at `api.controller.ts:406-428`
only returns the timeline when explicitly requested.

This is a source-confirmed unbounded-per-notice history path, not evidence that
real histories are currently large or that it dominates normal detail traffic.
Full history is intentionally needed for complete exports/timeline responses.

### Narrow change and acceptance

Measure event count, detail bytes and heap for revision-only requests. If
material, specialize the projection/reconstruction query for the requested bound
while independently obtaining head revision and legacy-boundary metadata.
Preserve the baseline snapshot, explicit clears, field aliases, ordering by event
height, requested-versus-head validation and historical `isDone`. Do not just cap
the timeline or drop older details: that changes the reconstructed answer.

Prove byte-equivalent historical outputs on zero-event, legacy-boundary,
renumbered, deleted, explicit NULL, same-time and large-history fixtures before
claiming a resource improvement. Public pagination for explicit timeline clients
must remain unchanged.

## Remaining structural work

Five archive entry points repeat summary-state enrichment followed by chain-head
overlay and DTO mapping (2052,2142,2224,2286,2330). After the projection changes,
a list reader/projection owner can unify that pipeline while keeping ranked-page
hydration bounded to the visible slice. The four public summary-page delegates
introduced earlier are legitimate existing API entry points, not wrappers to
remove solely because they delegate.

The remaining archive service still mixes list reads, revision reconstruction,
artifact selection/fill, upsert identity handling, lifecycle transitions and event
append coordination. Extract along those actual boundaries, not arbitrary
500-line chunks. In particular, lifecycle writes around 985-1724 and upsert/event
paths around 566-984 and 3489-4014 must retain archive immutability, identity
resolution, summary state, event hashes and notification suppression as one
coherent operation. Moving those writes first is higher risk than cleaning read
projections; creating one generic repository/service per method would add slop.

Notification embed formatting is still colocated with transport/rate limiting in
`notification.service.ts` (1226 lines). Separating pure formatters may help later,
but the common send path already exists. A new universal notification framework
has no demonstrated need. Further change-tracking decomposition should likewise
separate reads from the serialized append invariant, not duplicate audit/queue
services that already exist.

## Already addressed: do not reintroduce work

- SQL bounded-event CROSS JOIN, partial-index maintenance queries and quote
  lookup are already optimized; see [SQL audit](../97-backend-sql-optimization/).
- Ranked board cards already hydrate only their visible page and omit bodies.
- Summary-backfill hydration already seeks IDs, filters lifecycle after hydration,
  preserves cursorCount and yields. Do not restore a broad lifecycle-index scan.
- Scheduler/archive-sync consumers already skip redundant LIKMS pending scans
  (`crawling-scheduler-pending-support.ts:317-339`,
  `archive-sync-phase-executors.ts:1121-1149`).
- Mirror upload and full audit work already run in supervised child workers.
- Digest buffering already aggregates producer batches; do not replace it with
  one notification per event or treat Discord preview length as a batch limit.

## Verification and evidence

Only disposable fixtures were executed; no production benchmark, browser crawl,
Discord request, full test rerun, commit or deployment occurred in this follow-up.
The previous 1,589-test pass belongs to the earlier implementation, not proof
that these newly analyzed conditions are covered.

Evidence is in ignored `_workspace/backend-deslop-next-20261203/`:

- `read-path-probe.ts` / `read-path-results.json`: actual list/detail methods and
  actual latest-field SQL on an isolated in-memory SQLite fixture; exit 0.
- `notification-overlap-probe.ts` / `notification-overlap-results.json`: actual
  common send path with mocked transport; exit 0, external sends 0.
- `snapshot-candidate-probe.ts` / `.json`: actual selector with bounded repository
  doubles, repeated head starvation and wider control; exit 0.
- `compiled-body-verification.json` and snapshot-probe metadata verify probed dist
  method bodies match current TypeScript compilation. The first comparison used
  mismatched comment-emission settings; using the project's `removeComments`
  setting resolves that diagnostic difference.
- Strict checking for all probes, exit 0:

```bash
backend/node_modules/.bin/tsc --strict --noEmit --target ES2023 --module commonjs \
  --types node --typeRoots backend/node_modules/@types --skipLibCheck \
  _workspace/backend-deslop-next-20261203/*-probe.ts
node _workspace/backend-deslop-next-20261203/read-path-probe.ts
node _workspace/backend-deslop-next-20261203/notification-overlap-probe.ts
node _workspace/backend-deslop-next-20261203/snapshot-candidate-probe.ts
```

`source-hashes.json` records 336 backend TypeScript files for the read-only check.
Follow-up implementation must add the cases to the owning first-party Jest suites,
not make these diagnostic scripts a second CI test runner. Only measure speed
on disposable consistent snapshots after response/side-effect equivalence passes.

## Reusable implementation prompt

```text
Implement only the selected opportunity from remaining-optimization-analysis.md.
Read AGENTS.md, backend-testing-notes.md and that opportunity's preservation rules.
Turn its isolated reproduction into a regression in the owning Jest suite.
Run against the unchanged source, implement at the existing responsible owner,
and verify unchanged API/SQL-order/lifecycle/hash/notification contracts.
Keep structural extraction separate from new behavior and runtime measurements.
Record before/after tests, query/request/byte counts and copy-only rollback.
Do not deploy, change versions or broaden scope without the user's request.
```
