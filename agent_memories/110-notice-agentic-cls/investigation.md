# Notice detail Agentic Browsing investigation

## Report and confirmed symptom

The owner supplied the desktop [PageSpeed report](https://pagespeed.web.dev/analysis/https-law-viento-me-notices-2224223/8spjcv0sduengw2qw8gtuq?form_factor=desktop) captured on 2026-12-22 at 13:43 JST. The report embeds both desktop and mobile Lighthouse JSON; its public HTML can be decoded without access to private browser state.

- Desktop: Lighthouse 13.9.0, Linux HeadlessChromium 159.0.8154.58, 1350 by 940 viewport, simulated desktop throttling. CLS was **0.1439692423676715**, Agentic Browsing was 2/3 (weighted score 0.92).
- Both `layout-shifts` and `cls-culprits-insight` attribute the entire desktop shift to `main#main-content > div.lc-detail-grid > div.lc-detail-reading > section.lc-reading-content`, whose test ID is `notice-detail-content`. The reported final rectangle is x60/y649, width768/height473.
- Accessibility-tree and `llms.txt` audits passed. The WebMCP/ARD audits were not applicable; adding an unrelated WebMCP integration is not the remedy for this CLS deduction.
- The report's mobile CLS was 0.0005660263683219325. Do not describe the desktop failure as a reproduced mobile failure.

**The moved element is confirmed; its historical cause is not.** The saved report has screenshots and audit details, but no original performance trace containing the shift's previous rectangle and exact timestamp.

## Local and public controls

Evidence is under `/private/tmp/lawcast-cls/`. These are lab results, not CrUX or a deployed fix.

| Control | Environment | Results |
| --- | --- | --- |
| Public detail, three new runs | Lighthouse 13.9.0, native macOS Chrome 159, desktop | CLS0 in all three; Agentic Browsing 3/3 in all three |
| Immutable public-detail response replay | Lighthouse 13.9.0, Alpine Linux Chromium 158, desktop, same-origin font responses delayed 100ms | CLS 0.003780321215740664 in all three; Agentic Browsing 3/3 in all three |
| Earlier Linux diagnostic | Lighthouse 13.8.0, Chromium 158, no proxy delay | CLS 0.006510/0.003780/0.003510; no Agentic category in this version |

The Linux replay uses the actual public JSON response for notice 2224223, not the arbitrary-number mock fallback. A temporary backend answers the initial detail/discussion/urgent reads; a temporary proxy delays only font responses. No production writes were made. The Docker source mount was read-only. Linux Chromium 158 is not identical to the report's159; retain that limitation.

The repository still pins Lighthouse 13.8 through its existing lockfile. Lighthouse 13.9 was installed only under the temporary evidence directory for the matching-category comparison. No dependency manifests or lockfiles changed.

An independent mock-data navigation exposed a different shift: asynchronous urgent-banner insertion moved the whole main region approximately 49px (desktop CLS 0.0320). This is not the saved report's single reading-section shift. Do not attribute the historical 0.144 to that banner based on this observation alone.

## Rejected experiments and preserved invariants

- Changing all font faces to `font-display: optional` did not establish elimination of layout movement. Adding four font preloads did not establish it either. Both source experiments were restored byte-for-byte.
- An exploratory zero-shift font test was stricter than the existing 0.1 lab budget and failed on small chip reflows. Its failing traces remain in the temporary evidence directory; it is not part of the final patch and is not evidence of remediation.
- Preserve the existing font files, all nine weights, local preference, `font-display: swap`, license and checksums. `src/lib/styles/pretendard.css` remains SHA256 `a278b6c454c8fddbed213771a0fb0c24ad6aa148ea44a472c50b79c9f01e84cb`.
- Preserve client-owned ancillary reads and the global-SSR savings described in [the earlier consumer audit](../59-frontend-api-sqlite-audit/verification.md). No API reads, runtime behavior, layout rules or application copy changed.

## Regression coverage

`frontend/e2e/web-vitals.spec.ts` previously asserted initial CLS only on home. The final test-only patch reuses that same observer and unchanged0.1 budget, records shift timestamps/affected-node identifiers, and adds:

- Existing pre-transfer fixture 2210013 and long-content fixture 2210001, both themes and both configured devices.
- Actual font downloads with local fonts and browser cache disabled, under 100ms and 1500ms Chromium network latency. Font responses must exist and return HTTP 200. Measurement starts before navigation and excludes only browser-reported recent user input.
- The existing authoritative 40-case responsive runner on the pre-transfer detail page, including both themes, tablet/breakpoint neighbors, landscape and 200% text. Both configured browser contexts execute the complete matrix.

The original home CLS/interaction assertions remain unchanged. All tests remain strictly checked TypeScript and use the existing production-build Web Vitals runner. See [prior font/test pitfalls](../repo/frontend-notes.md) and [earlier lab controls](../53-frontend-web-vitals/audit-and-regressions.md).

## Verification and remaining work

The original dedicated Web Vitals suite passed 62 cases. The final suite passed **80 cases**, including 16 cold-font detail regressions and two complete 40-case responsive matrices. `npm run check`, the design CLI and the root guideline checker passed. Complete phone/tablet/desktop screenshots in both themes were inspected; application styling is unchanged. Independent-copy rollback, exact commands and artifact hashes are recorded in `/private/tmp/lawcast-cls/VERIFICATION.txt`.

The historical 0.144 is **not reproduced or claimed fixed**. Current controls pass without application-source changes. A future failure should preserve the raw Lighthouse trace and node attribution before choosing a runtime fix. The new regression coverage guards representative detail states; mock browser results are not live backend integration coverage.

No commit, PR, release, deployment, dependency update or full `test:e2e:all` commit gate was requested or performed. Keep publication separate and run its full exact-source gates before any commit.
