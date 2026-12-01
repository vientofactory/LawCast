# Expired Browser Push Subscription Recovery

## Production evidence — 2026-11-30

The user's Chrome profile retained an FCM subscription with notification permission granted and the current VAPID public key. Production notice-status returned HTTP 200 with `enabled=false`, `private, no-store`, `cf-cache-status=DYNAMIC`. Matching only that endpoint's SHA-256 against production SQLite found `is_active=0`, `notice_notifications_enabled=1`, `failure_count=1`. The persisted generic error did not retain an HTTP status.

A single explicitly announced diagnostic delivery to this exact endpoint returned **HTTP 410** with `push subscription has unsubscribed or expired.` on 2026-11-30 at 17:02:05 UTC+09:00. The database remained readonly during the probe. The historical reason FCM expired/unsubscribed the endpoint, and the reported one-day recurrence interval, are not established by this response. The old container logs are gone. A null browser `expirationTime` is not proof the provider still accepts an endpoint.

The confirmed application defect is **reactivating the same provider-invalid endpoint**: `frontend/src/lib/components/WebPushConsentForm.svelte` previously reused any `getSubscription()` result, and backend `createOrReactivate()` reset its failure and active flags. Subsequent permanent delivery rejection could turn it off again. This is distinct from the transient-failure cleanup issue in [the original audit](bug-investigation-findings.md).

## Local patch and invariants

- Notice status adds `requiresResubscription` for an existing inactive row, distinct from intentional notice opt-out or a missing server row.
- On explicit enable, the form renews only a known-inactive subscription. It retains the old endpoint and encryption identity in origin-local storage before unsubscription, so failed registration/tab closure can retry without losing discussion associations. It does not rotate a healthy opted-out subscription or unsubscribe on a failed status lookup.
- Registration accepts an optional validated `previousSubscription`. After the existing IP-bound PoW validation, replacement requires the matching old endpoint, public key and auth secret and an inactive row. A single conditional SQL update atomically replaces that row's endpoint/keys, preserving its ID and all discussion bindings. A conflicting endpoint cannot overwrite another subscription. A replay of a committed replacement is idempotent for the same new identity.
- Blind reactivation of inactive endpoints, including through preference updates, is rejected. Deliberate notice opt-out is retained when renewing for discussion-only delivery.
- Delivery bookkeeping matches both ID and dispatched endpoint. Late old-endpoint results cannot deactivate/reset the replacement. An earlier successful send cannot resurrect an invalid row. Failure count increments atomically; HTTP status is retained in future failure reasons without persisting provider payloads or credentials.
- Existing component palette literals were migrated to shared semantic classes and stable test IDs added to satisfy the changed-file design gate. The design-only MCP snapshot package is updated to 0.1.5; no runtime dependency or schema migration is introduced.

## Verification and operational status

The original five real-SQLite regression cases all failed before the fix. The final verification bundle contains baseline, candidate, independent-copy rollback, original hashes, binary diff, complete changed-file copies and exact command results. Location: `/private/tmp/lawcast-push-recovery-20261130/VERIFICATION.txt`.

Coverage includes binding/opt-out preservation, wrong ownership credentials, duplicate/same/healthy endpoint rejection, rollback, competing replacement requests, stale delivery results, response-loss replay, nested DTO validation, proof-gated registration forwarding, browser failures/tab closure/storage denial, and 320/1280px light/dark keyboard/axe/overflow checks. Focused browser cases use explicit push/provider mocks; they are not proof of a renewed production FCM delivery.

The initial diagnosis was readonly and the first patch was local. The user subsequently authorized final review, release and real-device renewal; the completed production phase is recorded below. Do not describe the initial targeted browser suite as the entire Playwright matrix.

## Final review boundary corrections

Bugbot and Security Review reproduced stale preference entity writes. Bugbot also reproduced stale ordinary registration writes, old-endpoint deletion erasing renewed bindings, and loss of pending recovery identity after closing a tab. Both reviews then identified the old-row-retention boundary: durable pending recovery must not force 409 forever after cleanup already removed its old row.

The release candidate fixes all five findings: preference/registration/deactivation write only guarded fields, deletion occurs by endpoint before orphan binding collection, cleanup deletes only bindings whose subscription is still absent, origin-local storage survives tab closure, and an absent old row falls through to fresh proof-gated registration without transferring anything. Existing wrong secrets, active identities and same-endpoint replacements remain rejected. Deterministic real-SQLite tests pause each competing operation; the frontend test closes the page and opens a new page in the same browser context. The focused push suites have 52 tests; the full backend candidate has 115 suites / 1,487 tests.

A second Bugbot boundary review and Security Review confirmed no remaining concrete blockers. Both reviews were readonly. Release evidence and remote results are recorded in `_workspace/push-release-20261130/`; only completed CI/deployment observations count as production acceptance.

## Production release and remaining device confirmation

- Backend PR258 released 3.2.14, but its first actual root main push (46384898857) stopped before deployment because an unrelated semantic-search test expected 10000ms after the real clock advanced 1ms. PR259 controls the test clock, preserves the 10000ms assertion and adds an exact 9999ms assertion; runtime search behavior is unchanged. Final backend version is 3.2.15, main/release SHA `fd7e6de68923985eba4eb181f08f86e255d70dcf`, 115 suites / 1,488 tests.
- MCP PR5 released 0.1.5 at `027fc6b469b061dfcde1ae78d090822525ce7af5`; both runtime checks and actual main run46384070262 passed.
- The exact staged frontend source passed the complete tracked pre-commit hook: 24 suites, 1,405 cases, no skipped/flaky/unexpected/retried cases, both PWA runtimes and eight real-backend GET integration cases. PR227 passed all28 checks and released frontend3.3.7 at `c38dfb1cc2bce27dc39ad2752bf9553989db2c6d`. Backend3.2.15 was already live before its merge. Main Pages run46393437683 and main checks46393437773 succeeded. Cloudflare canonical deployment `8d57ec3f-5016-436a-9102-faf7b6f7d060` is production/main at that exact SHA; all nine encrypted binding names/types remain unchanged.
- Root PR86 and actual main run46391536097 deployed backend3.2.15 successfully. Final frontend-pointer PR87 and latest main run46395556772 also passed, including both successful deploy-job conclusions. The sidecar source was unchanged, so its in-script guard explicitly skipped an actual redeploy; no capability comparison was required for a skipped deploy. Final root main SHA is `255024361ae53b6ff8f1ee33651b896f8748ccca`; all three moved gitlinks equal their release SHAs. Backend/frontend workspaces are on dev via fast-forward only; unrelated root notes remain unstaged.
- With the user's explicit approval, the real Chrome page renewed the invalid endpoint and displayed on at frontend3.3.7/API3.2.15. The endpoint SHA changed, DB row ID7 remained, active/notice flags are1, failure count0, and pending recovery was cleared. Browser/server encryption-key fingerprints match. One diagnostic request was sent and FCM accepted it with HTTP201 at 2026-11-30T09:59:41.036Z. **The browser notification list was empty on subsequent reads; actual device/banner receipt is not yet verified.** The user was asked whether the labelled notification appeared; do not equate provider acceptance with device delivery or claim a 24-hour persistence test.
