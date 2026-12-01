# Consultation classification and search-filter follow-up

## Root cause

The original `frontend/src/lib/utils/notice-consultation.ts` returned `pre_notice` for an explicit null/blank `contentId` before considering `isDone` or the notice period. This made completed notices appear not yet announced. The local archive contains 20,049 persisted completed rows without a snapshot PAL identifier; source lifecycle remains independent.

List mapping also omitted `contentNoticePeriod`: both archive projections/mappers and semantic board normalization lost the date evidence available on detail. The original pre-transfer mock carried an active period despite representing a bill with no consultation; it now has no period.

## Classification contract

- Explicit completion wins; otherwise validate the calendar tokens and reject reversed periods.
- Expired period means ended, including when the PAL identifier is missing.
- Future start means scheduled; the final date stays open through the KST closing day.
- A PAL target and explicit unfinished flag can establish open status without a period.
- Explicitly absent target plus unfinished flag and no period means pre-notice. Missing/malformed evidence stays unknown.
- An open period without a target does not enable the detail opinion action or promise an available submission page.

`consultation-kind.ts` is intentionally mirrored in the independent backend/frontend repositories. Each uses its native module/format conventions; keep their classification contract aligned. The backend uses this same pure classifier for SQLite and cache-only items, avoiding an independent SQL date parser.

## Search ownership

The public board endpoint accepts `consultationStatus=pre_notice|open|ended|scheduled|unknown`, rejects unsupported values and keeps legacy `isDone` inputs. The frontend normalizes links, preserves selection through search/pagination/back navigation and exposes a removable active chip. Selecting the consultation filter clears the legacy completion flag; direct API clients may intersect both.

`prepareConsultationDatabase` registers a deterministic, five-argument SQLite function through TypeORM's `prepareDatabase`. Any independently constructed DataSource that executes this filter must install the same hook. The current KST date is a query argument, not implicit SQLite local time. The query uses event-first indexed latest `contentId` and canonical `noticePeriod` values, preserving explicit null updates, and summary-state completion. Filtering happens before totals/offset/limit/rank slicing. No schema migration or archived-row mutation occurs.

Archive list/offset/ranked paths, keyword/cache merge, scoped notice-number lists, semantic fallback, exact candidates and weak candidates carry the filter. Filtered weak hits retain their existing metadata-free presentation rather than inventing a submission target. Dates survive archive, semantic and bootstrap-cache mappings. The diffchain overlay updates the canonical period too.

## Verification and delivery

Exact commands, exit statuses, baseline/modified/independent-copy rollback results and original SHA-256 hashes are recorded in `/private/tmp/lawcast-consultation-fix/VERIFICATION.txt`. Artifacts and screenshots live beside it. The local read-only corpus classification found 21,404 ended, 403 open and 1,257 pre-notice rows; a warm full aggregation took 87 ms. This is not a concurrent production latency benchmark.

The board's 23 static design findings predate this change; complete-source comparison preserves the same error-rule counts. The design CLI reports a stale bundled snapshot; selected browser checks do not replace the full frontend commit gate.

Changes are local on `codex/consultation-status-filter`; no commit, version bump, release or deployment was requested. Preserve unrelated root-memory WIP. Before a later frontend commit, run the full `npm run test:e2e:all` gate on staged final source, including real-backend integration.

## Subsequent authorized release

The local-only delivery statements above describe this implementation checkpoint. See [release verification](release-verification-20261201.md) for the later review, CI repairs, signed commits and production deployment evidence.
