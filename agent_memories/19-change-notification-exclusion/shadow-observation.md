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
