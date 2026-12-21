# Authenticated origin OG cache contract

## Production finding

Backend 4.1.0 is deployed through signed root merge `1f380d5fe00fdac85ea3fa605f3bc9c0c8dbcad0` and successful [push/deploy CI 50784953610](https://github.com/vientofactory/LawCast/actions/runs/50784953610). Public production version/health are 4.1.0/healthy; notice2223999 returns HTTP200/1200x630 PNG, MISS then HIT with identical bytes. Repeated missing-notice404 returns BYPASS/private no-store.

Before releasing frontend4.2.8, the existing production `/api/notices/2223999/og.png` proxy exposed `Cache-Control: no-store, public, max-age=300`. The authenticated Caddy origin sets no-store before copying the backend's explicit public header. Frontend's strict public-PNG guard correctly rejects this combination. Removing the guard or switching OG reads to the public Bot-Fight-Mode backend would weaken the existing privacy or crawler/IP-forwarding boundary.

## Responsible-layer correction

`ops/lawcast-origin/Caddyfile` preserves the existing blanket no-store policy for all non-OG requests and authentication failures. Only authenticated GET/HEAD paths matching exact positive numeric `/api/notices/:num/og.png` preserve upstream cache policy, with Caddy's native default-header operator supplying no-store if none exists. The backend OG controller already sets private/no-store before validation, rate admission and rendering, and changes to public only after a complete PNG is available. Private/error responses retain their opt-outs; frontend rejects private/no-store, cookies, unsupported Vary and wrong MIME exactly as before.

There are no authentication, credential, certificate, listener, firewall, backend-renderer or frontend-source changes in this fix.

## Regression and deployment ownership

The official production-pinned Caddy2.11.9 test binary is checksum/version verified and installed only in a temporary directory. The same native Python suite runs on macOS and Linux CI; missing prerequisites fail instead of skipping coverage. Tests use the actual production route with only the test listener/TLS/admin endpoint and loopback upstream substituted. An upstream fixture isolates the transport contract; it is not claimed as a renderer test.

Original configuration reproduces two failures: GET and HEAD each return separate `no-store` and `public, max-age=300` headers. Corrected configuration passes public/private/missing/503/unspecified-header/invalid-ID/write/non-API/auth cases and preserves credential/CF-IP stripping with trusted visitor forwarding. All48 operations tests and nine cache-policy tests pass locally; existing backend/frontend renderer, runtime and visual-parity proofs are unchanged.

The backend deployment's existing project-wide transaction now runs `reload-config.sh` before its image skip guard. Identical config is a no-op. Changed config is backed up in a root-only directory, validated without exposing adapted credentials, atomically replaced and gracefully reloaded via the existing private Unix admin socket. It discovers a real archive item and verifies its complete1200x630 PNG/single public cache policy over verified loopback TLS; normal API no-store and unauthorized403 also gate success. Secrets travel only through stdin or the pre-existing root-owned environment file. Validation/reload/contract failures restore original configuration; failure-injection tests verify rollback and no unrelated service restart.

## Evidence and release status

Local evidence is `verification-artifacts/og-origin-contract-20261221/`. Existing blocker evidence, full frontend28/2102/176 gates, Linux first CPU5.936773ms and independent worktree restoration remain in the preceding repair directory. All62 worktrees passed the prior release audit; these new root changes must be signed/reviewed and the whole audit rerun before completion. The origin contract is now deployed and verified through signed root merge `dfaa9965c96369f9075673900aacb4d53c79d594` / actual push50795285101. Frontend4.2.8 subsequently repeats the complete merged-tree hook, passes main CI and deploys to production. See the [production deployment record](deployment-verification.md) for exact readbacks and final reconciliation.
