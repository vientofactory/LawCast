# Distributed crawl migration plan

The [architecture proposal](../../docs/distributed-crawl-network.md) owns the topology, protocol and rollout decisions. No runtime changes are included.

## First vertical slice

1. Capture baseline queue age, time to notification, browser wait and SQLite write latency. Replay recorded responses rather than doubling live traffic.
2. Split retrieval from persistence in `backend/src/modules/crawling/archive-orchestrator.service.ts`. Preserve newlines and attempt rotation in `backend/src/modules/crawling/utils/crawling-scheduler-proposal-retry.ts`. See [backend testing notes](../repo/backend-testing-notes.md).
3. Add persistent claims and a typed LIKMS result contract. Exercise the local executor first, then one VM per site. Leave discovery, summary generation and notifications under central ownership.
4. Stop the old retry producer before importing outstanding candidates. Reconcile counts against terminal, pending and leased jobs before enabling remote execution.

## Required fault tests

| Fault | Expected evidence |
| --- | --- |
| Concurrent claim, VM loss, expired result | One current lease; stale completion cannot mutate the archive |
| Lost completion response, coordinator restart | Replaying the request returns the stored outcome without another change event |
| Empty reason or parser failure | Attempt history advances without overwriting a valid reason |
| Upload succeeds before DB failure | Reconciliation reuses verified bytes; no broken document reference |
| PDF changes A to B to A | Three versions, two immutable objects, restored checksums match |
| Partial NSM run or delayed scan | No absence-based deletion; monotonic sightings and double confirmation preserved |
| Rollback with active work | Remote leases are drained or fenced before local processing resumes |

Run the owning backend checks and a two-site outage drill before increasing scope. Record measured results separately from this proposal.
