# Change Notification Policy Delivery Integration

## Connected production-code path

Both `NoticeArchiveService` append paths now forward full persisted detail values
and before/after context to `ChangeTrackingService.dispatchChangeNotification`.
The existing created/bootstrap/backfill/suppression gates run first. Policy
suppression happens before the 100ms queue and 30s/120s digest buffer. Surviving
payloads use only projected fields; original events, details, hashes, revisions
and proposal-summary reset behavior are preserved.

Changed fields use their authoritative persisted detail values in the context.
This prevents normalized snapshot whitespace from contradicting newline-preserving
proposal detail values and accidentally forcing every decision to fail open.
Unchanged context fields still come from the actual chain baseline and after-state.

An optional internal `notificationCategory` carries the common classification to
Discord and Web Push, for singles and digests. Complete value payloads use
semantic event direction, while legacy/partial callers retain original routing.
Reopening, restoration and renumbering no longer become ending/deletion merely
because `isDone` or deletion metadata appears in changed fields.

No schema, external API, dependency, source-detection confirmation, hash canon or
production deployment was changed. No external Discord or push recipient was used.

## Mock change dataset and transport boundary

`backend/src/modules/notification/fixtures/change-delivery.fixtures.ts` contains
**57 explicit before/after mock records** and independent expectations:

- 20 no-send cases.
- 33 regular-change cases.
- Two ending cases, one PAL transition and one deletion case.

The data includes minimized local-history regressions and synthetic edge cases:
proposal headings/spacing, number/negation/punctuation differences, institution
aliases versus actual changes, dates/periods, complete versus partial sessions,
identity/proposer changes, source gates, unknown fields, ending/reopening,
deletion/restoration, timestamp correction and mixed events.

`change-notification-delivery.spec.ts` adds **21 orchestration scenarios**, for
**78 passing tests** in total. These use real Nest providers, in-memory SQLite,
real event/detail append logic, tracking queue, digest buffer, batch processor,
Discord embed formatting and the actual Discord webhook HTTP client. Receivers
are restricted to an ephemeral localhost HTTP server.

The Web Push service and its formatting/retry/deactivation logic are real; only
the encryption/provider client is replaced with an HTTP-backed mock. This proves
application delivery behavior, not browser notification display, real provider
VAPID acceptance or Discord production authentication.

Additional scenarios cover all four digest categories, a mixed-category batch,
projection/count/link consistency, missing/contradictory values, no recipients,
collection/manual/automatic flushing, in-flight disposal, unfinished collections,
Discord 403, push 429/503 recovery and push 410 deactivation. Retries do not
re-dispatch Discord or append duplicate history rows.

Public archive upsert and isDone synchronization paths are exercised separately,
including immutable original content, retained detail rows/hash, summary reset
and consecutive revision comparison links.

## Edge cases found while integrating

### Existing invalidation versus a new invalidation

The event builder labels changes to already-invalidated snapshots as invalidated.
A blanket preservation of every invalidated event therefore revived harmless
timestamp spelling/correction events. Policy version 3 now suppresses these only
when both contexts establish the same known invalid lifecycle and every detail
is equivalent, presentation-only or management-only. Missing, active, conflicting
or substantively changed context still preserves explicit invalidation.

The pinned 55,362-event local replay retains exactly the previous policy-v2
outcomes and input digest; the narrowed boundary is additionally tested with
synthetic stable-deletion and contradictory-active cases.

### Closing the 100ms tracking queue

The previous tracking destructor only stopped audits. Accepted notifications
could remain in its timer/collection queue after the batch buffer had closed.
The tracking flush tail now serializes timer/manual/disposal flushes. Disposal
releases collection depth, waits for prior flush work, drains accepted entries
and flushes the downstream buffer before awaiting audit shutdown. Existing test
mocks were updated for the downstream flush contract.

Negative controls prove the actual path is exercised: bypassing policy fails
25 of the 78 tests; restoring the old destructor fails three. Changes are
restored in `finally` and hash-checked after each control.

## Verification and rollback

- Independent policy: 166 tests passed.
- Local receiver path: 78 tests passed; per-case runner results are in
  `_workspace/notification-policy-delivery-20261211/delivery-results.json`.
- Complete backend regression: 131 suites / 1,965 tests passed.
- Existing diffchain e2e: 14 tests passed.
- API/native compiler checks, lint and build passed; agent-guideline violations: 0.

`_workspace/notification-policy-delivery-20261211/VERIFICATION.txt` records exact
commands, input/result/exit evidence, original and modified hashes, negative
controls and a copy-only rollback. That rollback restores the previous unconnected
dispatch and policy v2, removes only the newly added delivery fixture/spec, and
preserves the existing uncommitted prototype instead of deleting it. The sender
checkpoint observes one queued noise event before/after rollback and zero with
the working integration. The working code stays connected; deployment is separate.
