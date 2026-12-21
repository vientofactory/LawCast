# Original OG visual parity follow-up

## Finding and correction

The preceding [local CPU repair](local-cpu.md) moved rendering off the Worker, but its hand-positioned sharp/Pango replacement did not preserve the original layout. Twelve identical-input comparisons reproduced title spacing, summary/divider/metadata placement, caption alignment, wrapping and background interpolation differences. Strict changed-RGB-pixel fractions were 87.42–88.24%; this is not a perceptual similarity score.

`backend/src/modules/notice/notice-og-layout.ts` now owns the original frontend tree from commit `72ffa5658ddedd1a258674b7e5786d801e862559`, without duplicate coordinate approximations. The backend renderer uses the original pinned Satori/Harfbuzz/Resvg pipeline and identical local Pretendard/logo assets. It releases both WASM handles in `finally` blocks and retries failed font reads. No React runtime is introduced.

The Worker still only streams a backend PNG. Existing two-job admission, same-key sharing, latest-archive content-keyed 32-image/8 MiB LRU, summary visibility isolation, strict IDs, rate limits, uncached failures and retry metadata remain unchanged. Browser TTL 300 seconds and production edge TTL 7,200 seconds remain unchanged.

Each field is bounded to 1,024 code points rather than the preceding 128/160/64 limits, which incorrectly truncated visible narrow Latin text. Ordinary title/metadata whitespace remains intact; only summary whitespace is trimmed, matching the original. Invalid UTF-16/control sanitation remains intentional. Exact parity is demonstrated for the fixed corpus, not claimed for arbitrary unbounded or malformed input.

## Independent comparison

`backend/src/modules/notice/og-fixtures/` freezes original tree JSON, SVG and PNG output for 12 cases: summary, no-summary, long-title, long-summary, long-fields, compact-fields, empty, whitespace, narrow-glyphs, markup, unicode and trimmed-summary. Provenance records the original commit, exact rendering versions and every fixture hash. Do not regenerate these goldens from the backend under test.

`notice-og-parity.spec.ts` compares full trees, SVG strings, PNG bytes and decoded pixel dimensions/channels. All 12 match exactly. The original frontend was also rebuilt with mock mode disabled and run in real workerd. A local API supplied the same corpus; all 12 HTTP 200 PNGs matched exactly, with 12 verified origin reads. An earlier attempt made zero origin reads because its archived build retained mock mode; that run was rejected and never counted as parity proof.

The representative original and replacement summary PNGs were also opened visually. There are zero changed pixels in the final corpus, not merely an acceptable screenshot threshold.

## Performance and regression evidence

All measurements are local, not Cloudflare billing or deployed observations.

- Backend lint, both TypeScript checks and build pass. Compiled `dist` assets rendered the same PNG.
- Complete backend Jest: **133 suites / 1,765 tests passed**. Focused OG: **44 passed**. Existing admission, eviction, visibility, failure recovery and HTTP regressions remain intact.
- Frontend type checks and **167 pure tests passed**.
- Direct workerd first full run: **12 passed / 1 failed**; first-request OS process CPU **12.81125ms**, above the unchanged 10ms assertion. Original log/profile retained. No source, warm-up, assertion or timeout was changed for the rerun.
- Complete unchanged workerd rerun: **13 passed**. First-request CPU **9.3975ms**, warm **3.933542–5.105166ms**. Sixteen-request bursts used **13.069333ms** same-key / **9.488834ms** distinct-key total process CPU, not per-request CPU.
- Pages proxy regression: **11 passed** using the same backend PNG.

The 12.81ms observation means this local experiment does **not** prove that every cold Free-plan invocation stays below 10ms. Edge rendering is eliminated, but the remaining framework cold-start margin requires deployed CPU telemetry after a separately approved release. V8 sample intervals and HTTP latency are not CPU measurements.

Backend benchmark (separate process, uncached real renderer): first wall **211.28ms** / process CPU **661.456ms**; warm wall **54.41–61.38ms** / CPU **60.526–93.622ms**. OS process CPU includes all threads and benchmark runtime overhead. These are backend costs, not edge costs; exact visual fidelity trades the Pango shortcut for additional backend WASM/dependency cost. Bounded admission and content reuse remain necessary.

Dependencies are pinned to the original renderer versions. The existing frontend `fflate@<0.7.5` remediation is preserved in the backend. Final npm audit has five pre-existing moderate crawler/selector-chain advisories (`pal-crawl`, `cheerio`, `cheerio-select`, `css-select`, `css-what`), zero high/critical; no unrelated forced upgrades were made.

## Evidence and restoration

Evidence lives in `verification-artifacts/og-visual-parity-20261221/`, including the pre-follow-up SHA256 manifest, original files, per-case original/Pango/replacement PNGs, workerd comparison, test logs, CPU profiles, audit, modified archive, diff and copy-only rollback.

Rollback restores the **pre-follow-up Pango phase**, not the original edge renderer. An independent copy restored all 33 baseline hashes and removed new layout/golden files. Its restored renderer generated 12/12 byte-identical pre-follow-up Pango PNGs. Real branches remain modified. No production change, commit, PR or deployment was made. Full frontend `test:e2e:all` and additional Node runtime matrices were not run for publication; no publication approval is claimed.
