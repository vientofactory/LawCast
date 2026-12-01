# Consultation SQL short-circuit optimization

## Measured root cause

The consultation filter's SQLite function arguments were evaluated eagerly. Even persisted completed rows
loaded latest `contentId` and `noticePeriod` through two correlated event/detail lookups before the JavaScript
classifier immediately returned `ended`. `EXPLAIN QUERY PLAN` already showed indexed notice/event-first seeks;
there was no global history scan or missing history index to repair.

`backend/src/utils/consultation-sql.ts:39` now emits a lazy SQL `CASE WHEN EXISTS` completion guard, with both
history expressions and the JavaScript function in the unfinished-only branch. Its callback receives `isDone=0`
there because completion was already excluded. No classification contract, JSON explicit-null behavior,
event-height/detail-ID ordering, missing-summary behavior, KST date input, pagination or semantic ranking changes.
No new index, schema migration, TTL cache, materialized state or source database write is needed.

## Evidence

The benchmark opened the local database readonly/query_only and pinned one read transaction. It compared
all 23,064 ordered notice-number/classification pairs and 24 query cases: every status's count, both first-page
sort directions and offset-200 pages, plus legacy flag/date/keyword/ranked intersections. All result hashes match.
The report includes both EXPLAIN plans and seven alternating-order timing samples per arm after a warmup.

Representative local medians, baseline to modified:

| Case | Baseline ms | Modified ms |
| --- | ---: | ---: |
| Open count | 55.146 | 23.664 |
| Ended count | 56.357 | 24.126 |
| Open ascending first page | 54.404 | 7.444 |
| Scheduled descending first page (empty) | 57.278 | 10.344 |
| Open descending first page | 0.222 | 0.225 |

Full-scan classifier calls fell from 23,064 to 1,660. Small recent-page queries containing only unfinished
candidates are intentionally unchanged. Counts still scan candidate archive rows; this is not an index-backed
constant-time count or an end-to-end production latency claim. Raw page benchmarks project notice numbers,
not full TypeORM hydration; service regressions separately verify count/offset/rank and overlay semantics.

## Regression and delivery

The new real-SQLite spy test fails on the original expression (six classifier calls instead of five) and passes
with the SQL guard. An additional test keeps archive rows without a summary state in the unfinished path.
Existing explicit-null latest-value and legacy `isDone` intersection cases remain.

Evidence, raw EXPLAIN/timings, follow-up-only patch, hashes and independent-copy rollback live under
`/private/tmp/lawcast-consultation-sql/`; `VERIFICATION.txt` records exact final commands/results. The baseline
is the previous uncommitted feature, including the subsequent dialog placement change. Its earlier package
must not be used to discard newer work accidentally.

Local branch: `codex/consultation-status-filter`. No commit, version bump, release or deployment. Frontend
source and prior unrelated root memory WIP remain unchanged by this optimization.

## Subsequent authorized release

The local-only delivery statements above describe this implementation checkpoint. See [release verification](release-verification-20261201.md) for the later review, CI repairs, signed commits and production deployment evidence.
