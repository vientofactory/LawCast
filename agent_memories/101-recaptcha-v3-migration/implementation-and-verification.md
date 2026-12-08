# reCAPTCHA v3 migration

## Ownership and preserved behavior

The shared backend `RecaptchaService` replaces Hashguard introspection for webhook registration, web-push/quote subscription binding, discussion creation and comment creation. Existing IP extraction, rate limits, passwords, payload validation, database transactions and subscription rollback remain owned by their existing layers. The request field remains `proof`; its value is now a fresh Google token, not a Hashguard assertion.

`frontend/src/lib/recaptcha.ts` lazily loads Google's script once and executes a new action for every submission. Script readiness and token execution have bounded deadlines. Script failures are retryable; verification failures never submit an unverified write. Web-push permission and subscription preparation precede token creation so a permission prompt cannot expire the token.

## Verification contract

Server verification posts form-encoded `secret`, `response` and `remoteip` to Google's fixed HTTPS Siteverify endpoint with a five-second timeout and redirect rejection. It accepts only strict success, a finite score at or above the configured threshold, the exact expected action, an allowlisted hostname and a challenge timestamp no older than two minutes (ten-second forward clock tolerance). Missing configuration, malformed responses and provider failures deny writes. Google owns token single use; IP is supplied as a risk signal, not claimed as a returned IP binding.

| Protected operation | Google action |
| --- | --- |
| Webhook registration | `webhook_registration` |
| Web push and quote subscription | `webpush_subscription` |
| New discussion | `discussion_thread` |
| New comment | `discussion_comment` |

The browser keeps Google's default badge visible. Verification loads only for an attempted protected operation, not ordinary page reads. Hashguard SDK dependencies, worker, WASM initialization, adaptive flow and solve metrics are removed from active application code and configuration examples. Historical agent notes and independently versioned design snapshots are not runtime infrastructure.

## Configuration and rollout

- `PUBLIC_RECAPTCHA_SITE_KEY` is public and defaults to the owner-supplied site key.
- `RECAPTCHA_SECRET_KEY` is server-only, configured locally in ignored `backend/.env`, never tracked or included in source bundles.
- `RECAPTCHA_HOSTNAMES` is a comma-separated exact allowlist; the deployment default is `law.viento.me`. Local hostnames must also be registered for the site key in Google's console.
- `RECAPTCHA_MIN_SCORE` defaults to `0.5`; invalid/out-of-range values deny verification.
- Deployment is not performed by this task. Configure the production secret/allowlist before backend-first rollout, then release the frontend. Old Hashguard clients are deliberately rejected, so coordinate the client/backend transition rather than introducing an unverified compatibility bypass.
- Source rollback restores code/manifests/lockfiles only; run `npm ci` per service to restore installed dependencies and restore the previous runtime environment separately. No database migration is needed.

## Evidence

Raw commands, literal results, baseline hashes, source bundles and guarded separate-copy rollback are in ignored `_workspace/recaptcha/VERIFICATION.txt`. The original HTTP baseline first failed under sandbox port restrictions and passed unchanged with local HTTP execution enabled. Provider mocks exercise browser and Nest HTTP boundaries; they do not certify Google domain registration, production scores or deployment.

The standalone design checker currently rejects the stale bundled frontend snapshot. Exact changed Svelte files receive separate MCP review with zero static errors; existing manual-review findings remain visible. The snapshot/allowance publication is separately owned by `frontend-mcp` and is not silently reapproved here. No commit or release is made, and the full frontend commit matrix is not claimed as passed.

Final local results: backend 127 suites / 1,700 tests; post-prune focused verification 97 tests; frontend 68 Node tests and 56 Playwright cases; both service builds/type checks/lint and the agent-guideline checker pass. The original and independently rolled-back backend each pass 74 targeted tests. The bundled design-snapshot gate remains failed as documented above.

## Regression and review follow-up

One read-only Bugbot-role subagent found four reproducible issues: blank score configuration became zero, the frontend environment example defined its site key twice, a retired script failure invalidated a successful retry cache, and synchronous SDK exceptions bypassed Korean error normalization. Regression tests failed before edits; the responsible parser, example and loader were corrected without weakening assertions. Explicit numeric thresholds remain supported, including an intentional zero; blank or whitespace-only values now retain the documented 0.5 default.

The security review traced proof DTOs, all four consumers, the proxy/origin trust boundary and Google response validation. No high-confidence attacker-exploitable issue was identified in the changed paths. Operator configuration defects are not reported as attacker-controlled vulnerabilities. Production Google domain registration and score behavior remain external verification requirements.

Final follow-up checks: 107 focused backend tests; 127 suites / 1,707 tests in the working backend; 58 related browser cases; 70 frontend Node tests; lint, dual-compiler/type checks and both builds pass. The review rollback restores original hashes and passes the same 97 baseline tests plus all 1,700 pre-review backend tests. The refreshed full-migration rollback also passes the original 74 Hashguard tests. A first expanded rollback run lacked the semantic-search sibling; the prerequisite was restored and the complete run repeated successfully. Raw commands and results are in ignored `_workspace/recaptcha-review/VERIFICATION.txt`; original full bundles in `_workspace/recaptcha/` are refreshed too.

`npm run test:e2e:all` passes the 70 Node cases, then exits 2 for the stale protected design snapshot before the full browser matrix. No snapshot/allowance self-approval, commit, release or deployment was performed.

## Footer disclosure

The shared Footer now shows Korean reCAPTCHA branding disclosure and canonical Google privacy/terms links, based on the live [Google FAQ](https://developers.google.com/recaptcha/docs/faq). The existing badge remains visible; no script or verification behavior changes. Inline policy titles stay unbroken on narrow screens. Final checks pass: 18 footer/legal browser cases, all 40 fixed home responsive cases, dual-compiler/type checks, production build, source lint and agent guidelines. The independent footer-only rollback restores original hashes and passes all nine existing legal/footer tests. Exact source review has zero static errors and the three unchanged social-profile dynamic-review findings; browser tests cover those controls. The stale bundled design-snapshot gate remains exit 2, with no commit/deployment. Evidence and guarded artifacts are in ignored `_workspace/recaptcha-footer/`; the full migration bundle is refreshed too.

## Third-party legal notice

The catalog appends immutable snapshot `2026-12-06.1` with `legal-third-party`, separating linked/integrated services from third-party operators hosting LawCast copies. Provider terms/privacy/additional conditions apply independently at the time of use; MIT licensing does not replace provider permission, and external integration does not remove the operator's own/non-excludable liability. Canonical Google/Discord policy links were checked live; version/effective-date language avoids adopting a published future provider policy early. The original statutory review date, citations and four historical snapshot files remain unchanged.

The shared renderer only adds four provider-link test IDs. Legal tests now participate in the existing strict dual-compiler test project. Eight contract tests and twelve browser tests pass; the latter include all forty fixed responsive cases for both `/legal` and the new permalink (eighty total). The independent rollback restores original hashes and passes all seven prior contracts and nine prior browser cases. Type/build/source lint/guidelines pass and exact Svelte MCP review returns zero errors/reviews. The existing bundled design-snapshot gate remains exit 2; no commit/deployment. Evidence is in ignored `_workspace/legal-third-party/`; the full migration bundle is refreshed to include this follow-up.

## Owner-approved design refresh

On 2026-12-06 the owner explicitly approved updating exact-source allowances for six changed components (55 existing manual findings) and VerificationStatus (two manual findings), supported by recorded browser/accessibility evidence. The obsolete PoW status allowance is removed. Static errors are not waived; the final full matrix remains a publication gate. The MCP snapshot is released separately.

## Production configuration transport

The existing CI WireGuard/SSH transport is the verified production route; direct local SSH times out. The root deployment workflow receives the reCAPTCHA secret through an encrypted repository secret and transfers it exclusively over SSH stdin. A fixed-purpose Python updater validates its format, preserves unrelated environment values, removes the retired HASHGUARD_API_URL, atomically writes mode 0600 and retains an exact mode-0600 pre-change backup. The updater is idempotent and rejects symlinks and newline injection. The container release gate checks configured hostname/score and secret presence without printing the value. Recovery requires coordinated old backend/frontend code and securely restoring the prior environment; no DB schema migration occurs. Root tests and actionlint validate the new path before publication; actual transport success remains pending the root main push.

Dependency audit during final verification reports four existing frontend development-tool findings (wrangler/miniflare/minimatch/ws). Their locked versions are identical to the pre-task lockfile; this migration does not introduce them. They are not described as fixed by the reCAPTCHA tests.

## Final release preparation evidence

The owner-approved frontend-mcp snapshot was separately merged as PR 10 at 6a379fafd8e0e4b0bd242ad8cf0fde6f5a25ca4f and published with maintainer-signed frontend-mcp-v0.3.9. Its 73 local tests and Node 22/24 remote CI pass; GitHub squash signature, unchanged tested tree, tag fingerprint and remote tag object were verified.

Backend 4.0.0 final local checks pass lint, both compiler paths/build and 127 suites / 1,707 tests after excluding runtime .env files and backups from Docker context. Semantic-search remains unchanged: ruff and all 421 tests pass, local capability report integrity is OK (126,809 chunks / 23,020 indexed notices). Initial sandbox-only gRPC/HTTP failures were reproduced as EPERM and the unchanged full suites were rerun with loopback access.

Root configuration provisioner baseline has 28 tests; the candidate has 31. Guarded independent-copy rollback restores every original workflow hash, deletes introduced files and passes the original 28 tests. Real artifacts and literal commands/output are under _workspace/recaptcha-release/root-change/. The full frontend pre-commit gate remains in progress on the exact staged source; no production change is claimed yet.

## Complete frontend gate

The exact staged frontend source passed the active pre-commit hook with 70 Node cases and all 24 Playwright suites: 1,574 successful cases, zero skips/failures/retries/expected failures. Both PWA runtimes and every dedicated fixture ran. The eight real integration cases targeted https://lawcast-backend.viento.me/api (then backend 3.4.2), separate from the eight local backend-contract cases. Signed frontend commit: 3cbb09cf787f9370a35984eda27e5f327564287e. PR234 is draft pending its remote validation; backend4 has been signed/released but is not yet live until root PR100's main push deploys it. Root PR100's own CI is green (deploy jobs correctly skipped on PR).

## Remote responsive timeout investigation

Frontend PR234's first remote run passed all other suites and 690/691 default cases, but /notices/changes timed out at 360 seconds in the responsive runner after only light-320's PNG was written. Finally-block cleanup masked the original wait with page/context closed after timeout. No layout assertion defect was reported. Exact-route local diagnostic with trace passes all 40 cases in 15.9 seconds. Local Pretendard is installed (no CDN font requests in trace), whereas CSS supports external CDN fallbacks, so local results do not prove that CI font readiness was available. No definitive root cause is claimed. Rather than weakening assertions or inflating timeouts, the identical source and full remote workflow are rerun from the beginning with runner diagnostics. Deployment remains held until complete remote success. Raw logs, all CI artifacts and local trace are retained under _workspace/recaptcha-release/.

## Observed production rollout

Backend4.0.0 was released at ee583591feb6196a7cdb2f0e10721e6d92b69ff3, root PR100 merged at793522cae767ecbfc8b4ae5efd03fef44d532708, and actual main push47630378987 passed both deployment jobs. The backend deployment took2m59s and verified hostname=law.viento.me, score0.5, secret present, version4.0.0 and both compiled workers. Public version/health return200. The unchanged semantic-search job completed through its existing guard.

Only after that production success, frontend PR234 merged at76eeb356b57f1ca8bdf3b64658736fc669d718af. Its main Pages push47631139984 succeeded. Wrangler removed the newly added plain-text site-key override while preserving existing encrypted bindings; the effective built-in public key was still correct. The public override was therefore changed to secret_text (matching the existing public-binding preservation pattern, not a server secret), then the same main SHA was redeployed through47631447817. Final canonical deployment70b03250-9725-433a-bb3c-46300111aede is main/exact SHA/success and preserves all eight original encrypted bindings plus the public site-key binding. Native Git source remains disconnected.

Actual production read-only integration passes8/8 with DIFFCHAIN_UI_MOCK=0. An initial smoke omitted that required process variable and failed2 precondition assertions; setting it and rerunning all8 passed. The default isolated frontend preset intentionally rejects reuse of a live URL, and a raw urllib request received bot403; neither was treated as an application regression. In-app-browser UI independently confirms frontend/backend4.0.0, Google footer/privacy/terms, current legal snapshot2026-12-06.1, five historical/current entries and explicit separate provider conditions. No production user write or positive Google risk-score verification is claimed. The signed frontend-v4.0.0 Release is published; service dev branches are fast-forwarded and actual npm11 installs leave lockfiles clean.

Final root pointer PR is pending CI before its own main push. No test assertion, timeout, skip or retry policy was weakened.

## Final completed state

Root PR101 merged at613552e83c7050b9bcbef0b236a0ba04924b45d4. Its actual main push47632452135 passed all CI and both deploy jobs: unchanged backend17s/semantic18s early exits, with reCAPTCHA configuration already current. Frontend's post-merge main whole-matrix run47631140051 also passed every job. All service tag/main/dev/root pointer SHAs agree and owning source trees are clean. Final public backend health is4.0.0/healthy/Redis up/Ollama healthy. Only this task's short-lived remote branches were removed; main/dev and unrelated root WIP remain.

Production rollback to Hashguard must also revert the root PR100 provisioner/assertions in the recovery root PR before restoring the prior protected environment; otherwise a later root deploy removes HASHGUARD_API_URL again. Source-copy rollback already restores those root workflows and passes75 backend/68 frontend/28 root tests. All74 released-source path states match the final archive. Four evidence artifacts were reopened; final commands/output/status are recorded in _workspace/recaptcha-release/VERIFICATION.txt. No live rollback or unverified user write was performed.
