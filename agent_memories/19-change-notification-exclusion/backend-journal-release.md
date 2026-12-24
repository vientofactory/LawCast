# Backend-only journal release

## Scope and isolation

The user explicitly requests backend deployment while frontend work remains in
progress. Independent backend/root worktrees preserve all active FE source,
branches, gitlinks and unrelated root/backend lock changes. The global local
worktree gate is reported honestly rather than clearing user work to make it pass.

Backend PR276 head: `712154d94e18ffb3b10f91ba4b22e298267d0e37`.
Signed release merge: `216aed03ac3751b4f5bbf223a5115351fa950594`, with main
parent `f82fae6` and reviewed PR parent `712154d`; version4.2.0.
Root base: `06362a8`. Frontend stays `e16db82`; semantic-search stays `c2b2f923`.
Held filter PR274 is not included and remains Draft. Its separate v6 shadow
container ID/cohort must remain unchanged.

## Verification and activation

The merged tree is identical to the reviewed head. It passes135 suites/1,809 tests,
six deterministic integration suites/47 tests, lint, API/native TypeScript,
strict scripts checks and source guidelines. All three PR commits and the
exact two-parent merge verify against approved maintainer primary
`9E6D413B62D9507D20BFF5247D8F151D0BBB09A1`.

The existing log volume has private directory `/app/logs/notification-deliveries`
(UID1001, mode0700); actual app-user create/write/read/delete probes pass.
Enable only `NOTIFICATION_DELIVERY_JOURNAL_DIR` in the protected backend env.
Do not change shared Compose, which would also force a sidecar redeploy.
Pre-existing env backups are preserved in protected server storage; no contents
are printed. Parent log/DB permissions remain unchanged.

Follow the canonical signed backend release then root backend-pointer PR/main-push
workflow. A submodule merge or a green root PR is not a deployment. Verify the
actual post-push deploy, runtime version4.2.0, configured journal, private storage,
record files/counts and unchanged FE pointer/sidecar/shadow identities. Do not
send a synthetic user-facing alert to populate the journal.

## Rollback and evidence

Previous backend: `backend-v4.1.0` at `f82fae6`; previous root main `06362a8`.
Roll back the backend pointer through the signed root PR workflow and restore
only the journal env setting, preserving unrelated env updates. No archive DB
migration is introduced. Keep journal/shadow data rather than deleting it.

Private execution evidence and original working-tree snapshots:
`_workspace/notification-delivery-deploy-20261224/`. This note records deployment
preparation; final runtime/run identities are recorded in the owning
[backend release](https://github.com/vientofactory/LawCast-Backend/releases/tag/backend-v4.2.0)
and root PR after the actual post-push workflow and live verification.
