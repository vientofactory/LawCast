# Read-only Notification Shadow Observation

## Ownership and installation

The candidate filtering code remains unchanged at policy version 5. Backend observer source commit is `d4dbd1fb336b7ece4e5b67b6d9897b3801332fa3`, extending the existing PR274 feature branch. It does not merge main or replace the live application. The independent bundle fingerprint is `16e878d56f4772b058167aaff7326d5a49204ef0a230e14d17bbf046d530b642`.

The user explicitly requested a background measurement foundation before deciding merge readiness. After the user enabled the existing VPN, SSH `root@10.20.0.1` connected. The observer runs as the separate Docker container `lawcast-notification-shadow`, using the already-deployed backend image, no network, a read-only root and read-only source volume, non-root identity, 0.25 CPU, 384 MiB and a private evidence bind. Restart policy is `unless-stopped`. No production app restart, notification gate activation or schema migration is part of this setup.

Server directory: `/root/lawcast/_workspace/notification-policy-shadow/20261214T081841Z`. The authoritative files are `evidence/evidence.sqlite`, `evidence/report.json`, and the two baseline/prospective review queues. Local reproducible evidence and the remote location are under ignored `_workspace/notification-shadow-20261214/`. Do not substitute the prior local snapshot for the live source.

## Measurement boundaries

The first source high-water is `62356`; every later event ID is a prospective observation, even if its detected time is backdated. Earlier events are historical baseline only. The run started at `2026-12-14T08:19:07.656Z`.

The observer reconstructs per-notice state using chronological event details and authoritative before-values, never mutable latest archive values. Its original-source exclusions mirror the current dispatch contract, but historical runtime collection suppression, recipients and actual provider receipts are not recoverable. Counts are counterfactual event decisions, not delivered-message reduction or legal-significance accuracy.

100-event source snapshots end before atomic evidence/context/cursor writes. Checkpoint failure injection, restart deduplication, legitimate global ID gaps, per-notice hash/height gaps, missing details, changed source anchors/cursor events, candidate swaps and hardlink collisions are covered. Substantive/numeric loss injection produces HOLD. Source byte identity is checked on the independent fixture.

## Initial decision and review gate

The initial decision is **HOLD**, not merge approval. Require at least seven days, 1,000 prospective eligible events and a fully reviewed hash-ranked random sample of 300 prospective suppressions, with zero confirmed misses, uncertain reviews or mechanical violations and a current heartbeat/cursor. The 95% zero-miss upper bound is only emitted for the full 300 reviewed samples. No automatic acceptable labels are generated. Rare state transitions and interpretation quality still need independent review; READY_FOR_INDEPENDENT_REVIEW never merges anything.

See [the owning operator guide at the unmerged observer source](https://github.com/vientofactory/LawCast-Backend/blob/23e1a4d82b499017481aac85e87055487e64e6bc/docs/notification-policy-shadow.md) for exact constraints, labeling commands and stop/start behavior. Review labels need identity, verdict and rationale; invalid batch input rolls back all labels.

## Verification

Baseline selected notification suites pass 347 tests after enabling localhost binding; the first sandbox-only execution failed at receiver setup and is retained. Modified lint, both TypeScript APIs, build and all 132 suites/2,046 tests pass, including 12 new observer tests. The actual bundled CLI passes source/cursor/cohort checks and rejects an invalid review batch with zero partial labels. Existing policy and consultation-helper SHA256s are unchanged. The installer checksum and actual remote background process were verified; initial backfill is separate from forward observation.

## Actual full-corpus repair and first forward events

The first full GROUP BY exceeded in-memory temporary handling under the read-only root and returned SQLITE_IOERR_GETTEMPPATH (6410). A small latency sort passed both controls, while the exact field-reason GROUP BY failed without temporary storage and passed with a bounded 32 MiB noexec tmpfs (14 reason groups). The initial observer automatically restarted 16 times; this is not a filter error or app restart. Installer repair `18aef98b5a4419be54128935c86b3da02ddbe04a` preserves candidate SHA, start time and cursor and validates matching evidence before resume. A dedicated regression guards the runtime mounts; the final source gate is 132 suites/2,047 tests. Test head: `23e1a4d82b499017481aac85e87055487e64e6bc`.

At `2026-12-14T08:42:23.811Z`, the observer is following cursor `62361` against initial boundary `62356`. Historical eligible outcomes: 35,252 total, 26,957 deliver and 8,295 suppress. These are **historical counterfactual decisions**, not actual delivered messages or prospective accuracy. Five new events were observed after startup; all were excluded from this filter's eligible population, so prospective eligible count remains zero. Mechanical invariant violations are zero; no actual domain review labels have been entered.

The source and evidence ID/hash sets match for all 60,752 events through cursor 62,361 (zero missing or duplicate events); the source UPDATE probe returns SQLITE_READONLY (8). Five original application/monitoring containers retain identical IDs, images, start times and restart counts. All ten post-setup health responses are HTTP200; median 3.45 ms before / 3.58 ms after is a small smoke comparison, not causal performance or production p95 evidence. Observed policy p95 is 0.261 ms inside the CPU-limited shadow, not end-to-end provider latency. The evidence cycles retain read time and RSS, and source read peak is 146.6 ms in this initial run.

The corrected observer is healthy with zero restarts. Continue collecting rather than declaring merge-ready. Inspect the full cycle ledger, observation gaps, mixed-event projections and rare transitions during independent review. The 300-case confidence bound covers whole-event suppression only. Use `_workspace/notification-shadow-20261214/STATUS.sh` to refresh the local report; the Docker process continues without a chat, local terminal or VPN session.

## Digest projection evaluation follow-up (2026-12-16)

The dispatch policy already projects `visibleFields` before buffering notifications. Whole-event suppression alone therefore misses a second evaluation population: delivered events whose presentation-only, equivalent or management-only fields are omitted from the digest. Observer reports and review queues now separate these disjoint populations. A projection review covers **all omitted fields of one event**, with original before/after values and decision reasons; correlated fields are not counted as independent statistical samples.

Both prospective populations independently require 300 hash-ranked reviewed events. Neither historical reviews nor suppression approvals satisfy the projection gate. Any uncertain/false-negative review in either historical or prospective population holds readiness. Confidence bounds are population-specific, never combined-policy accuracy. Existing 7-day/1,000-event requirements remain.

The upgrade uses a fresh immutable bundle and an SQLite backup of the old evidence. Policy/helper source hashes must match, and every stored input must reproduce its exact original decision before the copied ledger may retain its original start, high-water and cursor. The old container and evidence remain stopped and intact for rollback. Only the observer is replaced; the production backend filter is not activated by this operation. See the owning [operator guide](https://github.com/vientofactory/LawCast-Backend/blob/3f93b57ca5838ceeee3b83c6c239622a2019760d/docs/notification-policy-shadow.md) and ignored `_workspace/notification-shadow-projection-20261216/VERIFICATION.txt` for exact verification and operational evidence.

The first upgrade attempt exposed a root-owned `0700` bundle directory that the container's mapped non-root UID could not traverse. The replacement CLI failed before changing the copied ledger, and the EXIT trap restarted the original observer (same container ID). Both installer paths now set the immutable bundle directory to `0555` and CLI file to `0444`; the evidence directory remains mapped-owner-only `0700`. This is distinct from the earlier SQLite temporary-filesystem repair. The failed attempt's bundle and evidence are retained rather than reused.

The final observer source is `3f93b57ca5838ceeee3b83c6c239622a2019760d`; bundle SHA256 is `9f2c0366901c9bafe34ce78bd94d6f6c43ad2f1831424907d2f4cb410c1a3d22`. The replacement is healthy at `/root/lawcast/_workspace/notification-policy-shadow/20261216T060152Z`. All 60,937 original decision rows retain every original column, with zero missing/changed rows; cohort start/high-water/anchor are unchanged. Five operational containers retain identical IDs, images, start times and restart counts. The old observer is stopped as `lawcast-notification-shadow-previous-20261216T060152Z`.

At `2026-12-16T06:03:17.403Z`, prospective eligible events remain 77, with zero whole-event suppressions. There are now **61 prospective delivered events with 62 omitted digest fields**, preserving 305 of their 367 input fields. Historical projection counts are separate: 3,815 events / 4,702 omitted fields. Both human review populations remain unreviewed, mechanical violations remain zero, and readiness remains HOLD. Local final gates pass 132 suites / 2,054 unit tests and six suites / 47 deterministic integration tests. The new status entry point is `_workspace/notification-shadow-projection-20261216/STATUS.sh`.

## Measured compression refinement (2026-12-24)

The old observer was healthy/current at cursor 63774, with 682 prospective eligible
events after about 9.9 days. Its zero whole-event suppression was not a stopped
filter: 322 participation transitions, 306 endings and one period change remained
meaningful. It already omitted 322 fields from 320 mixed events. The production
backend still does not apply the Draft candidate. Retained application logs expose
29 completed change batches/32 successful category jobs, not a durable per-event
provider receipt ledger; those counts do not establish message reduction.

Policy v6 removes exact duplicate contentCommittee transitions only while retaining
the primary committee change, recognizes headings glued to law-title quotes, and
normalizes the observed Hangul middle-dot style pair. Paired replay of the same 682
inputs retains every semantic event and all 682 events; omitted fields rise from
322 to 646 and visible fields fall from 1972 to 1648 (16.4% fewer fields, not fewer
messages). Missing initial proposal text and substantive changes remain visible.
Increasing digest delays showed little modeled benefit and was not implemented.

Source commit `4d969802dbb51defb622ebb2c035876bb1ae2604` updates Draft PR274.
All 132 suites/2079 tests and six deterministic integration suites/47 tests pass.
The first worktree run lacked the semantic-search counterpart; it passed after a
read-only sibling link, with no assertion changes. Independent-copy rollback
reproduces the original 333 selected tests. The actual bundle rejects policy-v6
upgrade into v5 evidence and works on fresh evidence. A diagnostic GROUP BY later
exhausted the bounded tmpfs; streaming verification passed without raising limits.

New bundle SHA256 is `05a510c54755b237a3044b3357f238a37957773a6c5207a2222dbb451cf2ab82`.
New run: `/root/lawcast/_workspace/notification-policy-shadow/20261224T053021Z`.
It started at `2026-12-24T05:31:26.583Z`, initial high-water 63780. At final
verification it is healthy, restart count 0, cursor 63780, with all 62171 source
ID/hash pairs represented, zero missing/mismatched rows and zero mechanical
violations. All stored decisions are v6; reviews remain zero and readiness HOLD.
The old run is stopped and intact as
`lawcast-notification-shadow-previous-20261224T053021Z`. No old observation age or
review labels were inherited. Five production containers retain identical IDs,
images, start times and restart counts. The production notification path is unchanged.

Latest status entry point: `_workspace/notification-shadow-compression-20261224/STATUS.sh`.
Full local verification, hashes, report, paired analysis and rollback evidence live
in that same ignored directory. PR274 stays Draft; current main conflicts and
final merged-tree CI remain pending, independently of the healthy shadow.


## Main synchronization and minimum observer inventory (2026-12-24)

Draft PR274 now includes main `f82fae654381f3165cef335335e09736c0a3b2e2`
through signed feature merge `7a0028daa7c03c3a85912ceb93fb6f27837979d2`.
The three CI/manifest/lock conflicts retain the latest main policy pin, main OG
renderer and assets, and existing feature dependency versions. npm 11.13.0
regenerates the combined lock; clean installation passes. All 52 main OG files
match main bytes and all six policy/helper/observer/installer source hashes remain
unchanged. The active observer therefore needs no restart or cohort reset.

Merged-tree local Node24 gates pass: 136 suites/2,124 unit tests, six suites/47
integration tests, lint, both TypeScript implementations and build, and agent
guidelines. Independent baseline and rollback copies each pass the same 358
selected notification tests. The merge has two preserved parents and a verified
signature from primary `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1`.
Remote readback is MERGEABLE, Draft=true, autoMergeRequest=null. Final remote
[CI run](https://github.com/vientofactory/LawCast-Backend/actions/runs/51521769587)
passes Node22, Node24 and the required aggregate check, including real Redis
migration verification on Node24. Both local and saved PR publication checks pass.

A full Docker inventory finds only the active v6 observer and the stopped,
exit-zero v5 predecessor `lawcast-notification-shadow-previous-20261224T053021Z`.
This already is the minimum requested active-plus-rollback set: **zero containers
were deleted**. Both immutable CLI bundle hashes match their recorded manifests;
all four older evidence directories remain intact. No prune, volume/image
removal, app restart or live backend deployment occurred. Five production app
IDs/images/start times/restarts are byte-identical before and after this work.

The active observer keeps its ID, start `2026-12-24T05:31:26.583Z`, high-water
63,780 and bundle fingerprint. It is healthy with restart count zero. Cursor
63,783 contains all 62,174 source ID/hash pairs, zero missing/mismatched rows and
zero mechanical violations. Prospective eligible events and review labels remain
zero, so HOLD still applies. An initial read-only bundle probe used the wrong
filename; the corrected `observer.cjs` checksum probe passes without modifying
remote state.

Evidence, full commands, source archives, rollback script and PR readback:
`_workspace/notification-main-sync-20261224/`. The existing v6 `STATUS.sh` remains
the live status entry point. Main itself was not updated by this feature merge.
