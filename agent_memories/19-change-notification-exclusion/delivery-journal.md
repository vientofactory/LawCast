# Outbound notification journal

## Initial preparation state

The policy shadow reconstructs change-event decisions, not actual notification
contents or provider receipts. Production 4.1.0 has batch logs but no outbound
content journal. A separate opt-in implementation is prepared in
[backend PR276](https://github.com/vientofactory/LawCast-Backend/pull/276), signed
head `f3f899259cb40452d73bbc5f5b5f02e5328f4646`, based on main `f82fae6`.
It does not include the held filtering candidate PR274. Both PRs were Draft at that checkpoint.

The user initially approved reviewing and deploying only the recorder, then
explicitly requested **deployment wait** because frontend/root work is ongoing.
No production code, configuration, container, filter or observer was changed.
The production probe returns version 4.1.0, journalConfigured=false and
journalCodePresent=false. Do not describe collection as started.

## Ownership and semantics

`backend/src/modules/notification/notification-delivery-journal.service.ts`
owns the bounded asynchronous JSONL writer. Its `begin` boundary captures the
rendered legal-notice content and local recipient ID; `finish` pairs the client
outcome, before unrelated cache/subscription bookkeeping. The provider calls,
payloads, admission, digest timers and retries remain unchanged.

**HIGH:** `discord-webhook-node` 1.1.8 resolves after scheduling an unawaited retry
on HTTP429 (`node_modules/discord-webhook-node/src/classes/webhook.js`, `send`).
Therefore the journal labels Discord completion `library_resolved`, never
provider acceptance. Hidden retries and their outcomes remain unobserved.
Web Push attempts are recorded separately, with HTTP status when available.
Neither channel provides evidence that a user read or displayed a notification.

Credentials, endpoints, error strings, admin bodies and discussion bodies are
excluded. Legal-notice content and source/event membership remain operator-only.
The writer uses a private directory, 0600 files, at most eight 8-MiB segments,
and a 1,000-row/8-MiB queue. New segment creation removes expired/over-budget
owned files; empty failed segments also count against the file limit. Async
telemetry is best-effort, not an outbox or exactly-once delivery ledger. Gaps,
partial tails, evicted history and crash loss must remain explicit in analysis.

The read-only offline report separates invocation counts, recipient fan-out,
retry attempts and logical messages. Exact display-repeat and fixed-window
models are upper bounds, not actual savings or semantic/urgency judgments.
See the owning [operator guide](https://github.com/vientofactory/LawCast-Backend/blob/f3f899259cb40452d73bbc5f5b5f02e5328f4646/docs/notification-delivery-journal.md).

## Verification and resumption

Node24 local gates pass 135 suites/1,803 unit tests and six suites/47 integration
tests, lint, both compiler implementations, strict report CLI and source guidelines.
Real localhost Discord POST bodies match stored payloads for HTTP204/400.
Push retries use a fake client and record HTTP503 then201 without credential
retention. Disk failure, overflow, rotation, symlinks, incomplete joins, privacy,
shutdown and retry/fan-out analysis are covered. Independent rollback restores
the original main tree and its 52 selected tests. The CLI roundtrip fixture has
four invocations, three logical recipient messages and two exact repeats; these
are synthetic local numbers, not production measurements.

Evidence and independent rollback artifacts are under ignored
`_workspace/notification-delivery-journal-20261224/`. The branch worktree is there
as `backend/`. Its version 4.2.0 is a candidate, not a published release.
Before deployment, finish PR review/required CI, reconcile other root work, and
follow the signed release and root-pointer deployment workflow. Enable
`NOTIFICATION_DELIVERY_JOURNAL_DIR=/app/logs/notification-deliveries` only in that
normal deployment. Preserve the existing v6 shadow and its separate review gate.

## Review and storage readiness (2026-12-24)

The resumed review uses two signed commits: structural refactor `6841525` and
separate correctness fixes at final head `712154d94e18ffb3b10f91ba4b22e298267d0e37`.
Original report output was locked with a Jest snapshot before structural edits.
The analyzer's complexity falls from 68 to 3; its extracted helpers are at most9.
The duplicate HTTP status classifier preserves strict comparisons and precedence,
reducing `categorizeWebhookError` from19 to14. All reviewed production functions
are at most15. The initial 37 journal/report tests and full1,803 tests pass after
the structural-only commit.

Three pre-fix regressions fail as expected, then pass after the fixes:

- Large event membership metadata exceeded the entire row budget and lost the
  rendered body. `snapshotSource` now bounds optional metadata independently at
  32KiB; oversized/cyclic metadata receives an explicit omission marker while
  the content/result remain recorded. Provider dispatch is unchanged.
- `rotate` used to chmod arbitrary existing configured directories. The new
  `prepareDirectory` requires private application-owned storage and does not
  rewrite shared directory modes. A startup write probe reports readiness and
  contains storage failure without blocking provider dispatch.
- The image never created `/app/logs`, so a Docker-created named volume was
  root-owned. The Dockerfile now seeds the private subdirectory before ownership
  setup and `USER nestjs`; existing volumes still require one-time provisioning.

**HIGH:** a real non-root production probe initially failed because `/app/logs`
was UID0/GID0 mode0755, despite its rw mount. Only the empty dedicated directory
`/app/logs/notification-deliveries` was created and assigned to the observed
application UID1001/GID65533 with mode0700. Parent permissions and the DB volume
were not changed. An actual default-app-user create/write/read/delete probe then
passes, and its temporary file is removed. This is storage readiness, not a
notification send or a collection event. No backend restart or code/config
activation occurred; the runtime flag remains absent/false.

Final local Node24 tests pass135 suites/1,809 tests and the original six integration
suites/47 tests. Lint, both TypeScript compilers, strict CLI checks and guidelines
pass. Six added cases cover metadata preservation, existing shared directory
protection, fresh-image setup, cyclic metadata, startup probe cleanup and read-only
startup recovery. Docker image construction itself is unrun locally (no Docker CLI);
fresh-image setup has a source-level regression and the existing live volume has
an actual app-user write probe. Normal deployment must still build the image.

The user reconfirmed that other frontend/root work is in progress and chose
**prepare until deployment, preserve other changes**. PR276 was Draft at that checkpoint; PR274
was untouched. The official worktree gate is not clean because ongoing work remains;
never discard it to claim deployment completion. Root-pointer publication, service
merge/release, environment activation and deployment are still pending.

Latest evidence, full scorer tables, expected-failure reproductions, production
readiness probe and independently tested rollback artifacts:
`_workspace/notification-delivery-journal-review-20261224/`.
Latest CI run for the final PR head:
https://github.com/vientofactory/LawCast-Backend/actions/runs/51537568813
The final outcome must be read from `ci-final.json` in that evidence directory.


## Backend-only release authorization

The user subsequently explicitly approved backend-only deployment, preserving
active FE and unrelated workspace changes, and approved maintainer-signed
two-parent PR merges into backend/root main. PR276 is merged as
`216aed03ac3751b4f5bbf223a5115351fa950594` and tagged `backend-v4.2.0`.
See [the rollout record](backend-journal-release.md) and owning GitHub Release
for the final deployment/runtime state. The filtering PR274 remains Draft.
