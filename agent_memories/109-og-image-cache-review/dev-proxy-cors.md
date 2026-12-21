# OG proxy rejects real Nest CORS metadata

## Root cause

A live local request to `/notices/2223999/og.png` returned 502 while the backend `/api/notices/2223999/og.png` returned a valid public 1200x630 PNG. The backend's `enableCors` middleware in `backend/src/main.ts` adds `Vary: Origin` even when the request has no Origin. The OG proxy in `frontend/src/lib/server/og-image.ts` previously accepted only an exact `Vary: Accept-Encoding`. It therefore rejected a valid public PNG. The original raw HTTP fixture omitted Nest's CORS headers, so earlier Worker tests did not exercise the real response contract.

## Repair and invariants

The OG fetch explicitly uses `credentials: 'omit'`. Public image content is not personalized. The proxy accepts case-insensitive comma-separated `Origin` and `Accept-Encoding` tokens, because origin-dependent CORS metadata is not exposed in its allowlisted output headers. All other variation, including Cookie, Authorization, language and wildcard, remains rejected. Private/no-store responses, Set-Cookie, non-PNG content, redirects and failed responses remain uncached failures.

The fixture now includes the real Nest CORS response contract by default. Pure tests cover metadata combinations, byte preservation, omitted credentials, CORS-header suppression and unsupported variation. Runtime tests include mixed `Origin, Cookie` rejection and successful public CORS responses.

## Verification

Evidence: `verification-artifacts/og-dev-proxy-20261221/`.

- Before change, live frontend returned 502; backend returned 200 / 148,209-byte PNG with `Vary: Origin`.
- New pure tests reproduced four failures before repair; after repair all 35 OG tests pass.
- Live frontend now returns 200 `image/png`, byte-identical to the backend (`cmp` exit 0).
- Chromium opened the exact user URL and decoded a complete 1200x630 image. The browser screenshot is retained.
- Frontend type checks and 175 pure tests pass; changed-source ESLint passes.
- Direct Worker suite passes all 15 cases, with real backend-rendered PNG bytes and Nest-style fixture headers.
- Pages suite passes all 13 cases.
- Copy-only rollback restores all four original hashes and reproduces the original 502 for `Vary: Origin`; working source remains fixed.

No backend response policy was weakened, and no deployment or commit was performed. The complete frontend publication matrix was not run; no publication is claimed. See [original visual parity](visual-parity.md) and [previous CPU measurements](local-cpu.md) for the preceding work.
