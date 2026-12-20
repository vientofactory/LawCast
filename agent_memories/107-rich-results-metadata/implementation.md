# Rich-result metadata accuracy

## Scope and baseline

The 2026-12-16 audit compared current frontend source and public production HTML with six Google Search Central documents. The home has WebSite data; bill detail pages have BreadcrumbList and previously declared Article. Most other public sections have no dedicated JSON-LD. General indexing, supported rich-result structure, and actual Google display are separate conclusions.

The production sample `/notices/2224027` had no acquired proposal-reason text and an empty meta/Article description. The old detail expression used `aiSummary ?? proposalReason`, so empty or whitespace summaries could also suppress available source text. Legislator labels such as `김선민의원 등 11인` were emitted as a single Organization author of an Article, although a bill proposer is not necessarily the author of an archival page.

## Local patch

Frontend branch: `codex/rich-results-metadata`, based on `9d92937d0be670a01befb5e8a5eff5803fd77eba`.

- `frontend/src/routes/notices/[num]/+page.svelte` describes the archive as WebPage with a Legislation mainEntity, identifies it as a proposed bill, and preserves BreadcrumbList. It does not invent an editorial author or a full coauthor list. LawCast remains the publisher of the archive page.
- `frontend/src/lib/utils/notice-seo.ts` owns description generation: nonempty enabled summary, then nonempty source excerpt, then known bill facts with an explicit missing-source statement. Whitespace normalization affects metadata only, not archived content. Existing excerpt truncation is retained.
- Shared OG images remain available. Article-only OG type/date metadata is removed. No caption-based preview is asserted as an Article representative image merely to fill a field. WebPage/Legislation alone does not create a Google law-specific rich result; supported Breadcrumb markup remains the rich-result target.
- Home removes the obsolete SearchAction while retaining WebSite name/url. Google retired the sitelinks search box in November 2024; leaving that old action was not itself a syntax error.
- SSR and hydrated regressions parse actual JSON-LD and check fields instead of merely checking script presence. The existing consumer HTTP fixture supplies empty-source, whitespace-summary, disabled-summary and script-like-title cases. The existing runner owns these tests; no new test runner or package dependency is introduced.

## Invariants and verification

Canonical query handling, robots policy, sitemap discovery, initial body SSR, proposal-reason line breaks, history loading, visible controls and layout CSS are unchanged. Removing script/head/SeoHead from the before/after Svelte files gives byte-identical remaining body markup for both routes.

Local evidence is stored outside Git at `/Users/doyeonkim/.codex/visualizations/2026/12/16/01a27e26-2c15-7532-9056-a688c873c1c3/seo-patch/`. `VERIFICATION.txt` owns exact commands, literal results and final test totals. `ORIGINAL.tar`, the changed-file manifest, `MODIFIED_FILE.tar`, `DIFF_FILE.patch` and hash-guarded `ROLLBACK.sh` retain the change and independent-copy recovery evidence. The working feature branch remains patched.

The strengthened pre-patch home/detail tests reproduced two failures. After patching, the selected home/detail/list/consultation regression run passed205 cases, all108 native unit cases passed, both TypeScript compilers passed through `npm run check`, and the Cloudflare production build succeeded. The isolated production Node consumers suite passed162 desktop/mobile cases, including10 new no-JavaScript SSR metadata cases. An independent restored-copy browser check passed the original4 SEO cases, and the final patched source passed the strengthened4 cases. Hash-guarded rollback restored all9 frontend paths without changing the patched workspace.

The design project check has zero mechanical errors but four pending independent review tasks across the two changed Svelte sources. Trusted design subjects and allowances are unchanged; no approval is manufactured. The actual `npm run test:e2e:all` command exited1 at the design gate after all108 unit tests passed; its full Playwright matrix therefore did not start. A successful selected suite does not replace that complete commit gate. This task makes no authored commit, PR, merge, release, deployment or Search Console change.

## Independent design review follow-up

The owner requested an independent review after the patch. A separate fresh-context reviewer inspected full source, all120 responsive case records and PNG hashes, and18 actual full-page screenshots across home/detail/comparison, both themes, and phone/tablet/desktop. No blocking patch-introduced defect was identified. Fresh same-source consumers tests passed150 desktop/mobile cases; selected keyboard/axe/contrast regressions passed28. The reviewer independently parsed every actual test result and reran all6 metadata unit cases.

One **LOW**, nonblocking suggestion remains: budget the assembled missing-source fallback description so a long title/proposer does not push its missing-source qualifier beyond a displayed search/social snippet. This is not a Google hard limit or a schema error. No implementation was changed in response to a feedback-only request.

The four source-bound submissions were attached through the existing design CLI and validated as `submitted` / `valid-artifacts`, with no evidence errors. The authoritative gate deliberately still reports `reviewComplete=false`, `pendingReviewCount=4`, `passed=false`: agent review evidence does not itself register new trusted subjects. No allowance, installed dependency, source registry or assertion was changed to produce approval. The complete commit gate and cross-engine/live-integration coverage remain separate.

Full independent report and exact command/status records are in the external `seo-design-review/INDEPENDENT-REVIEW.md` and `REVIEW-VERIFICATION.txt` beside the original patch evidence. The source9-file manifest is unchanged.

## Main-target publication follow-up

The owner subsequently requested main-target PR publication and CI observation. The owning MCP catalog now registers exactly three independently reviewed home/detail/focus variants, preserving all85 prior file entries and every old subject. Validator code and diagnostic budgets remain unchanged. MCP0.7.5 is actually packed, installed and bound by lock integrity in frontend4.2.6. The independent reviewer accepted the final registry delta and package binding.

The first complete frontend gate reached theme-states after22 successful suites and blocked the commit on one WebKit320x568 text2 focus occlusion. The164px application navigation inset was correct; a one-shot reveal measurement missed a late native focus/layout adjustment. The timeline handler now remeasures until two consecutive stable exposed geometries, bounded at12 measurements, and cancels on newer focus, user input or destruction. Existing scroll-owner and pending-pagination guards remain. Deterministic late-adjustment regressions failed2/2 on the old code; the repair passed30 repeated cases,144 full theme cases and80 responsive cases. No assertions, viewports, timeouts, skips or diagnostic budgets were weakened. The independent reviewer accepted the exact repaired source before its third registration.

After the final source edit, the mandatory hook reran the complete gate from the beginning:26 suites,2074 cases, zero skipped/unexpected/flaky, including8 real-backend integration cases against `https://lawcast-backend.viento.me/api`. The hook completed and signed frontend commit `61f9dd5d5b3b6e6f15dc763707c1c5509d711a3f`. MCP commit `b66e24f49eb0d6ded93d5094ed3bdde4ba8f0795` passed its134 tests, lint and typechecks. Both signatures verify against approved primary `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1`.

- Frontend draft PR: https://github.com/vientofactory/LawCast-Frontend/pull/252
- MCP draft PR: https://github.com/vientofactory/lawcast-frontend-mcp/pull/24
- Both target `main`; saved remote titles/bodies pass the publication checker and remote head SHAs match the signed local commits. CI completed successfully: frontend required aggregate and all31 jobs passed; MCP Node22/24 and Required checks passed. No merge, release or deployment was performed; root gitlinks are not being published to unreleased feature heads.
- Final20-path archive, binary diff, exact verification record and hash-guarded executable source rollback live in external `seo-publication/`. Rollback restored all20 paths on an independent copy and the old design CLI passed; actual workspace hashes remain patched. This does not reinstall dependencies or roll back production.

## Frontend release follow-up

SEO PR #252 is included without rewriting its signed source commit in the frontend 4.2.7 integration with cache PR #253. MCP #24 is merged and released as 0.7.5. Exact merge/tag, full gates, Production SHA and paired GET evidence are recorded in [the cache release verification](../108-public-html-cache-release/verification.md). Earlier publication-only and no-deployment statements above describe their original checkpoints, not the latest rollout.

## References

- [Previous indexing investigation](../92-sitemap-indexing-investigation/reaudit-20261201.md)
- [SSR/SEO content invariants](../17-ssr-payload-minimization/detail-ssr-seo-analysis-20261201.md)
- [Frontend testing notes](../repo/frontend-notes.md)
- [Google Article properties](https://developers.google.com/search/docs/appearance/structured-data/article)
- [Google Breadcrumb requirements](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb)
- [Google site names](https://developers.google.com/search/docs/appearance/site-names)
- [Sitelinks search box retirement](https://developers.google.com/search/blog/2024/10/sitelinks-search-box)
