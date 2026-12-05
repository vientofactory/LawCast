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

## Recent home API evidence gap (2026-12-04)

The public `/api/notices/recent` response reproduced the screenshot: recent NSM rows had
`contentId: null` but omitted `isDone` and `noticePeriod`. The home SSR mapper already
preserves those fields; the classifier correctly keeps incomplete evidence `unknown`.
Crawl/summary cache writers do not consistently carry archive completion/period metadata.

`backend/src/controllers/api.controller.ts:208` now batches the returned notice numbers through
`getArchiveNoticesByNoticeNums`, reusing the board reader's current summary and diffchain overlay.
Only `contentId`, `isDone` and `noticePeriod` are overlaid. Cache ordering, AI summaries,
attachments and unmatched cache-only entries stay intact; empty lists skip the archive read.
The archive read adds a database dependency to this endpoint, as on the board, rather than
inventing an unfinished state for every cache entry or changing the classifier globally.

The HTTP regression in `backend/src/controllers/api-isolation.spec.ts:36` fails on the original
controller and passes after the change. It covers all five classifications, expired periods,
one batch, order/payload preservation, cache nonmutation and empty-list short circuit.
Related backend suites: 65 passes; existing home/board browser checks: 2 passes.
Backend TS6/TS7, focused ESLint/Prettier, frontend `npm run check`, and guideline checks pass.
Source copies, hashes, patch, literal test logs and independent-copy rollback evidence:
`/private/tmp/lawcast-home-consultation/VERIFICATION.txt`.
Local branch: `codex/recent-notice-consultation`. No commit or production deployment.

### Authorized release and production verification (2026-12-04)

The subsequent deployment request released backend 3.4.2 through signed source commit
`066f00f03b88af6fd0418b3b8c14df51ea80d57d`, [backend PR #263](https://github.com/vientofactory/LawCast-Backend/pull/263),
GitHub-verified squash SHA `87f988a58688d39ff0333dcc34c06d79cace2cf0` and the maintainer-PGP-signed
annotated tag [backend-v3.4.2](https://github.com/vientofactory/LawCast-Backend/releases/tag/backend-v3.4.2).
The tag signing fingerprint is `04B8807C90356AD507038C9B5833CA6C4D52602A`, approved primary
`9E6D413B62D9507D20BFF5247D8F151D0BBB09A1`; exact target and remote object identity match.

[Root PR #97](https://github.com/vientofactory/LawCast/pull/97) changes only the backend gitlink.
Its GitHub-verified squash SHA `0f5930f1a984f3b8b0133a2790c72e49300cd10d` triggered the actual
[main push CI #47291694575](https://github.com/vientofactory/LawCast/actions/runs/47291694575), which succeeded,
including both production deploy jobs. The semantic-search job's change guard skipped its unchanged
service; this was not a new semantic-search deployment. Backend log markers report
`version=3.4.2 compiled_workers=2 no_ts_loader=true` and `root=0f5930f1a984 backend=87f988a58688`.
Backend PR CI #47289938491 and backend main CI #47290796586 also succeeded on Node22/24.

Final local gates passed: backend lint/typecheck/build and 127 suites / 1,698 tests;
frontend lint/check (0 errors / 0 warnings); semantic-search ruff/format and 421 tests;
source guidelines. npm11.13.0 actual installs kept both service lockfiles synchronized.
Public API version/health returned 3.4.2/healthy. All ten recent records carried the previously
missing completion/period evidence. A fresh actual Chrome navigation showed all five recent
cards as `입법예고 전`, replacing the prior all-unknown state without inventing active consultations.

Backend and frontend remain clean persistent `dev` branches; the root verification feature branch
matches deployed main and all three service gitlinks, with original unrelated memory WIP retained.
The publication contract was validated locally and on remote readback after every edit.
Detailed commands, literal outputs, signatures, payloads and copy-only rollback remain in
`/private/tmp/lawcast-home-consultation/VERIFICATION.txt`. Production rollback was not performed;
use a signed backend revert feature PR/new patch release, then a new root pointer/main push,
not a historical root pointer alone, because deployment follows submodule remote main.
