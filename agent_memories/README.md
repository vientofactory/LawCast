# Agent Memories

- [Backend summary safe-refactor](113-ai-summary-style/safe-refactor.md): compiled pure style rules, named source stages and consolidated consumer result mapping; exact parity on 698 DB reasons and 30 saved provider responses; 139 suites / 1,880 tests passed, copy rollback verified.

- [AI summary residual fixes](113-ai-summary-style/remaining-fixes.md): known no-candidate cases repaired, overview selection and connective/subheading cleanup; 20 new regressions, 139 suites / 1,871 tests; independent random 30 yields 25 source-faithful returns with five documented input blocks and remaining representation limits.

- [AI summary final review](113-ai-summary-style/final-review.md): 14 extraction/filter regressions added; 139 suites / 1,851 tests passed; 50 fresh random DB reasons with a separate final 20-case holdout, 18 source-faithful returns and two documented coverage gaps.

- [AI summary harness boundaries](113-ai-summary-style/harness-refactor.md): raw Ollama transport, pure input/output guardrails and domain execution separated without SDK dependencies; 60-source parity replay, real HTTP/DI contracts and copy-only rollback.

- [AI summary style and factuality evaluation](113-ai-summary-style/evaluation.md): expanded filler guards, randomized source-preserving selection, 60 sampled DB reasons with a fresh final holdout of 20, 19 verbatim returns, one unavailable and two clarity/relevance limitations; baseline/source/rollback proof.

- [Distributed crawl migration plan](112-distributed-crawl-network/plan.md): two-site LIKMS pilot, durable leases, PDF preservation and recovery tests. Design only.

- [Client-only WebMCP adoption plan](111-webmcp-adoption/plan.md): six page-scoped public search/reading tools, existing UI/SSR/API ownership, native-version feasibility gate, bounded history/comparison follow-up and no protected writes. See [implementation and verification](111-webmcp-adoption/implementation-and-verification.md): draft binding and nine tools implemented locally, 195 pure tests passed, browser/native gates still pending. [Chrome entry-point repair](111-webmcp-adoption/chrome-registration-compatibility.md) follows the observed document-owned API; The [Chrome dictionary adapter](111-webmcp-adoption/chrome-tool-dictionary.md) follows the native top-level-description error; 202 pure tests pass, native discovery/invocation remains unverified.
- [Chromeless server measurements](111-webmcp-adoption/chromeless-server-measurements.md): 202 pure and 12 compiled-server tests passed; 132 in-process requests, nine unchanged SSR pages and bounded history API reads; native/browser checks remain separate.

- [Notice detail Agentic Browsing investigation](110-notice-agentic-cls/investigation.md): saved desktop CLS attribution, same-version public/Linux controls passing 3/3, reverted font experiments, detail cold-font/responsive regressions and an explicitly unresolved historical 0.144. Local tests only; no application-source change or deployment.

- [Open Graph image cache review](109-og-image-cache-review/plan.md): production v48 rule/source tracing, anonymous MISS/HIT versus clearance-only DYNAMIC, ignored-query fragmentation, and staged eligibility/freshness improvements without adding another cache layer. Review only; production unchanged.
- [OG clearance-only cache rollout](109-og-image-cache-review/rollout.md): v49 paired-rule eligibility repair, 28 paired platform traces, real-browser HIT 0/6 to 6/6, unchanged TTL/private/screenshot boundaries and independent-copy rollback. Uncached 503/1102 controls remain an explicit unresolved runtime limitation.
- [OG production deployment verification](109-og-image-cache-review/deployment-verification.md): signed backend4.1.0/frontend4.2.8 releases, real ordered deployments, complete merged/main gates, corrected cold CPU7.00ms Linux, exact PNG/MISS-HIT/404 proof and preserved worktrees.
- [Authenticated origin OG cache contract](109-og-image-cache-review/service-origin-cache-contract.md): real Caddy reproduction of blanket no-store on public PNGs, narrow authenticated GET/HEAD policy ownership, pinned runtime regressions and atomic verified reload/rollback; frontend guard remains strict.
- [OG release blocker repair](109-og-image-cache-review/blocker-repair.md): separates sampler overhead from strict request-CPU checks, scopes browser APT dependencies to the signed Ubuntu source, and records owner-approved full-backup/restore worktree recovery. Full local/Linux gates pass; all 62-worktree preflight checks are clean; ordered release in progress.
- [OG release candidate validation](109-og-image-cache-review/release-validation.md): full backend runtime/integration checks, real local proxy/PNG concurrency proof, signed Draft PRs, full local frontend hook pass, remote cold-CPU/APT failures, and read-only investigation of 89-worktree release blockers.
- [All LawCast cache error guard](109-og-image-cache-review/all-cache-error-guard.md): response v7 common non-200 no-store across frontend/backend, preserved 304 validation, immutable 404 HIT reproduction and exact-URL purge; existing unknown cached errors are not globally evicted.
- [Public backend API cache rollout](109-og-image-cache-review/backend-api-cache.md): request v50/response v6, public JSON 60s and images/snapshot 300s, default private/error bypass, 37 paired traces, actual HIT/CORS/query/expiry proof; undeployed OG remains uncached 404.
- [OG dev proxy CORS repair](109-og-image-cache-review/dev-proxy-cors.md): actual Nest `Vary: Origin` rejection reproduced; credentialless public image forwarding, real CORS fixtures, byte-identical live dev response and Chromium decode verified.
- [Original OG visual parity](109-og-image-cache-review/visual-parity.md): original tree/Satori/Resvg ownership moved to backend; 12 exact tree/SVG/PNG and real-workerd matches, frozen goldens, full backend regressions, preserved edge proxy, and disclosed cold CPU variance. Local only.
- [Local OG CPU budget repair](109-og-image-cache-review/local-cpu.md): native backend rendering with bounded admission/content cache, binary-only edge proxy, calibrated workerd CPU below 10ms, concurrent/fault regressions, full backend/pure frontend checks and independent-copy rollback. Local only; no deployment.

이 폴더는 코딩 에이전트(GitHub Copilot, Claude Code, Codebuff 등)가 프로젝트를 이해하고 작업하면서 남긴 탐색 기록, 조사 결과, 구현 계획 등을 보관합니다.

- [Signed release-train sequencing](106-release-train-sequencing/plan.md): live PR/ref inventory, preserved divergent header fix, conditional full-source publication and serialized backend/MCP/frontend deployment gates.
- [Documentation and navigation release follow-up](106-release-train-sequencing/release-followup.md): complete local/remote reconciliation, preserved superseded worktrees and signed patch-release sequencing.

- [Bugbot and security follow-up](100-backend-feature-deslop/review-follow-up.md): stale PR metadata gate repair, patched dependency audit and removal of redundant SQLite/archive-install chain with native read-only regression proof.

- [Backend PR validation](100-backend-feature-deslop/backend-pr-ci.md): backend-owned Node 22/24 strict Jest CI, actual Chromium/Redis, pinned semantic contract and user-approved required-status enforcement.

- [Comprehensive backend simplification](100-backend-feature-deslop/comprehensive-implementation.md): full 336→347-file traversal, 47 incremental patches, 80 added unit cases, Node 22/24 contract/E2E diagnosis, real Redis and copy-only rollback.

- [Backend feature-owned simplification](100-backend-feature-deslop/implementation.md): source-backed slop/skill research, summary-reader and search-filter ownership, shared FTS grammar, notification dispatch consolidation and before/after/rollback proof.
- [Remaining backend optimization](100-backend-feature-deslop/remaining-optimization-analysis.md): reproduced artifact-candidate starvation, unused list-body reads and overlapping send admission; detail-read, fallback-budget and revision-query follow-ups with bounded acceptance proofs.

- [SSR release and production verification](17-ssr-payload-minimization/release-verification-20261201.md): frontend3.3.9/MCP0.1.8 releases, complete1436-case gate, real payload/cache/GSC proof, actual root deployments and unproven production CPU/TTFB savings.

- [Frontend validation gates](99-frontend-validation-gates/implementation.md): shared local/CI suite manifest, strict required-case execution, pinned MCP project gate, snapshot freshness and explicitly approved remote main protection.

- [Combined backend/frontend release](98-combined-release/release.md): ordered patch rollout, complete frontend commit gate, actual production deployment and copy-only rollback evidence.

- [npm install-script approvals](repo/npm-install-scripts.md): pinned frontend/backend installer decisions, npm 11 compatibility and Puppeteer cache diagnostics.

- [Discussion refresh motion](65-ui-layout-redesign/discussion-refresh-motion.md): static notice discussion refresh icon, single mouse-hover turn, no loading-state replay, reduced-motion/touch regressions and release proof.

## Frontend SEO and public HTML cache release

- [Implementation and independent SEO review](107-rich-results-metadata/implementation.md): archived-bill semantics, missing-source descriptions, preserved keyboard focus, exact reviewed MCP subjects and retained original publication evidence.
- [Signed release and production verification](108-public-html-cache-release/verification.md): frontend 4.2.7 plus MCP 0.7.5, preserved signed PRs, complete gates, exact Production SHA, NRT MISS/HIT/private bypass probes and scoped root follow-up with backend deferred.

## Crawling legal notice

- [Research and implementation](96-crawling-legal-notice/research-and-implementation.md): source-backed legal notice, bill/public-domain distinction, search fair-use limits and unverified operational claims.


- [December Search Console reaudit](92-sitemap-indexing-investigation/reaudit-20261201.md): all nine reasons and 3,591 exported examples reconciled, 48 current sitemap children and 23,042 unique notices checked, two successful Google live tests, failed NOINDEX validation, partial index recovery and residual template-query indexing. Cloudflare follow-up confirms Workers Free, 4,332 recent CPU-limit failures, correct cache boundaries but sparse detail-HTML reuse, and unchanged production settings.
- [Production cache reinforcement](92-sitemap-indexing-investigation/cache-reinforcement-20261201.md): ruleset 47 applies 300-second public HTML, legal-page eligibility and clearance-only/query-coalesced sitemap caching; 25 paired traces, private/error isolation, Age 163 HIT and independent-copy rollback preserve the original boundaries.
- [Search Console revalidation](92-sitemap-indexing-investigation/search-console-validation.md): all nine reasons reviewed; seven validations started for7,591 affected URLs;47 sitemap children processed successfully by Google, with22,748 discovered URLs and explicit sample/indexing limits.

- [Sitemap edge cache](92-sitemap-indexing-investigation/edge-cache-release.md): verified Pages rule-based XML caching, residual one-hour TTL, CPU-attribution limits and release verification.
- [Sitemap fetch and indexing decline investigation](92-sitemap-indexing-investigation/findings.md): shared sitemap-bot quota failure, confirmed backend Bot Fight challenge, authenticated-origin deployment with protection retained, complete snapshot delivery, Workers redirect correction, successful Google live fetch / sitemap resubmission, and native retryable transport-failure reproduction/recovery with historical-attribution limits.


## UI layout redesign proposal

- [Home identity and feature introduction](65-ui-layout-redesign/home-identity.md): transparent-record hero, three-step detection/history/notification introduction, pinned design-snapshot synchronization and focused browser verification.

- [UI and fixed-copy consistency release](65-ui-layout-redesign/ui-and-copy-release.md): flat discussion/announcement/semantic lists, matching skeletons, scroll-arrival quote feedback, conservative Korean copy review, independent bug/security reviews and frontend 3.1.6 release verification.

- [Hard-refresh border flash](65-ui-layout-redesign/hard-refresh-border-flash.md): initial-frame investigation, narrowed transitions, preserved brand/focus behavior and 3.1.3 release verification.

- [Mobile pagination spacing](65-ui-layout-redesign/mobile-pagination-spacing.md): real-device spacing fix, 48px targets, four-digit SSR fixtures, touch/enlarged-text regressions and release verification.

- [Common notifications](65-ui-layout-redesign/common-notifications.md): shared timed/dismissible stacks, modal scopes, transient-feedback migration and isolated cross-engine tests.

- [Readability and action priority](65-ui-layout-redesign/readability-action-priority.md): opaque tagline contrast, 14px supporting type/chart labels, ranked labelled actions, 130 passing regression cases and explicit WebKit native-push fixture evidence.

- [Site hierarchy audit](65-ui-layout-redesign/site-hierarchy-audit.md): page/section/list typography and wrapping, all-template screenshot evidence and explicit regression limitations.

- [Responsive and accessibility audit](65-ui-layout-redesign/responsive-accessibility-audit.md): read-only three-engine audit with 1,584 viewport/route combinations, 2,160 axe scans, nine prioritized findings and screenshot-backed cross-engine triage.

- [Landing rhythm and typography](65-ui-layout-redesign/landing-rhythm-and-typography.md): measured eyebrow/title separation, readable type, responsive search controls and tablet status layout, with browser evidence.

- [Home scroll cue](65-ui-layout-redesign/home-scroll-cue.md): centered destination-labelled anchor, unboxed static chevron and native/keyboard destination focus, verified with browser screenshots.

- [Straight vertical status dividers](65-ui-layout-redesign/straight-vertical-dividers.md): independent gap rules remove inherited card-radius curves, with responsive/theme screenshot regression evidence.

- [Disclosure motion](65-ui-layout-redesign/disclosure-motion.md): native/lazy disclosure height transitions, keyboard/reduced-motion behavior, interruption handling and screenshot/browser evidence.

- [Modal close icons and motion](65-ui-layout-redesign/modal-close-and-motion.md): shared FontAwesome close controls, reduced-motion-aware native/custom dialog transitions and closing-lifetime/focus regressions.

- [Single-owner section dividers](65-ui-layout-redesign/single-divider-ownership.md): screenshot-driven removal of duplicate section rules, default/expanded boundary regressions and independent rollback evidence.

- [Neutral palette and hierarchy refinement](65-ui-layout-redesign/palette-and-hierarchy-refinement.md): reference-based correction of non-brand colors, header breathing room and section boundaries, with fresh screenshot and regression evidence.

- [Screenshot-based analysis and plan](65-ui-layout-redesign/analysis-and-plan.md), followed by [implementation and verification](65-ui-layout-redesign/implementation-and-verification.md): open layouts, native filter dialogs, responsive reading/comparison surfaces, production accessibility/screenshots, regression repair and rollback evidence.

## Compact revision comparison

- [Implementation and verification](64-compact-revision-diff/implementation-and-verification.md): compact changed-sentence hunks, responsive unified/split layouts, folded unchanged context, bounded long-text matching, and local regression/rollback verification.

## 폴더 구조

```
agent_memories/
├── README.md                                      ← 이 파일 (인덱스)
├── repo/                                          ← 프로젝트 전반 공유 노트 (에이전트 무관)
│   ├── backend-testing-notes.md                   ← 백엔드 테스트 주의사항 및 버그 패턴
│   ├── frontend-notes.md                          ← 프론트엔드 개발/테스트 주의사항
│   └── code-comment-convention-notes.md           ← 코드/주석 컨벤션 적합성 심사 기준 및 판단 기록
├── 01-project-exploration-and-discussion-plan/    ← 탐색 및 토론 시스템 계획
│   ├── lawcast-backend-exploration.md             ← 백엔드 아키텍처 탐색 결과
│   ├── lawcast-frontend-exploration.md            ← 프론트엔드 아키텍처 탐색 결과
│   └── plan.md                                    ← 법률안 토론/댓글 시스템 구현 계획
├── 02-security-bugs-and-pagination/               ← 보안/버그 조사 및 페이지네이션
│   ├── bug-investigation-findings.md              ← 인용 알림 모달 & CF IP 포워딩 버그
│   ├── security-audit-unbounded-requests.md       ← 보안 감사 (요청 경계 검증)
│   ├── pagination-audit-findings.md               ← 페이지네이션 현황 감사
│   └── pagination-implementation-plan.md          ← 커서 기반 페이지네이션 구현 계획
├── 03-quote-notification-plan/                    ← 스레드 인용 알림 구현
│   └── plan.md                                    ← 인용 알림(웹푸시 바인딩) 구현 계획
├── 04-snippet-state-shadowing-bug/                ← 스니펫/상태 변수명 충돌 버그
│   └── bug-investigation-findings.md              ← NewThreadModal 토론 주제 입력 검증 버그 원인 분석
├── 05-webpush-failure-cleanup-audit/              ← 웹푸시 실패 처리/정리 크론 감사
│   └── bug-investigation-findings.md              ← 일시 오류 구독 삭제 + 웹훅 정리 게이트 버그
├── 06-semantic-search-side-project/               ← 시맨틱 검색 사이드 프로젝트
│   └── plan.md                                    ← FAISS 의미 검색 파이프라인 설계 및 모델 선정
├── 07-incremental-indexing/                       ← 시맨틱 인덱스 증분 갱신
│   └── plan.md                                    ← 증분 갱신 설계 결정 및 검증 결과
├── 08-semantic-search-production-deploy/          ← 시맨틱 검색 프로덕션 배포/백엔드 연동
│   ├── plan.md                                    ← 배포 로드맵, API 계약, 남은 작업 목록
│   ├── incremental-update-pipeline-design.md      ← 정기 인덱스 갱신 파이프라인 설계 (설계 소유처)
│   └── production-readiness-status.md             ← 프로덕션 레디니스 3축 현황 + 남은 작업 (측정 기반)
├── 09-embedding-map-web-ui/                       ← 임베딩 맵 웹 UI (시맨틱 검색 시각화 도구)
│   └── plan.md                                    ← 설계 결정, 줌 플리커 패치(2회), 전체 데이터 모드
├── 10-index-last-update-tracking/                 ← 시맨틱 인덱스 마지막 업데이트 시각 표시
│   └── plan.md                                    ← 갱신 경로 분석, 단일 소유자 시각 스탬프 설계·검증
├── 11-api-version-fallback-stamp/                 ← /api/version 0.0.1 프로덕션 버그 원인 분석
│   └── bug-investigation-findings.md              ← compose 하드코딩 기본값(0.0.1)이 버전을 덮어쓰던 버그와 패치
├── 12-cron-env-compose-override/                  ← 크론 환경변수 미주입 프로덕션 버그
│   └── bug-investigation-findings.md              ← compose `environment`가 `env_file`을 덮어쓰던 버그와 패치
├── 13-sidecar-concurrency-audit/              ← 시맨틱 검색 사이드카 동시성 감사
    └── sidecar-concurrency-analysis-and-tests.md  ← 사이드카 구조 분석·블로킹 구간 감사·동시성 테스트 실측
├── 14-relevance-tier-search/                  ← 시맨틱 검색 관련도 계층화
│   └── plan.md                                    ← 2임계값 3계층 설계, 키워드 폴백 제거 계약, $state.raw 함정
├── 15-citizen-ux-feedback/                      ← 시민 접근성 UI/UX 피드백
│   └── citizen-ux-feedback.md                     ← "일반 시민의 쉬운 법률안 접근" 목표 대비 UI/UX 전수 분석
├── 16-notion-admin-notices/                     ← Notion 기반 관리자 공지 게시판
│   └── plan.md                                   ← Notion 필드/공개 필터·정렬·캐시·오류 계약, 검증 증거
├── 17-ssr-payload-minimization/                  ← SSR 최소 페이로드 감사·리팩터링
│   └── ssr-minimal-payload-audit.md              ← 로드↔사용 전수 비교 표, 카드 뷰 트림·실측 증거
├── 18-node-build-stale-artifact/                 ← 프로덕션 `node build/index.js` 누락 원인 분석
│   └── bug-investigation-findings.md             ← 어답터 전환 후 build/ 미갱신 + PUBLIC_* 런타임 env 버그와 패치
├── 19-change-notification-exclusion/            ← diffchain 백필 이벤트 알림 제외 계획
│   └── plan.md                                   ← 소스 8종 알림 후보 분류(Tier A/B/C), dispatch 게이트 설계, isDoneSync 폭주 가드
├── 20-semantic-query-quality-eval/              ← 의미 검색 쿼리 후보 평가·적중률 분석
│   └── query-quality-evaluation.md                ← 24개 후보 질의 실측(semantic vs FTS), 정답명 벤치마크, 임계값 캘리브레이션, 개선 방향
├── 21-indexing-boilerplate-stripping/           ← 인덱스 구축 시 섹션 라벨·열거자 제거
│   └── chunk-text-normalization.md                ← 라벨 접두 인식·열거자 제거 설계, 실측 절감(−0.93% 청크·−1.04% 토큰), 오탐 함정 2종, 선행 버그 발견
├── 22-chunk-floor-content-loss/                  ← 청크 하한 필터의 내용 손실 수정
│   └── chunk-floor-content-loss.md                ← 하한 미만 청크 병합·필터 제거, 내용 손실 실측, 회귀 가드 3종
├── 23-embedding-device-autodetect/               ← 임베딩 하드웨어 자동 탐지
│   └── plan.md                                      ← auto 디바이스 탐지(cuda>mps>xpu>cpu) 설계, cpu 폴백 게이트, cpu/mps 실측 2.98x/2.06x, 검증 근거
├── 24-ai-summary-chunking/                        ← AI 요약 청킹 포함 + 검색 품질 A/B
│   └── ai-summary-chunking-measurement.md           ← ai_summary 조인·`AI 요약` 섹션 구현, 405건 title-chunk 회귀와 additive 수정, before/after 실측(요약 질의 miss 33.7%→0%, 기존 지표 불변, dilution −0.10)
├── 25-chunking-capability-gate/                    ← 청킹/파생 필드 능력 회귀 게이트 + 릴리스 리포트
│   └── capability-regression-gate.md                ← 능력 오라클(`capabilities.py`)·게이트 설계, 스왑 회귀 자동 재현(405건), 실패/통과 양방향 검증, `scripts/07_capability_report.py`(릴리스 전후 한 줄 대조·무결성 2종)
├── 26-ai-summary-final-verification/               ← AI 요약 인덱싱 최종 검증 + 프로덕션 레디니스
│   └── readiness-verification.md                    ← 초기 구축/증분 포함 확인(byte-identical·plan 양방향), 성능 A/B 재현(miss 33.7%→0%), HTTP 경로 실측, 릴리스 코드 위험 재검증, **BLOCKER 2건**(미커밋·미배포 역전)
├── 27-capability-guard-backfill-break-glass/        ← 능력 게이트 LOST의 데이터 백필 규명 + 브레이크글라스 배포
│   └── capability-guard-break-glass.md                ← v2.5.0 게이트 실패(title_text 8건 LOST) 원인은 제안이유 백필, v2.4.0/v2.5.0 A/B 동일 손실 증명, allow_capability_loss 재실행으로 배포 완료
├── 28-keyword-semantic-search-integration/          ← /notices 키워드 검색 UI에 의미 검색 통합
│   └── plan.md                                          ← searchMode(auto/keyword/semantic) 설계, 하이브리드 백엔드·프론트 배선, 계약·필터·폴백·검증 계획 + **Phase 1(백엔드)·Phase 2(프론트) 구현 완료** 기록
├── 29-search-ui-persona-audit/                     ← /notices 검색 UI 페르소나 사용성 실측·개선
│    └── usability-audit-and-improvements.md          ← 시민/법조인 관점 실측, 1차 6건 개선(모드 설명·부분집합 고지·0건 회복·칩 설명·예시 검색어) + 2차 한계 재검토 5건(실 백엔드 재측정·온디맨드 키워드 건수·건수 의미 불일치 수정·약한 계층 페이징, 그리고 **예시 검색어 결정화 → 오너 결정으로 되돌림**), SSR 상태 매트릭스·e2e 검증
├── 30-keyword-fts-default/                         ← 키워드 검색 FTS 기본화(제안이유 토글 제거)
│    └── keyword-fts-default.md                       ← `fullText` 파라미터 도메인 제거, FTS5 무조건 적용 + LIKE 부분일치 유지 근거, 캐시 매처 동기화, 실 인덱스 집합 실측(LIKE3 ∪ FTS = API total), e2e 재작성·검증
├── 31-likms-nsm-adapter-integration/               ← pal-crawl 2.3.0 + LikmsNsmAdapter 소스 전환
│   └── likms-nsm-adapter-integration.md             ← `CRAWLING_NSM_SOURCE` 플래그·NSM 포트 어댑터 배선(호출부 무변경), 계류의안 라이브 실측(199/13건), 비의안 행(`ZZ22142`) 차단, 게이트(1010 tests)
├── 32-nsm-ua-block-and-probe-storm/                ← NSM 포털 UA 차단 → 조용한 수집 실패 + 삭제 프로브 폭주
│   └── nsm-portal-block-and-probe-storm.md          ← `LawCast/1.0` UA만 5,451B 오류 페이지(브라우저·curl UA는 정상), NSM 수집 2026-09-09 중단, 삭제 프로브가 확정 불가 → 로그 폭주·감지 5주 공백, 후보 약 10,300건/사이클, 킬 스위치 완화
├── 33-likms-source-switch-risk/                    ← LIKMS 소스 전환 + 수집 활성화 리스크 실측
│   └── likms-source-switch-risk.md                  ← 생성은 LIKMS·삭제 판정은 NSM(오탐 근거 실측), 목록 스캔 320요청/20분, 프로브 풀 40→수백, 캐시 교체, 꼬리 비의안 문서 유입, 권고 순서 + 적용 패치(backend-v1.15.1: likms 소스에서 삭제 감지 강제 off, 중복 pending 스트림 생략)
├── 34-likms-live-pipeline-verification/             ← LIKMS 실제 활성 상태의 라이브 파이프라인 검증
│   └── likms-live-pipeline-verification.md          ← 목록 수집·아카이브·diffchain·캐시·요약 스테이징 정상(신규 270행), 단 상세 캡처가 여전히 NSM URL이라 errorWrap 오류 페이지를 스냅샷으로 저장(proposalReason 0건)·비법률안 유입 80% 실측
├── 35-likms-detail-capture-source-fix/               ← LIKMS 상세 캡처가 활성 소스를 따르도록 수정
│   └── likms-detail-capture-source-fix.md            ← 근본 원인(captureNsmDetailFull이 NsmLmSts·NSM URL 하드코딩), likms 경로(getDetail + likms 상세 페이지) 분기, 백로그 자동 복구/스크린샷 재작성 불가(first-fill 트리거) 분석, 게이트 1110
├── 36-detail-chain-head-overlay/                     ← 기본 상세 응답이 이전 리비전을 서빙하던 버그
│   └── detail-chain-head-overlay.md                  ← `resolvedRev=headRev`를 광고하면서 스냅샷 값(직전 리비전)을 반환(라이브 실측: billNumber/proposer/… null), 기본 경로가 추적 필드 전체를 `applyTrackedValue`로 오버레이하도록 수정, 되돌림 반증 테스트 포함, 게이트 1111 + e2e 43
├── 37-pal-html-fallback-source-guard/                ← PAL 전용 상세 HTML 폴백이 비PAL 페이지를 파싱
│   └── pal-html-fallback-source-guard.md             ← LIKMS 행이 likms 상세 HTML을 스냅샷으로 가지면서 PAL 셀렉터가 엉뚱한 셀을 읽어 `originalContent.committee`에 "제안회기 …"·`referralDate`에 "문서" 주입(목록 소관위원회까지 덮어씀), 아카이브 URL 호스트 게이트 도입, 되돌림 반증 테스트 포함, 게이트 1113 + e2e 43
├── 38-summary-backfill-recovery-wedge/               ← AI 요약 백필 복구 패스가 첫 비활성 행에서 멈춤
│   └── summary-backfill-recovery-wedge.md            ← `not_supported` 복구 스캔이 ACTIVE 조인으로 짧아진 페이지를 종료 신호로 오해(collector L1777 + 스테이징 루프), 프로덕션 2214911(source_deleted)에서 고정 → 143개 행(모든 LIKMS 2220xxx/2221xxx) 도달 불가, 시뮬레이션으로 staged=209·정지점 2214912 정확 재현. **수정(backend-v1.15.5)**: 커서를 요약 상태 테이블로 옮기고 페이지 단위 수화(`readSummaryBackfillCursorPage`) — unit+e2e 모두 구버전에서 실패 확인, 프로덕션 재생 352행·76스텝 종료. contentId SET 행의 생성 경로는 체인 폴백으로 수정(§9). 15분 drain cron은 크롤/브라우저 가드에서 요약 백필을 떼어냄(§10). 요약 상태 일괄 upsert가 updated_at을 갱신하도록 수정(§11). §9~§11 모두 backend-v1.15.6로 배포·프로덕션 실측 — 주기 패스가 처리한 315행이 updated_at만으로 식별되고, not_supported 340행 중 미스탬프 25행(contentId SET 22 + 비활성 3)까지 정확히 상쇄(§11.2). 매 패스가 같은 행을 같은 판정으로 다시 쓰던 낭비 제거(§12, 미릴리스) — 저장된 판정과 같으면 쓰기 자체를 건너뛰어 정상 상태 쓰기 0행(측정 1575행→0행, 실 SQLite spec 4건이 구버전에서 실패). contentId SET not_supported 행도 복구 스캔에 편입(§13, 미릴리스) — PAL 라이브 페이로드만 믿던 `!row.contentId` 필터 제거, unit+e2e 모두 구버전에서 실패 확인. 요약 캐시 갱신도 변경된 행만 수행(§14, 미릴리스) — 프로덕션 캐시가 1485건·2.84MB라 패스당 약 227MB를 되쓰던 비용 제거
├── 39-likms-reason-backfill-throughput/            ← 15분 요약 백필이 LIKMS 제안이유 백로그를 따라잡는지 처리량 실측
    └── likms-reason-backfill-throughput.md          ← 요약 백필은 13틱 중 12회 실행(패스당 315행 = 적용 배치 63개, 스팬 25~27초 ≈ 12행/s, 판정 변경 0행)되지만 같은 틱의 제안이유 드레인은 0회 실행(로그 0줄 + Redis 큐 키 부재) — 차단 원인은 드레인에만 남은 `isSchedulerBusy({includeBackground:true})` 가드(요약 반쪽이 돈 11틱 전부에서 크롤 busy), 실비용은 Ollama 16.2~50.2초/건(슬롯 1 ≈144건/h), 백로그 925행(실대상 180행) 대 수요 약 1.75건/h. 추가 결함: 후보가 `noticeNum ASC LIMIT 20` + 시도 이력 필터 없음이라 선두 20행(전부 contentId NULL 절차 안건)이 매 틱 재시드·즉시 제거 → 신규 진행 0행, 실대상 앞 267행이 영구 차단. **§11 수정(미릴리스)**: 후보 페이지를 시도 이력(`proposal_reason_retry_count`, `proposal_reason_retried_at`) 기준으로 정렬하고 드레인이 시도한 행을 `finally`에서 스탬프 — 신규 도착 후보가 항상 먼저, 같은 횟수 내에서는 오래 전 시도가 먼저(로테이션), 영구 제외는 없음(이유가 늦게 올 수 있으므로). 실 SQLite 신규 spec 7건 중 3건이 구 정렬에서 실패함을 확인, 임시 벤치로 정렬 키 추가 비용이 노이즈 이하(29.700ms vs 29.785ms)임을 측정해 인덱스는 추가하지 않음. **§12 수정(미릴리스)**: 드레인 가드를 브라우저 임대 기준으로 좁히고 스킵을 유한 대기로 바꿈 — 재실측 0/15틱(같은 틱 요약 백필은 15/15)이라 차별 조건은 `isSchedulerBusy({includeBackground:true})` 하나뿐이었고, 이제 archive-sync write-heavy만 크론에서 프로덕션 로그와 함께 디퍼하며 나머지는 `PROPOSAL_REASON_DRAIN_WAIT_MS`(기본 300s)까지 브라우저 임대·크롤 fast path가 비기를 기다린 뒤 `deferred this tick - <blockers> held the browser for Nms`를 남김(`hasActiveLease()` + `CrawlingCoreService.isBrowserLeaseActive()`, 대기 루프를 1회 프로브로 되돌리면 신규 5건 중 2건 실패). **§13 관측 도구**: `src/scripts/proposal-reason-drain-observation.ts`가 틱 단위 표(status/seed/att(log)/att(db)/realAtt/arriv/resolved/queue/wait/pool~)와 판정 7종을 내고 fail 시 exit 1 — 지표·임계·예상 타임라인(재사용 가능 20행은 약 16틱 뒤 도달 → 소진 판정은 ≥20틱 창) 포함. **§14 별건**: 후보 술어 COUNT가 프로덕션에서 139.2s/137.1s인데 동등한 집합 표현은 2.836s(48배, 같은 결과) — 드레인이 틱마다 브라우저 작업 전에 약 2.3분을 쓰며 §8의 틱 비용 추정에서 빠져 있었다(미수정, 후속 검토). 또한 §6의 925행은 컬럼 기준 상위집합이고 후보 술어 적용 시 **334행(재사용 가능 20)**이다
├── 40-backfill-assembly-scope/                     ← 백필 풀에서 이전 대수 법률안 제외
│   └── backfill-assembly-scope.md                  ← 프로덕션에서 1953년 의안(21076)까지 제안이유 재시도가 돌던 원인. 아카이브에 두 번호 체계 공존(22대 21,461행 2200001~2221897 + 이전 대수 33행 20490~50589), 두 백필 표면(제안이유 후보·요약 백필 커서)이 상태로만 선별. 비용: 후보 20행 페이지가 전부 구 대수 행(경고 20건/틱)이고 요약 패스는 매번 33행 재스테이징(scanned=319 = 286 + 33). **수정(backend-v1.16.1)**: `ARCHIVE_SYNC.CURRENT_ASSEMBLY`(기본 22, env 노출) + 파생 `BACKFILL_MIN_NOTICE_NUM = 대수 × 100000`(기본 2200000). 번호 체계는 `<대수><5자리 일련>`(21대 2100001+, 22대 2200001+, 구 대수는 5자리). 후보 쿼리·요약 커서(요약 상태 테이블/아카이브 폴백 양쪽)·관측 스크립트 풀 술어에 동일 하한 적용. 스코프 경계일 뿐 삭제가 아님(레거시 행은 아카이브·수명주기·요약 상태 유지). 검증: 실 SQLite spec(20490/21076/50589 미시드), 목 커서 쿼리 인자에 `moreThanOrEqual(2200000)`, 관측 픽스처를 현 대수 범위로 이동 + 레거시 1행은 풀 카운트에서 제외, 게이트 83 suites·1172 tests·comment 0
├── 41-snapshot-source-alignment/                   ← 스냅샷·스크린샷 수집 페이지를 수집 소스에 고정
│   └── snapshot-source-alignment.md                 ← LIKMS 수집 공지의 스냅샷·스크린샷이 국민참여입법센터 404 셸로 저장되던 문제. 실측: likms 메타데이터 275행 중 274행의 `source_html`이 NSM 404 셸이고 스크린샷이 동일 21,977B(정상 likms 행은 118,479B). 원인은 #201/v1.15.2(2026-10-14 17:06 JST) 이전 캡처가 likms 공지에도 `buildNsmDetailUrl`을 열어 200 응답 셸을 "성공"으로 저장한 것 — 06:00~08:11 UTC에 275행 전부, 08:49 UTC 이후 0행. 남은 결함은 규칙 가장자리: ① `captureNsmDetailScreenshot`이 likms 분기보다 `isNsmCrawlerEnabled()`를 먼저 봐서 NSM 포털 비활성 시 likms 스크린샷이 조용히 버려짐 ② 코디네이터 큐/백필 게이트도 같은 플래그 ③ 브라우저가 실제로 어디에 도착했는지 검증 없음 ④ `requestUrl`이 시도한 URL(리스트 링크)이었음. **수정(backend-v1.16.2)**: `isSnapshotSourcePageUrl`로 likms 캡처가 `likms.assembly.go.kr` 밖에 도착하면 전체 캡처는 throw·스크린샷은 null(NSM 폴백 없음), `captureNsmDetailScreenshot`은 likms 분기를 먼저(NSM 포털 플래그는 그 포털만 게이트), `isSnapshotSourceCaptureEnabled()` = likms 소스 OR NSM 활성으로 큐·백필 게이트, 캡처 결과 `requestUrl`을 모든 httpMetadata 기록에 저장, 대수 하한을 스크린샷·스냅샷 3개 풀에도 확대. **의도적 미복구**: `trg_notice_archives_prevent_update`가 NULL→값 1회만 허용(202608130001)하고 삭제 트리거도 있어 274행은 교체 불가 — 운영자가 규칙 수정만 선택. 검증: lint·tsc·build·83 suites·1185 tests·comment 0
├── 43-admin-notice-slow-response/                  ← 관리자 공지 느린 응답(SSR 대기) 구멍 분석·수정
│   └── admin-notice-ssr-timeout.md                  ← Notion 지연/실패 시 SSR 대기 구멍 2건과 백엔드 경량 `/top`·대기 예산 수정 기록
├── 44-semantic-search-latency-optimization/        ← 시맨틱 검색 지연 최적화(스레드 튜닝·ONNX INT8 A/B)
│   └── notes.md                                     ← RERANK_TOP_K 축소·ONNX 동적 양자화 측정 기록
├── 45-model-ab-koe5-bgem3ko/                       ← KURE-v1 대비 KoE5·BGE-m3-ko 추가 A/B 실측
│   └── notes.md                                     ← 서브셋 4후보→전체 119k 3자 승격 검증: BGE-m3-ko 승격 후보, KoE5 탈락
└── 46-bge-production-switch/                       ← BGE-m3-ko 운영 전환(별칭 6건·모델+아티팩트 교체·리랭커 유지 판정)
    └── notes.md                                     ← holdout MRR 0.251(r@5 0.333) 최종 검증, semantic-search-v2.8.0, 릴리스 체크리스트 포함
```

## GA4 consent integration

- [46-ga4-consent-integration/ga4-consent-integration.md](46-ga4-consent-integration/ga4-consent-integration.md): Arguments-based consent commands, returning-visitor updates, GTM duplicate page views and denied-data transmission settings, regression tests and release verification.

## 폴더별 상세 내용

### `repo/` — 프로젝트 전반 공유 노트

모든 에이전트가 참고해야 하는 프로젝트 전반의 주의사항입니다.

- **backend-testing-notes.md**: 백엔드 테스트 작성/실행 시 주의사항. CacheService mock 패턴, Redis 키 관리, diffchain 해시 규칙, immutable snapshot 계약, NSM/PAL 라우팅, 프로덕션 버그 패턴(7건 이상의 발견/수정 기록 포함).
- **frontend-notes.md**: 프론트엔드 개발 주의사항. Svelte runes 사용법, Playwright e2e 테스트 패턴, 모의 데이터 처리, data-testid 사용법, 라우트의 명시적 `data` prop 타입 함정.
- **code-comment-convention-notes.md**: 코드/주석 컨벤션 적합성 심사(2026-10-07) 기록. 영문 주석 전환 범위, 한국어 식별자/데이터 인용은 허용이라는 판단 기준, 이모지 규칙의 제품 문자열 예외, `lc-` 접두사 개명 내역, `.util.ts` vs `.utils.ts` 네이밍 충돌(미해결), 컨벤션 리팩터 검증 게이트.

### `01-project-exploration-and-discussion-plan/` — 초기 탐색 및 토론 시스템 계획

- **lawcast-backend-exploration.md**: NestJS 아키텍처, TypeORM 엔티티 구조, 컨트롤러 라우트, 보안 유틸리티, 프록시/IP 처리, 모듈 패턴 등 백엔드 전반의 탐색 결과.
- **lawcast-frontend-exploration.md**: SvelteKit 라우팅, 데이터 로딩 패턴, 컴포넌트 구조, 스타일링 패턴, API 클라이언트 아키텍처, 상세 페이지 구조 등 프론트엔드 전반의 탐색 결과.
- **plan.md**: 나무위키 스타일 토론/댓글 시스템의 5단계 구현 계획.

### `02-security-bugs-and-pagination/` — 보안/버그 조사 및 페이지네이션

- **bug-investigation-findings.md**: 인용 알림 버튼이 모달을 열지 못하는 원인 분석, Cloudflare Pages SSR에서 잘못된 IP가 기록되는 원인 분석.
- **security-audit-unbounded-requests.md**: 요청 경계 검증 감사 결과. noticeNums 무한 배열, 검색 쿼리 무제한, 날짜 범위 미검증 등 보안 취약점 분석.
- **pagination-audit-findings.md**: 현재 API 엔드포인트의 페이지네이션 현황, 인덱스 구조, 커서 기반 전환 준비도 분석.
- **pagination-implementation-plan.md**: 커서 기반 페이지네이션 4단계 구현 계획 (ChangeTracking → Archive → Search 순서).

### `03-quote-notification-plan/` — 스레드 인용 알림

- **plan.md**: 토론 인용 알림 시스템 구현 계약. 웹푸시 바인딩 매핑 테이블, 인용 해석 유틸, 알림 발송 흐름, 프론트 동의 모달 구현 계획.

### `04-snippet-state-shadowing-bug/` — 스니펫/상태 변수명 충돌 버그

- **bug-investigation-findings.md**: `NewThreadModal`에서 `{#snippet title()}`와 `let title = $state('')` 이름 충돌로 `bind:value`가 스니펫 함수를 참조하여 토론 주제 입력 검증이 항상 실패하던 버그의 원인 분석 및 수정 기록. **Svelte 스니펫 이름과 상태 변수 이름은 절대 겹치지 않아야 함.**

### `05-webpush-failure-cleanup-audit/` — 웹푸시 실패 처리/정리 크론 감사

- [Expired subscription recovery](05-webpush-failure-cleanup-audit/push-subscription-recovery.md): confirmed production FCM 410, provider-invalid endpoint reuse, atomic renewal preserving discussion bindings, endpoint-scoped delivery bookkeeping and local regression/rollback evidence.

- **bug-investigation-findings.md**: 웹푸시 전송 실패 예외 처리와 삭제 마킹→정리 크론 데이터 흐름 감사. (1) 일시 오류(429/5xx/네트워크) 누적만으로 구독을 무효화·즉시 삭제하던 명세 위반 수정 — 404/410에서만 무효화(RFC 8030/FCM/autopush 기준). (2) 웹훅 정리 크론의 게이트 조건(30일 카운터)과 삭제 조건(14일) 불일치로 삭제 마킹된 웹훅이 2배 늦게 정리되던 버그 수정. 실제 sqlite 데이터 플로우 회귀 테스트 추가 및 사전 패치 코드에서 실패함을 확인.

### `06-semantic-search-side-project/` — 시맨틱 검색 사이드 프로젝트

- **plan.md**: `semantic-search/` (Python + FAISS) 의미 검색 파이프라인 설계. 법률안 `proposalReason` 전처리·청킹 → `jhgan/ko-sbert-sts` 임베딩 → FAISS 코사인 인덱스 → 질의 유사도 검색 4단계 구조와 모델 선정 근거. **중요**: ko-sbert-sts는 max_seq_length=128 토큰이라 청크 200자 캘리브레이션 필수(한국어 ~1.9자/토큰), stage 2의 truncated_count가 가드레일.

### `07-incremental-indexing/` — 시맨틱 인덱스 증분 갱신

- **plan.md**: 전체 재구축 없이 신규/수정/삭제 공고만 반영하는 증분 갱신 설계(`lawcast_semantic/incremental.py` + `scripts/06_incremental_update.py`). 행별 출처 다이제스트(`chunk_text_digests`)로 재사용·크래시 복구를 보증하고 지문 검증 계약은 불변. **설계 결정·검증 결과의 단일 소유처** — 전체 재구축과의 동등성 대조 기록 포함.

### `09-embedding-map-web-ui/` — 임베딩 맵 웹 UI

- **plan.md**: `embedding-map/` 도구의 설계 결정·검증 기록 단일 소유처. 시맨틱 검색 엔진(KURE-v1 + FAISS 93,031 청크)의 학습 데이터 2D 맵 + 검색 쿼리 4단계(임베딩→ANN 후보→스코어링→결과) 추적 UI. 줌 플리커 패치 2라운드(컴포지터 레이어 제거·전역 pinch 가드·반경 버킷링), **`run.py --full` 전체 데이터 모드**(93k 포인트 canvas 렌더링, `/api/chunk/{id}` 레지 툴팁, 18.9MB→1.57MB gzip 페이로드)와 라이브 검증 수치 포함.

### `11-api-version-fallback-stamp/` — `/api/version` 0.0.1 원인 분석

- **bug-investigation-findings.md**: 프로덕션 `/api/version`이 항상 `0.0.1`(`buildEnv: env`)을 반환하던 버그의 원인 분석. `docker-compose.yml`의 `${APP_VERSION:-0.0.1}` 하드코딩 기본값이 CI 밖에서 실행된 `docker compose up`/`./deploy.sh` 컨테이너 재생성 시 실제 버전을 가짜 값으로 도장 찍고, 백엔드 폴백 체인 1순위(env)가 `package.json`보다 우선하던 문제. CI export 검증 로그·부트 파이프라인 타임스탬프 기반 시각선, `${APP_VERSION:-}` 패치와 검증 방법 포함.

### `28-keyword-semantic-search-integration/` — 전체 입법예고 검색에 의미 검색 통합

- **plan.md**: `/notices`(전체 입법예고)의 기존 키워드 검색 UI에 의미 검색을 자연스럽게 통합하는 **구현 계획**. **Phase 1(백엔드) 구현 완료(2026-10-12)**: `searchMode`를 `/api/notices/archive`에 추가, `NoticesHybridSearchService`(키워드 패스스루·의미 하이드레이트·폴백·약한 계층·캐시 전용 append·관련도순 페이지네이션) + `NoticeArchiveService.getArchiveNoticesByRankedNums` + `NoticesQueryService.getCacheOnlySearchMatches`. 응답 가산적(`searchMode`/`appliedMode`/`semantic`/항목별 `relevance`), 기본값 keyword(하위호환). 검증: lint·tsc·build·**927 tests/70 suites** 그린. **Phase 2(프론트) 구현 완료(2026-10-13)**: `/notices` 검색 폼에 검색 방식 세그먼트 컨트롤(`자동`/`키워드`/`의미`, 플래그 게이트)과 관련도 칩(`유사도`/섹션/발췌) 추가, `?searchMode=`가 URL·로더·SSR 카드까지 배선(`toNoticeCard`가 `relevance` 이월), `appliedMode==='semantic'`일 때 정렬 슬롯이 관련도순 칩으로 전환, 폴백 배너·약한 계층 공개/숨기기 포함. 모드는 항상 명시적으로 기록(파라미터 삭제 시 플래그 기본값 `auto`로 되돌아가는 버그를 하이드레이션 클릭으로 발견·수정). 기존 `/notices/semantic-search` 진입 버튼(`semantic-search-entry`)은 검색 액션 줄에서 결과 하단 우측 구석(페이지네이션 옆, `PaginationNav` 바깥)으로 이동 — nav 안에 넣으면 `totalPages <= 1`일 때 사라져 빈 결과 케이스 e2e가 깨진다. 검증: `npm run check` 0/0, lint 클린, notices e2e(90개 전수) 89 pass/1 skip, semantic-search e2e 23 pass, SSR 5시나리오 + 하이드레이션 브라우저 클릭 플로우. e2e 스펙(Phase 3)·롤아웃(Phase 4) 미착수. 현재 상태 근거(`/api/notices/archive` → `NoticesQueryService` → `LIKE`/옵션 FTS5, `noticeNum` 정렬·오프셋 페이지네이션, 캐시+아카이브 병합; 의미 검색은 별도 엔드포인트/사이드카). **핵심 설계 결정**: `searchMode`(`auto` 기본/`keyword`/`semantic`)를 기존 `/api/notices/archive`에 추가하고, 새 `NoticesHybridSearchService`가 의미 후보(공개 `MAX_K=50`이 아닌 내부 상한 ~100)를 하이드레이트→필터(날짜/isDone/proposer)→관련도순 페이지네이션. 답변 계약은 가산적(`semantic{...}`, 항목별 `relevance{score,section,excerpt,weak}`), session 14 무결과 키워드 대체 금지·session 20 임계값 노이즈 필터 금지·session 17 SSR 카드 트림 규칙 준수. 캐시 전용(미아카이브) 공고는 키워드 매칭분을 뒤에 append, `source_deleted`는 기존 보존 칩 유지. `/notices/semantic-search` 페이지는 이전 호환용 존치. 6단계 페이즈·검증 매트릭스·미결 결정 6건(D1~D6).

### `30-keyword-fts-default/` — 키워드 검색 FTS 기본화

- **keyword-fts-default.md**: 제안이유 포함 검색 토글을 없애고 키워드 검색이 기본으로 제안이유를 FTS5로 매칭하도록 백엔드(7파일)·프론트엔드(7파일)·e2e를 고친 기록. 설계 판단(FTS만 쓰면 한국어 법률안명 부분일치가 깨져 LIKE 유지, 캐시 매처에 proposalReason 추가), 실 인덱스 집합 실측(`보호`/`임대차`/`국민연금`에서 `LIKE3 ∪ FTS = API total` 일치, `희토류` 0→4, `matchedCacheCount` 근거), 게이트(백엔드 928 테스트·프론트 e2e 253+33), 남은 관찰(중간 부분일치 구멍, `auto` 기본값 재검토, 파라미터 제거에 따른 버전 범프 필요).

### `31-likms-nsm-adapter-integration/` — pal-crawl 2.3.0 + LikmsNsmAdapter 소스 전환

- **likms-nsm-adapter-integration.md**: `pal-crawl` 2.2.0 → 2.3.0 후 새로 추가된 `LikmsNsmAdapter`(국회 의안정보시스템 계류의안)를 기존 NSM 크롤러 자리에 끼워, **호출부 수정 없이** 동일한 NSM 포트(`INsmListCrawler`/`INsmDetailCrawler`)로 목록을 받아 기존 파이프라인(`nsmBillToCachedNotice` → 아카이브 → 캐시 → 알림)을 타게 한 기록. `CRAWLING_NSM_SOURCE=likms` opt-in 플래그(기본 `nsm`, 동작 불변) + `createNsmClient()` 팩토리 교체 + 계류 판정 공유 헬퍼(`isPendingProgressStatus` = `발의`/`접수`, `isCrawlableNsmBill`)로 비의안 행(`billNo` `ZZ22142` 인사청문요청안)을 매핑 전에 차단. **라이브 실측**: 실제 서비스로 계류의안 199건·접수 13건 수집·매핑(드롭 1건), 게이트 lint/tsc/build + **1010 테스트**. 이어서 `/api/stats`·`/api/crawling-transparency`가 `resolveNsmSourceInfo()`로 **활성 소스**(`opinion.lawmaking.go.kr` ↔ `likms.assembly.go.kr`)를 보고하도록 수정(기본값 `nsm`이면 문자열 동일, 1013 테스트)했고, `/status` 페이지도 payload의 `name`을 카드 제목·크론 라벨·비활성 배너에 반영하도록 배선(카드에 `data-testid` 추가, `responsive-contracts`의 `/status` 계약을 testid 기반으로 전환, 크롤러 소유 크론 작업 카드에 활성 수집 소스 배지(`cron-source-pal`/`cron-source-nsm`) 추가, `status.spec.ts` 13 pass + 실 백엔드(LIKMS) 브라우저 실측 + 5개 뷰포트 계약 확인). 남은 작업(버전 범프 미실행, 캡처·삭제 프로브는 여전히 NSM URL, `/crawling-transparency` 이관 흐름 박스 1곳, `responsive.spec.ts`의 `/discussions` 선행 실패) 명시.

### `32-nsm-ua-block-and-probe-storm/` — NSM 포털 UA 차단과 삭제 프로브 폭주

- **nsm-portal-block-and-probe-storm.md**: 운영 로그의 `markSourceDeletedByMissingNsmNums … not confirmed deleted on detail page; left active` 폭주를 추적한 기록. `opinion.lawmaking.go.kr`가 **`LawCast/1.0` 토큰이 든 UA에만** 사이트 오류 페이지(200 + `<body class="errorWrap">`, 5,451 B)를 돌려준다는 것을 UA 매트릭스 2회 반복으로 확정(브라우저·`curl/8.7.1`·`Crawler/1.0`은 정상). 결과: (1) NSM 목록이 예외 없이 `total=0`이 되어 **수집이 조용히 0건**(DB상 마지막 NSM 행 2026-09-09 16:33, 이후 PAL만), (2) `probeNsmDeletedBillAlert`가 영원히 `null`이라 삭제 감지가 죽고(878 `source_deleted` 전부 2026-08-28) 같은 행을 매 사이클 재프로브, (3) 후보 풀 19,845행 대비 LIKMS 목록 15,950건 표본 커버리지 59.8% → **사이클당 약 10,300건 프로브**. 완화(`CRAWLING_NSM_DELETION_DETECTION_ENABLED=false`), 근본 원인 결정(UA 교체 vs NSM 소스 폐기), 후보 집합 재설계(마지막 목록 목격 시각 기록), 조용한 실패 제거, 관측성 구멍까지 정리. Notion `fetch failed` WARN은 별개(현재 도달 정상, 스냅샷 폴백 동작). **코드 패치 적용(§3-1)**: 0행 스캔 WARN, 포털 오류 페이지 감지(`nsm-portal-error-page.util.ts`), 프로브 outcome 분류(`deleted/alive/blocked/error/disabled`), 후보 상한 50 + 무작위 표본, 연속 unreadable 시 패스 중단, 활성 소스 라벨 — 게이트 lint/tsc/build + 1031 테스트 + 프론트 `check`/`status.spec` 13 pass. **후보 집합 재설계(§3-2)**: `nsm_last_seen_in_list_at`·`nsm_list_absence_probed_at` 컬럼 + 마이그레이션 `202610140001`, "목록에서 새로 사라진 행만" 후보(+쿨다운 168h·상한 50), 실 DB 사본 실측 — 완전 목록 0 프로브/200행 결손 시 프로브 전건이 그 200행 안/복귀 시 0, 게이트 75 suites·1042 테스트. **0행 스캔 승격(§3-3)**: 캐시 `crawling:nsmListScanHealth` 런렝스(연속 0건 스트리크·마지막 정상 수집), 임계값 3에서 ERROR 알림+`/api/stats` `status: degraded`, `/status`에 `수집 중단` 배지·전체 상태 주의 필요(전용 e2e 5건), 게이트 77 suites·1065 테스트. **UA 순환(§3-4)**: §3의 "UA 교체" 결정을 기본값으로 구현 — 실제 브라우저 UA 12개 풀(`browser-identities.util.ts`)에서 요청마다 하나를 뽑고, 그 신원이 보내는 클라이언트 힌트·`Sec-Fetch-*`·`Upgrade-Insecure-Requests`까지 함께 보낸다(`browser-request-headers.util.ts`). pal-crawl은 요청마다 `{User-Agent, ...customHeaders}` 스프레드를 만들므로 `customHeaders` 접근자로 클라이언트 하나에서 요청별 회전(이름 집합이 family별로 다르므로 family는 클라이언트당 고정), axios 경로는 요청별 전체 신원 회전. `CRAWLING_USER_AGENT`는 이제 고정용 이스케이프 해치. 검증: 신규 28 테스트 + `https.request` 스텁으로 **실제 pal-crawl 요청 헤더 캡처**.

### `33-likms-source-switch-risk/` — LIKMS 소스 전환 + 수집 활성화 리스크

- **likms-source-switch-risk.md**: `CRAWLING_NSM_SOURCE=likms` + `CRAWLING_NSM_ENABLED=1`을 켰을 때 무엇이 깨지는지 **프로덕션 실측**으로 판정한 기록(전환은 하지 않음 — `CRAWLING_NSM_ENABLED=0` 유지). 실측: LIKMS 계류의안 **15,956건/160페이지**, 표본 8페이지 커버리지(중간 페이지 99%·1페이지 58%(PAL 행)·꼬리 153~160페이지 0% = 2002~2003년 비의안 문서) → 첫 스캔 신규 수백~1,800행. 최고 위험은 **생성은 LIKMS, 삭제 판정은 NSM**이라는 분리: LIKMS에만 있는 2221889의 NSM 상세 페이지가 `안건정보가 없습니다`를 반환함을 실측(같은 페이지의 2221888은 정상) → 상세 프로브가 도는 순간 `source_deleted` 오탐(생성 시점엔 행이 없어 no-op, 프로브 단계에서 확정). 그 밖에 pending 스캔이 서버 필터 부재로 **maxPages 없이 전체 순회 = 320요청/20분(≈23,000/일)**, 프로브 풀 40→수백(`content_bill_number IS NULL` 우선), 캐시 5,000 교체, 6자리 비의안 id 유입, 0건 페이지 조용한 스캔 절단, compose 경로로만 env 주입. 권고: 삭제 감지 off로 먼저 켜고, 스캔 상한/필터를 넣고, 삭제 권한을 소스로 이관한 뒤 감지를 재개. **적용 패치(backend-v1.15.1, §4-1)**: 활성 소스가 likms면 `isNsmDeletionDetectionEnabled()`가 env 값과 무관하게 false(삭제 오탐 경로 전면 차단, 스킵 로그에 사유 표기), `isNsmPendingStreamRedundant()`가 두 pending 스트림(크론·동기화)을 건너뛰고 전체 목록 스캔의 분류를 사용, pal-crawl 실물로 어댑터 `filterPending`과의 일치를 고정하는 계약 스펙 추가. 남은 것: 전체 목록 스트림은 그대로 순회(요청량 절반만 감소), 캐시 교체·꼬리 비의안 문서·조용한 스캔 절단은 미해결.

### `34-likms-live-pipeline-verification/` — LIKMS 실제 활성 상태 라이브 파이프라인 검증

- **likms-live-pipeline-verification.md**: `CRAWLING_NSM_SOURCE=likms`가 실제로 켜진 프로덕션(`10.20.0.1`)과 공개 사이트(`law.viento.me`)에서 계류의안 크롤러의 종단 경로를 실측한 기록. **정상**: 목록 160페이지·15,958행·unique 15,164·pending 77 수집, 중복 pending 스트림·삭제 프로브 스킵 로그 확인, `Pending sync done - new=214 newPending=77 syncOnly=137 sourceDeleted=0`, 90분간 신규 270행(`archive 21274→21488`)·`created` 이벤트 270건·캐시 1207→1458·요약 백필 스테이징 314건, 공개 API가 `likms.assembly.go.kr` 링크·`contentId: null`로 노출. **확정 결함**: 270행 전건이 NSM 포털 오류 페이지(`errorWrap`, 6,207 B 고정, `responseUrl=opinion.lawmaking.go.kr/...`)를 스냅샷으로 저장 — `proposalReason` 0건·`content_bill_number` 0건, AI 요약 `not_supported`(비교 기준: 전환 전 contentId-null 행 19,867건 중 19,395건은 제안이유 보유). 원인은 `captureNsmDetailFull`/`buildNsmDetailUrl`이 소스를 따르지 않고 `NsmLmSts` 하드코딩인 점(§31 line 126·§33 line 79 잔여 항목). **부수**: 신규 270행 중 `법률안` 54건뿐, `결의안` 88·`동의안` 13·`징계안` 다수 등 약 80%가 비법률안 계류의안으로 파이프라인 유입. **미검증**: 알림 발송(부트 파이프라인 억제로 미발생), 전환 안정화 이후 크론 사이클.

### `43-admin-notice-slow-response/` — 관리자 공지 느린 응답 구멍 분석·수정

- **admin-notice-ssr-timeout.md**: Notion 지연/실패 시 SSR이 끌려다니던 원인 2건(① `/top`이 `{id,title}`만 반환하면서 본문 변환 전체를 대기 ② 콜드 리프레시 합산 무제한)과 수정 기록. 백엔드 `getPublishedNotices({includeBodies})`·`refreshFull`/`refreshLight` 분리·15초 대기 예산(`NOTION_REFRESH_BUDGET_MS`) + 프론트 2500ms 최소 패치. 검증: 백엔드 31/31·프론트 check 0/0·e2e 7/7.

### `38-summary-backfill-recovery-wedge/` — AI 요약 백필 복구 패스의 고정

- **summary-backfill-recovery-wedge.md**: "LIKMS 데이터에서 이후 리비전에 제안이유가 생기면 AI 요약 백필을 정상적으로 타는가"를 프로덕션 실측으로 검증한 기록. **결론**: 경로는 존재하고 도달한 행은 정상 처리(2221891 ready, 2221894~2221896 당일 ready, 2220952 체인 이유로 ready, 부트 패스 209건 failed=0)되지만, 정확히 이 케이스를 담당하는 `not_supported` 복구 스캔이 **영구히 멈춰 있다**. 원인은 `collectSummaryBackfillCandidates`(notice-archive.service.ts:1747-1782)와 스테이징 루프(archive-sync-phase-executors.ts:1581-1610)가 ACTIVE 조인 이후의 **짧은 페이지를 데이터 끝으로 해석**하는 것 — 조인은 `source_deleted`/`renumbered` 행을 의도적으로 떨어뜨리므로 그런 행이 낀 페이지는 항상 1행 짧다. 프로덕션 트리거는 `2214911`(`not_supported` + `source_deleted`), 창 `[2214749, 2214788, 2214857, 2214911, 2214912]`. **정확 재현**: 프로덕션 `not_supported` 377행을 그대로 시뮬레이션하면 `staged=209, stop=2214912`로 로그의 `scanned=209 stagedPending=209`·`summaryBackfillProcessedTotal: 209`와 일치. **결과**: `notice_num > 2214912`의 active·contentId-null `not_supported` 143행(모든 LIKMS 2219xxx/2220xxx/2221xxx)은 절대 스테이징되지 않는다(예: 2221042는 헤드 리비전에 제안이유 3,863자를 렌더하면서 `not_supported`, 요약 상태는 2026-09-16 이후 미갱신). **부수 결함**: 15분 `PROPOSAL_REASON_BACKFILL_DRAIN` cron은 컨테이너 기동 후 `lastRunAt: null`(재시작 시에만 백필 실행), contentId SET `not_supported` 22행은 `!row.contentId` 필터로 복구 대상에서 제외되고 `generateSummaryForNotice`의 contentId 분기가 체인을 무시하고 PAL 라이브 조회만 쓴다. **수정 이력**: 짧은 페이지를 커서 전진으로 처리(상태 테이블 기준 페이징 + skip=0 드레인) — backend-v1.15.5. **contentId 분기 체인 폴백은 §9에서 수정**(live payload → 호출자 해소값 → 체인 헤드, unit 4건·e2e 1건이 구버전에서 실패 확인). **§10에서 수정**: 15분 틱이 요약 백필을 크롤/브라우저 가드 뒤에 두던 구조를 분리 — NSM 드레인만 `isSchedulerBusy` 가드를 유지하고, 요약 백필은 archive-sync write-heavy 가드만 받으며 스킵 시 프로덕션 로그를 남긴다. 라이브 근거: 컨테이너 업타임 동안 `lastRunAt=null`·로그 0줄, 11:39 틱 시점에 phase/워커/큐가 모두 비어 있었는데도 미실행(→ 크롤 가드가 원인). unit 3건(구버전에서 2건 실패)·e2e 45·1121 tests. **배포 후 확인**: `lastRunAt`이 `null` → `2026-10-14T12:54:37Z`·`13:54:37Z`로 15분 주기로 실제 실행되고, 패스마다 `scanned=340 stagedPending=315` 후 큐를 0까지 드레인(`failed=0`). **§11에서 수정**: `updateSummaryStatesByNoticeNums`가 `orUpdate` 목록에 `updated_at`을 포함하지 않아(그리고 TypeORM이 SQLite 계열에는 `updated_at = DEFAULT` 보정을 넣지 않아) 백필 적용 경로가 처리한 행의 `updated_at`이 삽입 시점에 멈춰 있었다 — 프로덕션 `2221036`·`2221042`는 11:17 패스에서 ready가 됐는데도 `updated_at=2026-09-16`. 실 SQLite spec 4건(구버전에서 일괄 경로 2건 실패), 81 suites·1125 tests. **배포·실측(backend-v1.15.6)**: `updated_at >= 13:54:00` 창이 주기 패스가 스테이징한 `not_supported` 315행만 집어내고(스팬 13:54:10~14:01:14) `ready` 행은 0건이며, `not_supported` 340행 중 미스탬프 25행이 정확히 의도적 스킵(22 contentId SET + 3 비활성 아카이브 행)이라 `315+22+3=340`이 로그의 staged 수와 일치한다. 창을 배포 시각으로 잡으면 패스가 겹치고 크롤 경로 쓰기가 섞이므로 **패스 시작 시각 기준**으로 감사할 것. **§12에서 수정**(미릴리스): 두 쓰기 경로가 요청을 항상 변경으로 취급했다 — 일괄 경로는 배치 전체를 `ON CONFLICT DO UPDATE`로 써서 복구 불가 315행을 15분마다 제자리 다시 쓰기했고(그래서 `updated_at`이 패스 마커로 동작했다), 단건 경로는 무조건 `repository.update`를 실행했다. 이제 두 경로 모두 저장된 상태를 먼저 읽어(인덱스 조회 1회) `ai_summary`·`ai_summary_status`가 이미 같은 행을 문장에서 제외하고, 전부 같으면 일괄 문장을 아예 만들지 않는다. `SummaryStateWriteStats`로 changed/skipped를 반환하고 적용 로그에 `rewritten=`·`unchanged=`를 추가했으며, 반환 집합은 그대로라 적용 큐 드레인은 변하지 않는다. **감사 방법 변화**: `updated_at`은 이제 "마지막 패스"가 아니라 "마지막 판정 변경"이고, 패스 범위는 staged 라인 + `unchanged=` 카운터로 본다. 실측(파일 SQLite·315행×5패스): 구형 1575행 쓰기/중간값 5.2ms → 신형 0행/1.4ms. **§13에서 수정**(미릴리스): `getNotSupportedSummaryRecoveryPage`(+ 같은 복구 용도의 `getPendingSummaryPage` 폴백)가 `(row) => !row.contentId`로 PAL 행을 걸러내고 있었다 — 라이브 페이로드가 항상 이유를 준다는 가정인데, 이후 리비전에 이유가 도착한 행은 스냅샷도 비어 있고 라이브에도 없고 체인에만 있어 영원히 `not_supported`로 남는다(§11.2에서 미스탬프로 남던 22행이 정확히 이것). 필터를 제거했고, §9의 생성기 우선순위(라이브 → 호출자 해소값 → 체인 헤드)가 이 확대를 안전하게 만든다. 비용 명시: 이유가 어디에도 없는 ~20개 contentId 행이 ~315개 contentId-null 행과 함께 매 패스 PAL 조회 1회씩 재시도된다(§12가 그 쓰기를 막는다). 검증: unit(3101 contentId + 3102 NSM → `[3101, 3102]`, 구버전은 `[3102]`)과 e2e(9401을 contentId로 아카이브 → 체인 복구 이벤트 추가 → `not_supported`로 두고 → 복구 페이지에 포함, 생성기에 넘기면 체인 텍스트로 `ready`)가 **둘 다 구버전에서 실패**하고, 픽스처 함정(복구 이벤트 자체가 요약 상태를 `not_requested`로 재개방하므로 `not_supported`는 복구 이후에 써야 함)도 기록했다. **§14에서 수정**(미릴리스): 적용 워커가 영속된 모든 행을 캐시 페이로드로 넘겨, `updateCache`가 전체 recent-notices 목록(프로덕션 1485건·2,841,566바이트·2.84MB)을 병합·정렬해 통째로 덮어쓰는 일을 배치마다 반복했다(패스당 160 store 쓰기·227MB, 로컬 병합/직렬화 221.9ms). `SummaryStateWriteStats.changedNoticeNums`로 변경된 행만 캐시에 반영하고, 변경이 없는 배치는 캐시 호출 자체를 하지 않는다(일괄 경로가 없으면 종전 동작 유지). 실측은 프로덕션 페이로드를 입력으로 한 임시 벤치로 했고, `fault-isolation.spec.ts`의 신규 2건이 구버전에서 `Expected 0 calls / Received 1`로 실패함을 확인했다.

### `41-snapshot-source-alignment/` — 스냅샷·스크린샷 수집 페이지 고정

- **snapshot-source-alignment.md**: "LIKMS 공지의 스크린샷이 왜 국민참여입법센터 기준으로 저장되는가"를 프로덕션 실측으로 규명하고 수집 소스 고정 규칙을 넣은 기록. 실측(읽기 전용 SQLite): likms URL을 가진 275행 중 **274행**의 `source_html`이 NSM 404 셸(`errorWrap`/`요청페이지가 없습니다`)이고 스크린샷이 전부 동일한 **21,977B** 이미지, 정상 likms 행만 118,479B. 손상 행의 메타데이터는 `requestUrl`=likms 리스트 링크, `responseUrl`=opinion.lawmaking.go.kr/gcom/nsmLmSts/... (200)로, 브라우저가 실제로 NSM 포털에 도착했음을 보여준다. 원인은 시점: `captureNsmDetailFull`이 활성 수집 소스로 분기하기 시작한 **#201/v1.15.2(2026-10-14 17:06 JST)** 이전 배포가 likms 공지에도 `buildNsmDetailUrl`을 열었고, NSM 포털이 모르는 의안에 HTTP 200 + 404 셸로 답해 이를 "성공한 캡처"로 저장했다(06:00~08:11 UTC 275행 전부 → 08:49 UTC 첫 행은 likms 정상). 남은 결함은 규칙 가장자리 4가지: ① `captureNsmDetailScreenshot`이 likms 분기보다 `isNsmCrawlerEnabled()`를 먼저 검사해 NSM 포털 플래그가 꺼지면 likms 스크린샷이 조용히 유실 ② `ArchiveOrchestratorScreenshotCoordinator`의 큐 드레인·백필 게이트도 같은 플래그 ③ 캡처가 실제로 어디에 도착했는지 검증 없음 ④ `requestUrl`에 시도한 URL(리스트 링크)을 기록. **수정(backend-v1.16.2)**: `isSnapshotSourcePageUrl(url, source)` + `SNAPSHOT_SOURCE_HOST`로 likms 캡처가 `likms.assembly.go.kr` 밖에 도착하면 전체 캡처는 throw·스크린샷은 null(교차 포털 폴백 없음), `captureNsmDetailScreenshot`은 likms 분기를 먼저 실행(NSM 포털 플래그는 그 포털만 게이트), `isSnapshotSourceCaptureEnabled() = isLikmsNsmSourceEnabled() || isNsmCrawlerEnabled()`로 큐·백필 게이트, `captureNsmDetailFull`이 `requestUrl`을 반환하고 모든 `httpMetadata` 기록이 이를 저장, 대수 하한을 스크린샷·스냅샷 3개 풀(`getNoticesWithMissingScreenshots`·`getNoticesWithMissingNsmScreenshots`·`getNoticesWithMissingSnapshotArtifacts` 양쪽)로 확대. **의도적 미복구**: 프로덕션 트리거 `trg_notice_archives_prevent_update`가 `source_html`/`screenshot_blob`을 NULL→값 1회만 허용(202608130001)하고 삭제는 `trg_notice_archives_prevent_delete`가 막으므로 274행은 교체 불가 — 운영자가 "수집 규칙만 수정"을 선택했고 스냅샷 불변성은 그대로 유지(손상 이미지는 사전 결함 아티팩트로 남는다). 검증: lint·tsc·build·83 suites·1185 tests·comment 0(스펙: likms 캡처가 NSM 포털 도착 시 거부·스크린샷 폐기, NSM 비활성에서도 likms 스크린샷 캡처, 코디네이터 게이트 진리표, 세 풀의 `moreThanOrEqual(2200000)`, 스크린샷 실패 스펙 픽스처를 현 대수로 이동).

### `40-backfill-assembly-scope/` — 백필 풀의 대수 기준 하한

- **backfill-assembly-scope.md**: "왜 1953년 의안까지 제안이유 백필이 도는가"를 프로덕션 실측으로 규명하고 범위 하한을 넣은 기록. 아카이브에는 두 번호 체계가 공존한다 — 22대 21,461행(`2200001`~`2221897`)과 이전 대수 33행(`20490`~`50589`, 전부 `contentId IS NULL`). 의안번호는 `<대수><5자리 일련>`이므로 이전 대수 행은 어떤 소스도 상세 페이지를 주지 않는다(likms `has no detail page`, 21076의 제안일자 1953-11-14). 그런데 두 백필 표면(제안이유 후보 `getProposalReasonRetryCandidates`, 요약 백필 커서 `readSummaryBackfillCursorPage`)은 상태로만 행을 골랐다. 비용은 실측으로 확정: 후보 풀 334행 중 33행이 구 대수이고 번호가 가장 작아 20행 페이지를 전부 차지(디스코드 경고 20건/틱), 요약 패스는 매번 `scanned=319 stagedPending=316` = 286 + 33으로 33행을 영구 재스테이징. trial 이력 스탬프(v1.16.0)는 순서만 바꿔 이들을 다시 앞으로 불러들인다. **수정(backend-v1.16.1)**: `ARCHIVE_SYNC.CURRENT_ASSEMBLY`(기본 22, `ARCHIVE_SYNC_CURRENT_ASSEMBLY`로 노출)와 파생 `BACKFILL_MIN_NOTICE_NUM = CURRENT_ASSEMBLY * 100000`(기본 2200000)을 도입해 후보 쿼리·요약 커서(요약 상태 테이블·아카이브 폴백 양쪽)·관측 스크립트 풀 술어에 같은 하한을 적용했다. 삭제가 아니라 스코프 경계이며(레거시 행의 아카이브·수명주기·요약 상태 불변), 다음 대수는 상수만 올리면 된다. 검증: 실 SQLite spec에서 구 대수 행(20490·21076·50589)이 unrecoverable·미시도여도 후보로 나오지 않음, 목 커서 쿼리 인자가 `moreThanOrEqual(2200000)`, 관측 픽스처를 현 대수 범위로 옮기고 레거시 1행이 풀 카운트에서 빠지는지 확인, 게이트 lint·tsc·build·83 suites·1172 tests·comment 0. 스크린샷 아티팩트/스냅샷 아티팩트 백필은 스크린샷 `NULL` 0행·`source_html` 공백 0행으로 레거시 행을 건드리지 않아 범위 밖으로 남겼다(후속 `41-snapshot-source-alignment/`에서 같은 하한을 세 풀 모두에 적용).

### `39-likms-reason-backfill-throughput/` — 15분 요약 백필의 LIKMS 백로그 처리량 실측

- **likms-reason-backfill-throughput.md**: "15분 주기 요약 백필이 LIKMS 제안이유 백로그를 실제로 따라잡는가"를 `backend-v1.15.6` 프로덕션(컨테이너 기동 `11:59:38 UTC`, 실측 `14:50~15:10 UTC`)에서 배치 크기·처리량 근거로 측정한 기록. **결론: 요약 백필은 병목이 아니고, 같은 틱의 드레인이 무실행 + 선입선출 head-of-line으로 백로그는 0행 진행 중이다.** 실측: 틱 `9-59/15 * * * *`이 13회 발생해 요약 백필 반쪽이 **12회 실행**(각 `scanned=340 stagedPending=315 retryScanned=0 stagedRetry=0 queue=0`, 적용 배치 63개×5행을 약 25초에 드레인 = 12행/s, 그 25초 중 15.8초는 250ms 배치 간 대기)되고 **스킵 1회**(12:09 UTC, integrity check), 그동안 판정 변경은 **0행**(`ready` 21,154·`not_supported` 340 불변 — 315행이 전부 `contentId IS NULL`이라 Ollama 미호출, `ollama.summary.total=0`). 반면 **제안이유 드레인은 13틱 중 0회**: 로그 0줄 + Redis `crawling:proposalReasonRetryQueue` 키 부재(TTL 48h라 한 번이라도 시드했으면 남는다) + 크론 상태. 차단 원인은 규명됨 — 요약 반쪽이 실행된 11틱 전부에서 archive-sync write-heavy가 false였으므로, 드레인에만 남아 있는 `isSchedulerBusy({includeBackground: true})`가 매 틱 true였다(§38 §10이 요약 백필에서 제거한 구조가 드레인에는 남았고 그 스킵은 debug 레벨이라 조용함). **실비용**: Ollama GIN 로그 24h 69건이 **16.2~50.2초/건**(프롬프트 평가 8.0~41.5초/200~968토큰, 슬롯 1 직렬 → **≈144건/h** 상한). **백로그**: 후보 술어 그대로 카운트해 **925행**(나이 `30-90d` 379·`<7d` 296·`7-30d` 158·`>90d` 92, 649행이 24h 초과), 구성은 `contentId IS NULL` 745행(noticeNum 20490~2221897) + `contentId` 있음 180행(2219108~2221827); 7일 제안이유 도착은 294건(≈1.75건/h)이고 **LIKMS 전환 이후 0건**(마지막 09:49:41 UTC). **두 번째 결함**: 후보 쿼리가 `ORDER BY noticeNum ASC LIMIT 20`에 시도 이력 필터가 없어 선두 20행(20490~21076, **20/20 `contentId IS NULL`·의안번호 없음** = 사직의건·결의안 등 제안이유가 없는 절차 안건)이 매 틱 재시드되고 likms 상세 미해결 → null → 즉시 큐 제거 → 다음 틱 같은 20행 — 신규 진행 0행이며 실대상 앞 267행이 영구 차단. **용량 vs 수요**: 공급 80행/h·요약 144건/h 대 수요 1.75건/h로 상한은 수요의 45~80배이고, 드레인 1틱 비용(20×(캡처+25초)≈600초)도 15분 주기 안에 들어가므로 문제는 용량이 아니다. 측정만 했고 코드는 바꾸지 않음(재현 명령 4종 포함). **§11 수정(미릴리스)**: 후보 커서를 시도 이력(`proposal_reason_retry_count`/`proposal_reason_retried_at`) 기준으로 전진시키고 드레인이 시도한 행을 `finally`에서 스탬프(영구 제외 없음, 실 SQLite spec 7건 중 3건이 구 정렬에서 실패). **§12 수정(미릴리스)**: 드레인 가드를 브라우저 임대 기준으로 좁히고 스킵 대신 유한 대기 — 재실측 0/15틱 vs 요약 백필 15/15로 차별 조건은 `isSchedulerBusy({includeBackground:true})` 하나뿐이었음을 확인, archive-sync write-heavy만 프로덕션 로그와 함께 디퍼하며 나머지는 임대·크롤 fast path를 300s까지 기다린 뒤 blocker 이름과 함께 `deferred this tick`을 남긴다(대조군: 대기 루프를 1회 프로브로 되돌리면 신규 5건 중 2건 실패). **§13 관측 절차·지표**: `src/scripts/proposal-reason-drain-observation.ts`가 틱 단위 표(로그의 seed/att(log)/resolved/queue/wait + DB의 att(db)/realAtt/arriv/pool~)와 판정 7종을 출력하고 fail 시 exit 1 — 판정 임계, 배포 전후 재생 방법, 재사용 가능 20행이 약 16틱 뒤에 도달한다는 예상 타임라인, `att(db)`가 행별 마지막 시도만 반영한다는 한계까지 기록. **§14 별건**: 후보 술어 COUNT가 프로덕션에서 139.2s/137.1s, 동등한 집합 표현은 2.836s(48배·동일 결과) — 드레인이 틱마다 브라우저 작업 전에 약 2.3분을 쓰며 §8의 틱 비용 추정에 빠져 있었다(미수정). §6의 925행은 컬럼 기준 상위집합이고 후보 술어 적용 시 334행(재사용 가능 20행)이다.

### `37-pal-html-fallback-source-guard/` — PAL HTML 폴백의 소스 게이트

- **pal-html-fallback-source-guard.md**: v1.15.3 검증 중 발견한 두 번째 프로덕션 결함. `extractPalFieldsFromSourceHtml`가 **모든** 아카이브 행에 PAL 공지 페이지 셀렉터(`<li>제안회기 : …</li>`, 본문 첫 `<tbody><tr>`의 `<td>` 0–4 = 의안번호/제안자/제안일/소관위원회/회부일)를 적용해 왔는데, v1.15.2 이후 LIKMS 행은 `likms.assembly.go.kr` 상세 페이지를 `source_html`로 저장하므로 같은 셀 위치가 무관한 텍스트를 담았다. **라이브 증거**: notice `2221897`의 `originalContent.committee = "제안회기 제22대(2024~2028)제439회"`, `referralDate = "문서"` — 스냅샷·diffchain 어느 쪽에도 없는 값(rev2는 `proposalSession`만 변경)이고, UI가 `originalContent.committee ?? notice.committee`를 쓰므로 정상 `소관위원회`까지 덮어썼다. 과거 NSM `errorWrap` 페이지에는 `<tbody>` 행이 없어 증상이 가려져 있었다. **수정**: 아카이브된 `requestUrl`/`responseUrl`이 `pal.assembly.go.kr`인 경우에만 폴백 적용(`isPalNoticePage`) — `contentId`가 아니라 URL로 게이트한 이유(채택 근거: likms `billId`가 PAL contentId와 동일하다고 문서화돼 있어 향후 PAL 보강이 LIKMS 행에 contentId를 붙일 수 있음), 프로덕션 21,030행 호스트 분포 실측 표 포함. **검증**: 비PAL 테스트는 가드 제거 시 실패·PAL 테스트는 양쪽 통과, 게이트 80 suites·1113 tests·e2e 43·comment 0. **인접 미해결**: `originalContent.title`이 의안명이 아니라 발의정보 라인, 일부 LIKMS 행은 캡처 후에도 `proposalReason` 공백(미규명), 잘못 저장된 스냅샷 재작성 불가.

### `36-detail-chain-head-overlay/` — 기본 상세 응답의 리비전 정체 수정

- **detail-chain-head-overlay.md**: LIKMS 캡처 수정(v1.15.2) 이후 `proposalReason`은 백필됐는데도 상세 페이지가 나머지 필드를 이전 리비전 값으로 렌더하던 결함의 근본 원인과 패치. **실측**: `GET /api/notices/2221891/detail`이 `revision.resolvedRev=2/headRev=2`를 광고하면서 `billNumber·proposer·proposalDate·committee·referralDate·noticePeriod·proposalSession`을 전부 null로 반환, `?rev=2`는 정상값 반환, `?rev=1`은 기본 응답과 동일(=`기본 = 직전 리비전`), 공개 SSR payload(`law.viento.me/notices/2221891`)에서도 같은 null 확인. **원인**: `applyCurrentOverlayToDetail`이 체인 헤드 오버레이를 목록 항목용 7개 필드로만 적용한 반면 리비전 경로(`applyRevisionOverlay`)는 `revisionTrackedFieldPaths` 전체를 적용 — `updateNsmHtmlAndDetail`로만 복구되는 필드가 헤드에는 있는데 기본 응답에는 없었다. **수정**: `detailChainHeadFieldPaths`(별칭 포함)를 `getLatestFieldValuesForFields` 1회 조회로 읽어 `applyTrackedValue`(리비전 경로와 동일한 writer)로 적용 → 기본 응답이 정의상 `?rev=headRev`와 일치. `isDone`은 양쪽 모두 제외(요약 상태 테이블 소유), 기존 7필드 가드(`canonicalizeProposalReason`·필수값 trim·`contentId`)는 그대로 두는 가산적 변경. **검증**: 신규 unit 1 + e2e 1(실 SQLite에서 `upsertNoticeArchive` → `updateNsmHtmlAndDetail` → 기본 응답 vs `?rev=headRev` 비교), **서비스 변경만 stash하면 e2e 1건 실패·복원 시 11건 통과**로 반증 확인, 게이트 lint/tsc/build/`npm test` 80 suites·1111 tests/`test:e2e` 43/comment-language 0. **배포 검증**: `backend-v1.15.3` 배포 후 라이브 API가 기본 응답에서 `billNumber`/`proposer`/`proposalDate`/`proposalSession`을 반환하고 SSR 페이지가 `notice-fact-제안일`/`notice-fact-제안회기` 행을 렌더. **남은 것**: `originalContent.committee`(PAL `contentCommittee`)·`referralDate`·`noticePeriod`는 pal-crawl `INsmBillDetail`에 필드가 없어 헤드에서도 null일 수 있고(단 목록 레벨 `notice.committee`(`소관위원회`)는 likms 목록 아이템이 업서트 시 채우며, 신규 행이 빈 값인 것은 위원회 회부 전이라 정상), 잘못 저장된 `source_html`/`screenshot_blob`은 여전히 재작성 불가.

### `35-likms-detail-capture-source-fix/` — LIKMS 상세 캡처 소스 추종 수정

- **likms-detail-capture-source-fix.md**: §34에서 찾은 두 결함의 근본 원인과 패치. 원인은 `captureNsmDetailFull`/`captureNsmDetailScreenshot`가 `NsmLmSts`와 `buildNsmDetailUrl(opinion.lawmaking.go.kr)`을 하드코딩하고 `NsmLmStsParser`로 파싱한 것 — 목록·상세 조회(`getNsmDetail`)만 소스를 따르고 캡처 경로는 따르지 않았다. 수정: `isLikmsNsmSourceEnabled()`로 분기해 likms 경로(`LikmsCrawler.resolveBillId` → likms 상세 페이지 네비게이션·스크린샷, 파싱 필드는 `LikmsNsmAdapter.getDetail`의 `심사정보` 조각)를 추가하고, Waitingroom·NSM 삭제 휴리스틱은 likms에서 제거. `buildLikmsBillDetailUrl`·`captureLikmsDetailScreenshot`·공용 `fitScreenshotWithinSizeLimit` 추가. **백로그 판정**: `제안이유` 등 상세 필드는 기존 `PROPOSAL_REASON_BACKFILL_DRAIN` cron이 `billNo → notice.num` 폴백으로 자동 복구(diffchain 경로), 그러나 잘못 저장된 `source_html`/`screenshot_blob`은 first-fill 트리거 때문에 재작성 불가 — 별도 마이그레이션 필요. 검증: 신규 3 테스트, 게이트 80 suites·1110 테스트, backend v1.15.2.

### `29-search-ui-persona-audit/` — /notices 검색 UI 페르소나 사용성 실측·개선

- **usability-audit-and-improvements.md**: `/notices` 검색 UI가 일반 시민부터 법조인까지 포괄적으로 쓸 만한지 **mock 렌더 실측**으로 판정한 기록. SSR 프로브 8개 상태 + 1440/390 브라우저 측정(innerText·레이아웃·오버플로·탭 영역). 발견: 모드 설명 0건, 의미 모드가 **부분집합**이라는 고지 없음(계획 D6 미결), 0건 막다른 길, 유사도 칩 설명 없음, 콜드 스타트 어포던스 0건. 개선 6건(모드별 1줄 설명·범위 고지+키워드 링크·0건 회복 2방향·칩 `title`·예시 검색어 3개 로더 생성)과 검증(SSR 상태 매트릭스, notices e2e 89 pass, semantic e2e 26 pass) 포함.
  **2차(§5~§7)**: 실 백엔드/엔진을 붙여 SSR·브라우저로 재측정하며 한계를 다시 판정. 의미 모드의 `stats.totalArchiveCount`(전체 아카이브 21,188)를 결과 건수로 오용해 문서 제목이 21,188건을 광고하던 문제, 무관한 쿼리에 약한 계층이 **100장 카드로 쏟아지던** 문제를 실측으로 찾아 수정(온디맨드 키워드 건수 대조 39 vs 509, 약한 계층 10건 배치 페이징). 예시 검색어는 이 라운드에서 KST 날짜 결정화를 시도했다가 **같은 날 전원이 같은 칩을 보게 되어 오너 결정으로 랜덤 추출로 되돌렸다**(§5.3) — 다시 결정화하지 말 것. 보드 의미 UI에 `e2e/semantic-search-board.spec.ts` 6개 테스트를 새로 붙였다(1차 기능은 수동 검증뿐이었다). 검증: mock e2e 256 pass, semantic e2e 33 pass.

### `10-index-last-update-tracking/` — 시맨틱 인덱스 마지막 업데이트 시각

- **plan.md**: 인덱스 갱신 경로 분석(호스트 03/06, 사이드카 틱·부트 리페어가 `VectorIndex.save`로 수렴)과 시각 기록의 단일 소유처. `id_map.json`의 `updated_at` 스탬프(재시작 후 유지) -> `SemanticSearcher.index_updated_at` -> `EngineState.mark_ready/reload` 채택 -> 사이드카 `/search` -> 백엔드 API -> 프론트 "마지막 업데이트" 표시까지 **미션 3단계 전부 구현·검증한 기록**. 틱 결과와 시각의 소유권 분리, 크로스 언어 계약 이중 소유 주의, 레거시 `null`->"기록 없음" 계약 포함.

### `08-semantic-search-production-deploy/` — 시맨틱 검색 프로덕션 배포

- **plan.md**: `semantic-search/` 사이드카의 프로덕션 배포·백엔드 연동 로드맵. 코드베이스 조사 표, 사이드카↔백엔드 API 계약, 완료된 Docker/설정 작업과 남은 작업 우선순위(§3.B 항목은 2026-10-01 기준으로 갱신됨 — 핫 리로드·스케줄링은 구현 완료). **배포 관련 남은 작업의 단일 로드맵.**
- **incremental-update-pipeline-design.md**: 정기 인덱스 갱신 파이프라인 설계 **및 구현의 단일 소유처** — 공유 `lawcast_db` 볼륨(WAL/-shm/uid 처리), 사이드카 내부 스레드 스케줄(기본 60분), load-validate-swap 핫 리로드(`POST /reload`), 부트 리페어·삭제 가드·지문 자가치유 매트릭스. §7 항목 전부 구현됨(2026-10-01).
- **production-readiness-status.md**: 프로덕션 레디니스 **측정 기반 현황 분석**(2026-10-01). ① 엔진 구현 상태 ② 도커 환경(uid 1001 볼륨 마운트·lawcast_db 배선·세 게이트·`POST /reload` 라이브 실측) ③ 백엔드/프론트엔드 대응 상태 3축 정리 + production-ready까지 남은 작업의 '남은 이유·완료 기준' 목록. 최신 실측 기준선.

### `13-sidecar-concurrency-audit/` — 시맨틱 검색 사이드카 동시성 감사

- **sidecar-concurrency-analysis-and-tests.md**: `semantic-search/service/app.py` HTTP 사이드카 구조 분석 + 블로킹 구간 코드 감사(스냅샷 락·백그라운드 로드·비차단 flock 확인)와 `tests/test_concurrency.py` 5개 동시성 테스트 실측치. **측정 함정 4건 기록**: 클라이언트 SSL 컨텍스트의 GIL 경합(~0.42s 측정 오염 → 사전 클라이언트 생성으로 해결), 서브프로세스 `stdout=PIPE` 미소비 데드락, 콜드스타트 기준선 왜곡(2.56s vs 0.11s → 3회 워밍업 + 3라운드 중앙값 필요), HuggingFace Hub 재검증으로 인한 엔진 로드 네트워크 의존성(정상 10s vs 허브 불가 143s → `HF_HUB_OFFLINE=1`로 아웃라이어 제거). **overlap_ratio 분산 계측 귀인(단발 0.56–0.79)**: (a) 콜드 기준선 전체 상승 → ratio 과소(중복 주장 부정확), (b) 동시 배치 wall 편차 → ratio 과대(0.85 임계 플리커), 클라이언트 오버헤드는 `client_delta=0.000s`로 배제 → 3라운드 중앙값(0.65–0.69, 스프레드 0.04) 재보정 + 0.85 마진 근거를 테스트에 문서화. GIL-vs-락 분리: 지연 3.4–4.1x 상승이면서 `max/sum`=0.65–0.69(락이면 ~1.0) → GIL/CPU 포화 증거. **2026-10-10 갱신**: device=auto가 mps를 잡으면 wall/sum이 0.86–0.92로 떠 0.85 게이트가 지속 실패(큐잉 아님 — 전 지연시간이 batch wall에 수렴, 즉 동시 시작) → 하드웨어 독립 **1차 완료자 게이트**(`min ≥ 2×median(single)`: 락이면 ~1x, 정직 실행은 3.0–5.5x)로 재설계 — wall/sum·사다리 스프레드 게이트는 부하에 흔들려(정직 실행 wall/sum 최대 1.02, 스프레드 0.57) 인쇄 전용으로 강등(2026-10-11).

### `14-relevance-tier-search/` — 시맨틱 검색 관련도 계층화

- **plan.md**: 검색 결과를 코사인 유사도 2임계값(`LAWCAST_SEMANTIC_MIN_SIMILARITY` 0.25 / `LAWCAST_SEMANTIC_CLEAR_SIMILARITY` 0.45)으로 명확/약한/무관 3계층으로 분리한 크로스 스택 설계 — 엔진 `search_tiered` → 사이드카 `weakResults` → 백엔드 통과 → 프런트 빈 결과 화면의 reveal 버튼. **CRITICAL**: 무결과 키워드 폴백 제거(무관 쿼리는 반드시 빈 결과), 크로스 언어 계약(`semantic-search.contract.spec.ts`) 양쪽 동시 수정 규칙, Svelte 5 `$state` 프록시 identity 함정(`$state.raw` 필요), 로더 단순화(f4b2ee2) 이후 깨진 로딩 e2e 3건(사전 존재) 기록.

### `15-citizen-ux-feedback/` — 시민 접근성 UI/UX 피드백

- **citizen-ux-feedback.md**: 핵심 목표 "일반 시민의 쉬운 법률안 접근" 대비 프론트엔드 UI/UX 전수 분석(홈/목록/상세/의미 검색/알림 여정 + 코드 근거 + 모의 실행 화면 확인). **CRITICAL 3대 결론**: ① 참여 동선 부재(의견 제출 CTA 없음) ② D-day/마감 기한 부재 ③ 전문용어 무설명 + "증거 수집 플랫폼" 프레이밍. 문제점 P1~P16을 근거 라인과 함께 기록하고 우선순위별 개선 제안(P0~P3) 정리. 2차 패스에서 의미 검색/웹훅/토론 화면 실탐색 + WCAG 대비율 실측(라이트 3건·다크 1건 AA 미충족) 반영.

### `16-notion-admin-notices/` — Notion 관리자 공지 게시판

- **plan.md**: Notion 데이터베이스 필드 계약(`제목`/`공개 여부`/`상태`/`노출 순서`/`내용`), `GET /api/announcements` 응답/설정(`NOTION_API_KEY`, `NOTION_DATABASE_ID`, `NOTION_API_URL`, `NOTION_TIMEOUT`, `NOTION_CACHE_TTL_MS`, `NOTION_MIN_REQUEST_INTERVAL_MS`) 계약, 60초(기본) 캐시·스냅샷 서빙·503 실패 계약, Notion 레이트리밋 방어(single-flight·340ms 페이싱·429 Retry-After 백오프, 스텁 실측 증거), `긴급` 체크박스 → 사이트 전체 긴급 배너(헤더 하단) 계약, 프론트 메인 최상단 고정 공지 배선, CRUD는 Notion 전용(  단일 GET 라우트 스펙으로 방어) 기록 + 검증 증거.

### `17-ssr-payload-minimization/` — SSR 최소 페이로드 감사·리팩터링

- [Detail SSR optimization and proof](17-ssr-payload-minimization/detail-ssr-optimization-20261201.md): first-open history, consumed-field SSR view, shared ICU formatters, 6,000-request native-workerd A/B, preserved primary HTML/SEO, 141 browser regressions and verified separate-copy rollback. Uncommitted; not deployed.

- [Detail SSR and SEO analysis, 2026-12-01](17-ssr-payload-minimization/detail-ssr-seo-analysis-20261201.md): payload versus CPU evidence, backend conditional HTML/hash paths, history and diagnostic deferral, essential initial text and crawlable links. Analysis only; application unchanged.

- **ssr-minimal-payload-audit.md**: 15개 서버 로더 전수에 대한 "로드된 키 ↔ 실제 사용 필드" 비교대조 표와 카드 뷰(`NoticeCard`/`DiscussionThreadCard`/`NoticeChangeCard`/`AdminNoticeCard`) 트림 기록. `lib/server/ssr-cards.ts` 매퍼가 필드 목록의 단일 소유처, `/api/announcements/top` 응답을 `id`·`title` 캡-1 뷰로 축소, 홈 stats 4,318→128B·변경목록 6,142→2,018B 실측치. **CRITICAL**: 템플릿 grep이 컴포넌트 헬퍼 함수의 필드 접근을 놓침(`isSourceDeleted`→`lifecycleStatus`), 로컬 `data:` 어노테이션 동기화 규칙, 홈/상태 각각 별도 stats 슬라이스 원칙 + 검증 증거(백엔드 885, e2e 255/0).

### `18-node-build-stale-artifact/` — 프로덕션 `node build/index.js` 누락 원인 분석

- **bug-investigation-findings.md**: dev에선 정상·프로덕션에선 대량 누락(``/discussions`` 404 등)의 두 가지 원인 — ① **CRITICAL** 2026-08-15 어답터 전환(43471c6, adapter-node → adapter-cloudflare) 후 `npm run build`가 `.svelte-kit/cloudflare`만 갱신해 `build/`가 8월 14일 아티팩트로 얼어버림(Dockerfile `COPY /app/build`도 함께 깨짐), ② `$env/dynamic/public`(`PUBLIC_*`)이 adapter-node에선 `process.env` 런타임 전용이라 `.env`를 안 읽으면 디스코드 섹션·시맨틱 검색 게이트가 사라짐. 패치: `SVELTE_ADAPTER=node` 듀얼 어답터 + `build:node`/`start:node`(`--env-file-if-exists`) 스크립트 + Dockerfile `ENV`·CMD 수정. **검증**: 10개 라우트 전부 200, 홈 텍스트 prod==dev 1,427자 0 word diff, lint/check 통과. 함정: 순수 `npm run build`는 여전히 cloudflare 출력(=build/ 미갱신), dev/prod HTML 바이트 비교 금지(dev는 CSS 116KB 인라인), `/api/announcements/top` 배포 순서(백엔드 먼저).

### `19-change-notification-exclusion/` — 백필 이벤트 알림 제외 계획

- [Outbound delivery journal](19-change-notification-exclusion/delivery-journal.md): internal recorder, private storage readiness and code-review evidence.
- [Backend journal release](19-change-notification-exclusion/backend-journal-release.md): backend-only rollout, unchanged FE pointer, runtime configuration and deployment verification.

- [Read-only shadow observation](19-change-notification-exclusion/shadow-observation.md): isolated live-DB observer, atomic cursor/context evidence, separate whole-event/digest-projection review cohorts and parity-checked evidence-preserving upgrades.

- [전체 필드 설계·운영 분석](19-change-notification-exclusion/importance-filter-roadmap.md): 16개 추적 필드의 의미 판정 설계와 운영 DB 분석, 독립 프로토타입의 검증 기록.
- [로컬 DB 전량 검증](19-change-notification-exclusion/local-history-refinement.md): 55,362개 이벤트의 고정 입력 비교, 위원회 표기 정규화와 정보 손실 방지 검증.
- [전송 경로 연결·검증](19-change-notification-exclusion/delivery-integration.md): 정책 v3의 실제 코드 연결, 57개 mock 자료·78개 전송 시나리오, 종료 drain 및 롤백 검증. 운영 배포 없음.
- [무작위 표본 직접 진단·개선](19-change-notification-exclusion/manual-sample-audit.md): 517개 독립 표본 검토, 두 차례 표기 필터 개선(v4), 228건 추가 억제와 298건 혼합 이벤트 보존 검증.
- [문장부호 전수 검사·필터 보강](19-change-notification-exclusion/punctuation-corpus-audit.md): 23,493개 법률안·전체 이력의 깨짐 패턴 조사, 정책 v5의 제한적 대응과 추가 46건 억제 검증.
- [필터 인지복잡도 리팩터링](19-change-notification-exclusion/cognitive-refactor.md): 실측 72/70/24→6/4/1, private helper 분리와 전체 DB 판정 동등성·회귀 검증.

- **plan.md**: diffchain 변경 이벤트 8개 소스에 대한 **알림 제외 후보 분류와 제외 로직 설계의 단일 소유처**. 측정 기반 근거(`lawcast.db` 이벤트 분포: isDoneSync 19,424 / updateNsmHtmlAndDetail 203 / upsert isDone 플립 0건), Tier A 제외 대상(`archive:updateNsmHtmlAndDetail`, `archive:likmsProposalReason` — 백필 파이프라인 + 재시도 경로의 이중 알림 증거), Tier B 보류(isDoneSync 마감 알림 전채널 ⇒ 전면 제외 금지, 2026-08-10 하루 17,224건 폭주 ⇒ 런 단위 가드), **CRITICAL**: 제외는 `dispatchChangeNotification` 게이트에서만 — 이벤트 append/요약 재생성/체인 감사엔 절대 손대지 않는다.

### `20-semantic-query-quality-eval/` — 의미 검색 쿼리 품질 평가

- **query-quality-evaluation.md**: `semantic-search/` 엔진 구조와 `backend/lawcast.db` `notice_archives` 학습 코퍼스 실측(97,057 청크 / 21,044 공고 / 21,177 행 / 878 source_deleted / 4,210 고유 법안명) 및 24개 후보 질의(구어체·동의어·약칭·개념·모호) 실측 평가. **CRITICAL**: ① 절대 코사인 임계값(0.25/0.45)이 실제 한국어 법률 질의를 전혀 분리하지 못함(무관 쌍 100%가 0.45 초과, 관련 rank1 최소 0.698) — `14-relevance-tier-search`의 계층 설계 캘리브레이션 재검토 필요 ② 정답 법안명 질의 top1 0.560 → 어휘(주제어 중첩) 재랭크만으로 0.915(+0.355) ③ 색인에 `source_deleted` 878건 포함 ④ 동일 법안명 개정안이 평균 5건이라 공고 단위 정답은 본질적 모호. 개선 방향 8종을 실측 근거와 함께 기록. §7은 2026-10-10 증분 갱신(133건 추가·311청크·55초·기존 97,057벡터 바이트 동일 = 순수 append) 전후 재측정으로, **기존 콘텐츠 지표는 전부 불변**(24쿼리 1.00/0.92, 캘리브레이션 0.910, 임계값 0.45 미분리 재확인)이고 **신규 133건만 0→80/133 도달**(법안명 top1 0.65)했음을 기록 — 즉 병목은 신선도가 아니라 순위(동일 법안명 경합)임을 입증. §8은 한국 언론 2026-09/10 의제(국정감사 이슈·10/1 본회의 통과 법안·플랫폼 공정화법 등)에서 37개 질의를 추가 검증 — **61개 질의 종합 semantic hit@1 0.918 / hit@5 0.984 vs FTS 0.754 / 0.820**, 그리고 동일 법안의 표현별 순위 표로 **음절 약어(중처법 MISS, 산안법 MISS, 전상법 154)가 체계적으로 실패**하고 정식명·띄어쓰기 변형만 rank 1이 됨을 정량 입증(별칭 사전 근거). §9는 그 수정을 실제 구현 — `lawcast_semantic/aliases.py`(질의 약어→정식 법안명, 인덱스 무변경) + `search.py` 1줄 배선 + `test_aliases.py` 15개. 실측: 별칭 22개 중 단독 12·문장 8개가 rank1로 새로 도달, **회귀 0**, 05_evaluate 무회귀(동일 수치), ruff clean + pytest 157/18 passed. 규칙 적용으로 `스토킹처벌법` 항목은 1→2 악화가 측정되어 제거함. §10은 사이드카 응답 전 임계값 미달 결과 제외 옵션(`LAWCAST_SEMANTIC_MIN_SIMILARITY`)의 품질 비용 분석 — **측정상 제외되는 결과가 0건**(top-15 375청크 중 0.25 미만 0건, 상위 400위까지도 0건, 최저 0.365)이라 비용이 정확히 0이고, 반대로 **어떤 절대 임계값으로도 노이즈와 유효한 모호 질의를 분리할 수 없음**(노이즈 최고점 `오늘 점심 메뉴` 0.536 > 유효 `그거 어떻게 되나요` 0.480·`환경 보호` 0.546)을 입증. 0.50 초과부터 실비용 발생(0.55에서 라벨 2/40·자연 2/20 공백, 백엔드 평균 4.53건·5/40이 k 미만), `MIN_SIMILARITY = CLEAR_SIMILARITY`면 약한 계층이 구조적으로 공백이 되어 프런트 reveal 버튼이 영영 뜨지 않음. 권고: 기본값 유지, 노이즈 필터로 올리지 말 것(대안은 §5-1 어휘 재랭크).

### `21-indexing-boilerplate-stripping/` — 인덱스 구축 보일러플레이트 제거

- **chunk-text-normalization.md**: 인덱스 구축 시 섹션 라벨(`제안이유`/`주요내용`/`제안이유 및 주요내용`)과 열거자(`가.`~`타.`, `1)`, `①`, `ㅇ`)를 임베딩 입력에서 제거한 작업 기록. **핵심 사실**: 코퍼스는 라벨을 독립 줄이 아니라 본문 첫 문단에 **붙여** 쓴다(`제안이유 및 주요내용 현행법은 ...`)는 쪽이 훨씬 흔하고, 예전 규칙은 줄 전체만 라벨로 인정해 이 라벨이 그대로 임베딩에 남았다(라벨 포함 청크 813/14,672). 실측(3,000 공고): 청크 −0.93%, 문자 −0.99%, 토큰 −1.04%, 라벨 포함 청크 1,059→66, 열거자로 시작하는 청크 1,921→10 — **절감은 약 1%이고 진짜 가치는 질의 품질**(코퍼스 최다 줄머리 토큰이 모든 청크를 서로 닮게 만들던 문제). **오탐 함정 2종**(테스트로 고정): ① 라벨 뒤에 공백/줄끝이 와야 함(`주요 내용은 ...`·`계약의 주요 내용` 보호) ② 문단 첫 라벨은 본문일 수 있으므로 손대지 않음(`가. 주요 내용 첫 번째 항목임.`) — 그래서 열거자 접두 헤더는 아예 인정하지 않음. `normalize_text`는 질의 경로 공유라 **변환을 넣지 않는다**(질의에 적용하면 사용자가 입력한 텍스트 삭제). **선행 버그 발견(세션 22에서 수정)**: `CHUNK_MIN_CHARS`(40) 꼬리 조각 필터가 실제 내용을 버림 — 이 세션이 보고한 **2,197건(73%)은 하니스 매칭이 느슨해 3배 부풀려진 값**(정정: 737건/24.6%, 전량 코퍼스 3,795건/19.6%). 배포 비용: 증분 재임베딩 20,178/96,565청크(20.9%, 약 31분), 전체 재구축은 약 2.5시간.

### `22-chunk-floor-content-loss/` — 청크 하한 필터의 내용 손실 수정

- **chunk-floor-content-loss.md**: `chunk_notice`의 `if len(text) < min_chars and chunks: continue` 필터가 **팩커가 이미 만든 텍스트를 삭제**해 인덱스에서 사라지게 하던 버그의 수정 기록. **메커니즘**: 하한 미만 청크는 항상 "끼어들 자리가 없던 잔여물"이고, 주 원인은 `_paragraph_units`가 문장부호 없는 장문(200~240자)을 예산 크기로 강제 분할한 **뒤의 꼬리 조각**(예: 공고 2221824 유닛 `[138,167,173,18]`의 18자). 캐리는 이전 청크의 마지막 유닛 단독이 `CHUNK_OVERLAP_CHARS`(50)를 넘으면 비므로, 그 조각은 뒤 청크에도 남지 않아 **완전히 검색 불가**가 됐다. **수정**: `_pack_units`가 하한 미만 청크를 앞 청크에 **병합**(캐리 중복분은 제외한 신규 유닛만)하고 `chunk_notice`는 필터를 제거. **실측(전량 코퍼스 19,396공고)**: 내용 손실 3,795건/4,434유닛 → **0**, 청크 93,701 → 93,782(+0.09%), 문자 +0.66%, 재임베딩 필요 5.54%(5,109 텍스트 변경 + 81 신규). **핵심 설계 이득**: 드롭과 병합 모두 청크 하나를 제거하므로 **청크 id·index가 불변** → 증분 갱신 비용이 바뀐 텍스트뿐. **예산 초과**는 병합에서만 최대 `CHUNK_MIN_CHARS`(40)자로, 최장 임베딩 입력 240자 = 최대 158토큰, `KURE-v1` 윈도우 8192에서 `truncated_count=0` 검증(단, 128토큰 모델로 교체 시 상위 5% 절단 위험). **대안 검토·기각**: 꼬리 조각을 앞 청크 문맥(~170자)으로 패딩해 별도 청크로 유지(+872 벡터/3,000공고, 중복 내용 경쟁), 마지막 두 청크 재분배(중간 단어 절단 패스 추가, 얻는 것 없음). **회귀 가드**: `tests/test_chunk_coverage.py` + 커밋된 실제 공고 픽스처 `tests/fixtures/notices-chunk-coverage.jsonl`(11건: 손실 공고 5건 직접 검증분·최단 `).`/최장 39자 조각·중간 손실·섹션 통째 손실·무영향 대조군 3건)가 문단 텍스트가 인덱스에서 사라지지 않음을 검증합니다. 오라클은 원문에서 재유도(공백 무시)하므로 패킹 변경이 스스로 만족시킬 수 없고, 2,000공고 전수 스윕은 `lawcast.db`가 있는 호스트에서만 실행됩니다(CI엔 DB가 없음). **fault-injection 3세계 매트릭스**(`_workspace/verify_coverage_guard_catches_drop.py`)로 각 단정이 자기 실패 모드에 반응함을 증명: drop 세계 coverage **19/38 실패**·corpus **실패**, 미병합 세계는 coverage 통과·**merge 속성 실패**, 병합 세계는 전부 통과. **검색 계층 가드** (`test_chunk_coverage_retrieval.py`): 청크 집합이 아니라 **질의로 도달되는지**를 단정 — 조항이 속한 문장으로 `/search` 기본 창(k=5)을 조회해 그 조항을 담은 청크가 **조항의 공고** 안에서 창에 들어오고 첫 공고가 그 공고임을 요구. 실측(해싱 n-gram 스텁): 출시 **11/11·11/11**, 병합 이전 **8/11·0/11**. faiss 검색을 먼저 하고 torch를 나중에 로드하면 libomp 이중 초기화로 abort하므로 랭킹은 서브프로세스 프로브(`tests/retrieval_probe.py`)에서만 돌리고, 병합 이전 규칙 복원은 `sitecustomize` shim으로 주입해 **11/11 케이스가 실패**함을 증명했습니다(훅 없는 주입). **검증**: ruff clean, pytest **242 passed, 0 skipped**(+4 청킹, +51 내용 보존 가드, +14 검색 가드 — 실모델 레이어와 사이드카 동시성 테스트가 라이브 아티팩트 재구축 후 최초로 skip 없이 실행), 하니스 `_workspace/chunk_floor_coverage.py`. 배포: 증분 계획 `to_embed 24,816 / reused 71,830 / dropped 825`→ **2026-10-10 apply 완료**(fingerprint `2c3e03179db0`, 백업 `artifacts/backup-pre-session22-apply/`, 사후 plan `to_embed 0`). 실모델 조항 recall@1 **10/11**(1건은 병행 법안군과 동일한 회계 보일러플레이트 문장이라 8위 → 실모델 레이어는 첫 페이지 내 노출(`SURFACE_BOUND=10`)을 단정, 근거·수치는 메모리 22 §7), 평가셋 회귀 없음(holdout 상위 1쿼리만 1→2위 스왑, `05_evaluate.py` 대조 실측). 커밋·버전 범프·프로덕션 배포는 미실시.

### `24-ai-summary-chunking/` — AI 요약(aiSummary) 청킹 포함 + 검색 품질 A/B

- **ai-summary-chunking-measurement.md**: `plan.md`의 "include `aiSummary` in chunks" 항목을 실제 시행한 구현·실측 기록. `notice_archive_snapshot_states.ai_summary`(21,177공고 중 21,071건, 평균 71자)를 `LEFT JOIN`으로 읽어 **`AI 요약` 섹션**으로 인덱싱(96,646 → 117,718청크, 본문 96,646행 바이트 단위 전량 재사용 = 순수 추가). **CRITICAL 회귀·수정**: 첫 구현이 빈 `proposal_reason` 405건의 제목-only 폴백 청크를 요약으로 *대체*해 title 부류 지표가 오르는 것처럼 보였으나(실은 청크 제거 부작용) 그 405건이 정확 제목 매칭 능력을 잃음(name_bench added coverage 80/133 → 48/133) → 제목 청크를 **유지한 채** 요약을 덧붙이는 additive 방식으로 수정(회귀 0). **실측**: 요약 어휘 질의 300건 miss **33.7% → 0%**(hit@1 0.407 → 0.990, self-match 천장값), 자연 시민 질의 61건·라벨 평가셋 40건·정답 법안명 벤치마크(n=200)는 **불변~소폭 개선**(무회귀), 비용은 요약 벡터끼리의 경쟁(dilution, 자기 요약 마스킹 시 hit@1 −0.10)이며 200청크 창의 공고 커버리지는 −1.2%로 무시 가능.

### `25-chunking-capability-gate/` — 청킹/파생 필드 능력 회귀 게이트

- **capability-regression-gate.md**: 세션 24의 405건 title-chunk 회귀를 **사람이 발견하는 대신 테스트가 자동으로 잡게** 만든 게이트 기록. `lawcast_semantic/capabilities.py`가 공고별 능력(`indexed`, `title_text`, `section:<라벨>`, `derived:<필드>`)을 원문에서 재유도하고, `derived_field_diff`가 파생 필드를 뺀 baseline과 넣은 후보를 비교해 잃은 능력이 있으면 실패합니다. `DERIVED_NOTICE_FIELDS` 미등록 새 레코드 필드는 스키마 검사에서 실패하므로 새 파생 필드가 게이트를 우회할 수 없습니다. 실측: 구현을 스왑으로 되돌리면 **구조 계층 5건 + 검색 계층 8건 실패**(빈 `proposalReason` 405건 보고), 되돌리지 않으면 25 passed. **함정 1건 수정**: `section:<라벨>`을 원문에서만 유도하면 어떤 규칙에도 반응하지 않는 공허한 능력이 되므로, 라벨은 원문에서·carrier는 청크 집합에서 판정하도록 고쳤습니다(라이브 0/24 위반 vs 라벨 `body` 전환 8/24·라벨 제거 12/24).
- 아티팩트 리포트 `scripts/07_capability_report.py`: 서빙 중인 인덱스의 능력별 공고 수를 한 줄로 찍고, 저장한 기준선과 **공고 단위로** 대조해 손실 시 exit 1 합니다(카운트 델타로는 0으로 보이는 스왑도 잡힘). 모델·FAISS 없이 전량 4.4초. 롤백 세트 대조 실측에서 `derived:ai_summary 21071 → 0`(메모리 24 §8.1 사고)과 요약이 법안명을 담은 3건에 의한 `title_text 545 → 542`를 보고했고, 같은 읽기에서 `chunks.jsonl` ↔ `id_map.json` 행/지문 불일치도 `MISMATCH`로 잡습니다.

### `26-ai-summary-final-verification/` — AI 요약 인덱싱 최종 검증 + 프로덕션 레디니스

- **readiness-verification.md**: 세션 24/25의 요약 인덱싱을 현재 호스트에서 다시 측정한 최종 검증. ① 초기 구축: `01 --db`가 **21,072요약청크를 포함한 117,718청크**를 만들고 라이브 `artifacts/chunks.jsonl`과 `cmp` **바이트 동일**. ② 증분: 라이브 plan **멱등**(`to_embed 0 / reused 117,718 / has_changes false`), 요약 없는 세트 plan은 요약 행 **순수 추가**(`to_embed 21,072 / dropped 0`). ③ 성능 A/B 재현: 요약 어휘 질의 miss **33.7% → 0.0%**, 자연 질의 61건 불변, dilution −0.093. ④ HTTP 경로 실측(`/health` 117,718·gist 질의 top5 전부 `[AI 요약]`·경계 400/422). ⑤ **릴리스 코드 위험 재검증**: v2.4.0 시야 + 라이브 아티팩트 → `dropped 21,072 / shrink_refused false` = 요약 벡터 자동 삭제. **BLOCKER 2건**: 요약 기능이 **미커밋**(HEAD=v2.4.0에 `SUMMARY_SECTION`/`ai_summary` 0건)이라 지금 이미지를 빌드하면 §⑤ 사고가 자동 발생하며, 같은 워킹트리에 다른 스레드의 미커밋 요청 경계 작업이 섞여 있어 PR 분리 조율이 필요. Docker 데몬 미실행으로 컨테이너 배포 검증은 불가(로컬 프로세스 HTTP 검증만).

### `27-capability-guard-backfill-break-glass/` — 능력 게이트 LOST의 데이터 백필 규명 + 브레이크글라스 배포

- **capability-guard-break-glass.md**: semantic-search v2.5.0(`da6c0be`) 릴리스를 필수 능력 게이트가 `title_text` 8건 LOST로 블록한 사건의 규명·해결 기록. 원인은 **코드 회귀가 아니라 데이터 백필**: 제안이유가 비어 있던 8건 공지가 likms/PAL 백필로 채워지면서 제목 전용 폴백 청크가 실제 본문 섹션 청크로 대체되어, 제목 원문이 청크 텍스트에서 사라짐(제목은 여전히 임베딩 컨텍스트로만 존재). v2.4.0(서빙 중)·v2.5.0 청커를 동일 레코드로 A/B하여 **두 버전 모두 동일 8건을 손실**함을 증명했으므로 롤백으로 예방 불가. 반대편으로 146건이 title_text을 순증. `allow_capability_loss=true`로 재실행(run 38184195199)했고, 이전 업데이트 틱이 인덱스를 이미 갱신해 재비교는 `OK — no capability class lost`로 통과, `/health`에 `maxK:200` 노출 확인(백엔드 v1.11.0 cap 협상과 연결). 교훈: **게이트 LOST를 보면 코드 타임라인보다 데이터 타임라인을 먼저 대조**하라.

### `23-embedding-device-autodetect/` — 임베딩 하드웨어 자동 탐지

- **plan.md**: 임베딩 모델의 실행 디바이스를 `LAWCAST_SEMANTIC_DEVICE` 기본값 `auto`로 바꿔 CPU보다 우수한 하드웨어를 자동 탐지·사용하게 한 구현 기록. **핵심 설계**: `config.DEVICE`는 요청값(경량 유지·torch 지연 임포트), 탐지·핀 해석은 `lawcast_semantic/device.py` 단일 소유(cuda > mps > xpu > cpu, 각 가용성 검사 격리 → 불량 드라이버는 다음 후보로 강등), `KoreanEmbedder`는 **프로브 인코딩(형상+유한값) 통과 못 하면 경고 후 cpu 재로드**. 핀(`cpu` 등)은 탐지 없이 그대로 존중. **디바이스는 아티팩트를 무효화하지 않음**(cpu/mps 벡터 cosine 1.000000·max delta 0 실측). 관측: stage 2 `device` 줄 + `/health.device`(모델 단계에서 기록 → 아티팩트 로드 실패 시에도 남음, `mark_ready`에 두면 지워지는 함정). 실측(Apple Silicon, torch 2.14): 단일 질의 96.8→32.5ms(2.98x), 배치 14.4→29.6 chunks/s(2.06x), 모델 로드 +3s. 검증: ruff clean, pytest **267 passed** + 사전 존재 실패 1(`artifacts/faiss.index` 소실 → `embeddings.npz`/`id_map.json`도 없음, 이 세션 테스트 이전 상태)·skip 1(동일 원인), stage 2 CLI·uvicorn `/health` 라이브 실측. 운영 컨테이너는 CPU 전용 휠이라 `auto`→`cpu`로 행동 불변.

### `44-semantic-search-latency-optimization/` — 시맨틱 검색 지연 최적화

- **notes.md**: 스레드 튜닝·RERANK_TOP_K 축소·ONNX 동적 INT8 양자화 A/B 측정 기록(선행 세션).

### `45-model-ab-koe5-bgem3ko/` — KURE-v1 대비 KoE5·BGE-m3-ko 추가 A/B 실측

- **notes.md**: 공유 12k 서브셋 4후보 비교 후 전체 119k 코퍼스 3자(live KURE-v1 vs BGE-m3-ko vs KoE5-prefix) 승격 검증을 한 실측 기록. 최종: holdout MRR BGE 0.232(+0.085, top-1 3건 추가) > KoE5-prefix 0.206 > KURE 0.147, main은 KURE 0.535 vs BGE/KoE5 0.522(노이즈), 지연 동률(~36ms) → **BGE-m3-ko 승격 후보, KoE5 탈락**. 원본 `semantic-search/_workspace/ab_results_full.json`.

## 에이전트 메모리 기록 규칙

1. **파일명**: `영문-하이픈-이름.md` (예: `pagination-implementation-plan.md`)
2. **제목**: `# 주제` (Markdown H1)
3. **구조**: 섹션별 H2/H3 사용, 코드 블록으로 관련 파일 경로/함수명 명시
4. **언어**: 기술 문서는 영문 우선, 사용자 대상 설명은 한국어 허용
5. **파일 경로 표기**: 상대 경로 사용 (예: `backend/src/modules/...`)
6. **중요도 표기**: `**CRITICAL**`, `**URGENT**`, `**HIGH**` 등 볼드로 강조

## 새로 메모리를 추가할 때

### 언제 메모리를 만드는가

| 상황                                           | 저장 위치                        | 예시                                   |
| ---------------------------------------------- | -------------------------------- | -------------------------------------- |
| 프로덕션 버그 또는 원인 분석 완료              | 보안/버그 폴더 또는 새 세션 폴더 | `bug-investigation-findings.md`        |
| 보안/성능 감사 완료                            | 보안/버그 폴더 또는 새 세션 폴더 | `security-audit-unbounded-requests.md` |
| 새 기능 구현 계획 수립 완료                    | 새 세션 폴더                     | `plan.md`                              |
| 프로젝트 아키텍처 탐색 완료                    | 새 세션 폴더                     | `lawcast-backend-exploration.md`       |
| 모든 에이전트가 알아야 할 전범위 주의사항 발견 | `repo/`                          | `backend-testing-notes.md`             |

**메모리를 만들지 않는 경우:**

- 소스 파일 내 주석이나 TODO로 충분할 때
- 단순 오타나 포맷 수정일 때
- 기존 메모리에 이미 동일 내용이 있을 때 (기존 파일 업데이트)

### 폴더 네이밍 규칙

세션 폴더 형식: `{NN}-{descriptive-english-name}/`

- **`NN`**: 두 자리 영문 숫자 (예: `01`, `02`, `03`)
- **`descriptive-english-name`**: 소문자 하이픈 구분 주제명
- 최대 ~5단어; 구체적이고 간결하게

**예시:**
| Good | Bad |
|-----------|------------|
| `01-project-exploration-and-discussion-plan/` | `notes/` |
| `02-security-bugs-and-pagination/` | `temp/` |
| `03-quote-notification-plan/` | `copilot-session-2026-09-14/` |
| `04-api-rate-limiting/` | `backend/` (실제 백엔드 디렉토리와 혼동) |

**`repo/` 폴더**: 모든 에이전트가 참고할 전범위 노트 전용. 번호 매긴 하위 폴더를 만들지 않음.

### 파일 네이밍

- 형식: `영문-하이픈-이름.md` (예: `pagination-implementation-plan.md`)
- 파일당 하나의 주제; 500줄 이상이면 분리
- 세션 폴더에 저장 (번호-영문-설명/)
- 전범위 노트는 `repo/` 에 저장

### 필수 업데이트

**반드시 이 README.md의 목차를 업데이트하세요.** 새 폴더를 만들었으면 해당 폴더 설명도 추가합니다.

## 47 — Cloudflare Page Cache Review (2026-10-18)

- [Cache review and production validation](47-cloudflare-page-cache/cache-review-and-validation.md): frontend/backend request relationships, scoped 120-second public page cache, migration from response rules to status-code TTL in a regular Cache Rule, browser-cache correction, cookie/Authorization privacy bypass hardening, KIX measurements, exclusions, and TTL expiry verification.

## 48 — GTM Consent Diagnostics (2026-10-18)

- [GTM warning diagnosis](48-gtm-consent-diagnostics/diagnosis.md): advertising `ad_user_data` zero-percent warning distinguished from healthy analytics consent, recent GTM commits, published version 5, and real Tag Assistant page-view/SPA verification.

## 49 — Node2Shell Runtime Hardening (2026-10-24)

- [Exposure and remediation](49-node2shell-runtime-hardening/findings.md): CVE-2026-111497 request/response decoder reachability, patched Docker/Node/CI versions, strict npm engine requirements, safe HTTP probes, local verification, and outstanding production runtime checks.

## 50 — PWA Installation (2026-10-28)

- [Architecture and implementation](50-pwa-installation/architecture-and-implementation.md): project structure, shared push/PWA worker, existing brand assets, browser-gated native install prompt, seven-day cooldown, bounded offline fallback and isolated production Playwright suite.

## 51 — Open Signal Brand (2026-10-28)

- [Implementation and release](51-open-signal-brand/implementation-and-release.md): preserved Pretendard wordmark, versioned brand asset URLs for Chrome icon updates, shared SVG symbol geometry, first-load intro and subtitle, reduced-motion behavior, and PWA/push/cache validation.

## 52 — Pages Production Actions (2026-10-28)

- [Migration and verification](52-pages-production-actions/migration.md): native disabled previews still create skipped records; main-only GitHub Actions replacement, encrypted binding preservation, credential scope, cutover order and real push verification.

## 53 — Frontend Web Vitals (2026-10-28)

- [Audit and regression guards](53-frontend-web-vitals/audit-and-regressions.md): production Lighthouse baselines, bundled font declarations, explicit Discord widget loading, deferred-panel theme contrast, accessible labels/landmarks/headings, keyboard-scrollable tables, NProgress semantics, isolated Playwright and repeatable Lighthouse checks, external Cloudflare deductions and lab/field distinctions.

## 54 — Cloudflare Script Timing (2026-10-28)

- [Production verification](54-cloudflare-script-timing/verification.md): hostname-scoped Rocket Loader exception, saved API configuration and rollback, paired production Lighthouse measurements, real desktop/mobile smoke checks, and partial-remediation verdict with unchanged bot-defense/RUM warnings.

## 55 — LCP Outlier Diagnostics (2026-10-28)

- [Production investigation](55-lcp-outlier-diagnostics/investigation.md): 24 new cold Lighthouse runs, single-feature browser isolation, application Paint versus presentation and Cloudflare response timing, simulated versus actual-throttled LCP, preserved outliers and audit/Playwright regression guards.

## 56 — Local Stats Bottlenecks (2026-10-28)

- [Local patch and verification](56-local-stats-bottlenecks/verification.md): shared stats/list snapshot, coalesced cold loads and invalidation races, independent bounded Ollama health checks with unchanged generation timeout, 1254 backend tests, isolated Redis/HTTP comparisons and digest-timer teardown with verified Jest process exit, followed by the explicitly authorized backend 1.19.4 release.


## 57 — Postdeployment SSR Web Vitals (2026-10-28)

- [End-to-end verification](57-postdeploy-ssr-vitals/verification.md): 36 production Lighthouse navigations, six forced HTML-cache-miss/dynamic SSR controls, 14 Playwright checks, and origin/API-path measurements. Browser budgets passed, but transient external API delays and origin event-loop stalls prevent an all-bottlenecks-resolved verdict.


## 58 — API Tail and SQLite Queue (2026-10-28)

- [Same-request attribution and local fix](58-api-tail-db-queue/verification.md): 48 external requests matched to passive origin timestamps; a 4.96-second request spent 4.69 seconds in the origin, with additional 15-second timeouts. Retry-candidate SQL repeatedly searched global details, delaying the shared SQLite connection. Equivalent notice-scoped EXISTS queries and real-schema regression checks fix the local reproduction, followed by the owner-authorized backend 1.19.5 release and [postdeployment verification](58-api-tail-db-queue/release-verification.md): the query improved, but API tails remain during pending sync.


## 59 — Frontend API and SQLite Audit (2026-10-28)

- [Local audit and verification](59-frontend-api-sqlite-audit/verification.md): SSR endpoint dependency tracing, lightweight home stats, health-free detail flags, targeted status invalidation, coalesced aggregate reads, metadata trigger protection and fairer SQLite write batches. Includes immutable-snapshot regressions, isolated browser checks and reproducible local-copy measurements. The initial audit was local only; the owner subsequently authorized [release and production comparison](59-frontend-api-sqlite-audit/release-verification.md), which confirms deployment but retains origin tails and status Lighthouse failures.


## 60 — Search and Prompt UX (2026-10-28)

- [Release verification](60-search-prompt-ux/release-verification.md): aligned PWA/consent prompts, shared theme-aware Open Signal search loading, touch-keyboard focus handling, 83 local browser checks, and frontend 1.25.5 release evidence.

## 61 — Production PWA Launch (2026-10-29)

- [Slow-network verification](61-pwa-live-launch/verification.md): real production worker/cache testing in Chrome on port 9222; cached entry paints within 0.1 seconds, but two runs with HTTP asset cache bypassed freeze the retained loader for approximately 11.3 seconds after home navigation commits. Includes sanitized measurements and sampled frames; native OS standalone launch remains unverified.
- [Active-loader fix and production recheck](61-pwa-live-launch/active-loader-fix.md): frontend 1.25.7 keeps the launch document active during HTML/CSS preparation and transfers responses once through bounded worker memory. Both cold-CSS production repeats eliminate the 11.3-second freeze, with 27–29 ms from home commit to paint; includes 28 browser regressions on each local runtime.
- [Cold launch cache-miss failure](61-pwa-live-launch/active-loader-fix.md#cold-launch-cache-miss-navigation-failure-2026-10-29): reproduced Chromium `ERR_FAILED` after a worker restart with a missing launch cache entry; frontend 1.25.9 normalizes network fallback redirects. Includes release/deployment evidence, eight passing production launches and two native macOS PWA relaunches after updating the existing installation once.

## 62 — Revision History UX (2026-11-01)

- [Implementation and verification](62-revision-history-ux/implementation-and-verification.md): record-viewing/comparison UX redesign, direct comparison entry, editable dated selections, scroll/focus preservation, missing-before-value reconstruction fix, bounded text diff, accessible mobile/dark rendering and SSR history-error retry. Includes the existing 20-event window limitation and frontend 1.26.0 release evidence.

## 63 — Progressive Revision History (2026-11-01)

- [Initial history CSR trade-offs](63-progressive-revision-history/csr-tradeoffs-20261201.md): source/compiled-SSR tracing, actual three-notice serialization deltas, first-open versus eager CSR, cache-sensitive invocation amplification and deep-link/error-isolation requirements. Analysis only.

- [Implementation and verification](63-progressive-revision-history/implementation-and-verification.md): notice-scoped cursor API and incremental history loading, append-only skeleton states, request cancellation and retry, comparison across page boundaries and 125-record regressions. [Backend 1.20.0 / frontend 1.27.0 release verification](63-progressive-revision-history/release-verification.md) records backend-first deployment, CI, actual production checks and retained intermittent positioning observations.

## 65 — UI Layout Redesign (2026-11-03)

- [Responsive/accessibility fixes](65-ui-layout-redesign/responsive-accessibility-fixes.md): nine audit findings, cross-engine focus/rounding/contrast corrections, WebKit deferred-details pointer fix, immutable-build browser verification and hash-guarded rollback evidence.
- [Disclosure header affordance](65-ui-layout-redesign/disclosure-affordance.md): consistent full-row feedback and decorative chevrons on five native disclosure headers, 44px indicators, narrow/enlarged text checks and three-engine regressions.
- [Interaction consistency and initial motion](65-ui-layout-redesign/interaction-consistency.md): supersedes boxed indicators with bare chevrons, unifies nested/conditional disclosures, improves mobile action cues and links, and removes initial/breakpoint rotation through explicit user-only animation; includes 252 visual cases and 246 cross-engine regressions.

- [Logo animation and filter restoration](65-ui-layout-redesign/logo-filter-restoration.md): historical tagline sequencing restored without replacing current navigation; status labels centered with 44px targets, 12 cross-engine cases and separate-copy rollback verification.

- [Revision comparison workspace](65-ui-layout-redesign/revision-comparison-workspace.md): desktop master/detail layout, mobile pane navigation and reading-position restoration, sticky accessible actions, enlarged-text handling and final browser evidence.

- [Request failure states](65-ui-layout-redesign/request-failure-states.md): status-authoritative HTTP 429 handling, distinct transport/server feedback, bounded requests, partial discussion failures and recovery regressions.

- [CI installation caches and intentional errors](65-ui-layout-redesign/ci-install-cache.md): OS-package mirror latency, compatible download caches, 429 injection provenance and negative failure controls.

- [Frontend 1.28.0 release verification](65-ui-layout-redesign/release-verification.md): PR 184 merge, exact Pages release deployment, root pointer PR 24, fast-forward branch/install synchronization and real production interaction checks.

## 67 — Dependency Refresh (2026-11-07)

- [Dependency verification](67-dependency-refresh/verification.md): all backend/frontend Renovate PRs and npm outdated inventories, compatible updates, audit remediation and residual advisories, before/after tests and independent rollback. Includes the Satori/HarfBuzz workerd regression that Node-only image checks miss, and npm 12 direct-tarball installation behavior.

## 68 — Major Dependency Migration (2026-11-07)

- [Migration and verification](68-major-dependency-migration/verification.md): NestJS 12/TypeORM 1/Keyv 6 and SvelteKit 3/Vite 8 migrations, TypeScript 7 native/API separation, local deepmerge security patch, static HarfBuzz WASM bridges for Cloudflare, baseline E2E failure fixes, cache identity/raw-read regression, clean npm 11 installs and independent rollback evidence.

## 66 — Cross-browser CI caches (2026-11-06)

- [Implementation and verification](66-cross-browser-ci-cache/implementation-and-verification.md): shared Playwright installer, platform/version/engine-scoped package and binary caches, cache warming before matrix consumers, unconditional installation/test execution and separate frontend PR 185.

## 69 — Search Priority Bake-off (2026-11-07)

- [Evaluation](69-search-priority-bakeoff/evaluation.md): auto-mode exact identifiers, strict law names and correction suggestions; 140-query replay and real FAISS SQ8 trade-offs. FP32 remains the default.

## 70 — Production Search Shadow (2026-11-07)

- [Production evaluation](70-production-search-shadow/evaluation.md): exact identifier lookup, additive typo guidance, live FP32 capability gate, released-image BGE20 paired Docker logs, and separate backend HTTP/reranker timings.

## 71 — Zipge Gap Follow-up (2026-11-08)

- [Evaluation](71-zipge-gap-followup/evaluation.md): live state recheck, page-scoped archive enrichment with response parity, and an offline FTS fusion rejection.

## 72 — GPU Search Evaluation (2026-11-08)

- [Evaluation](72-gpu-search-evaluation/evaluation.md): page-scoped production release, retained CPU baseline, local MPS replay, and independent Garu gate ablation.

## 73 — Full Worktree Rollout (2026-11-08)

- [Evaluation](73-full-worktree-rollout/evaluation.md): full input reconciliation, public search guide checks, and a same-index evaluation of 47 Korean legal aliases.

## 74 — Search Relevance Rollback (2026-11-10)

- [Verification](74-search-relevance-rollback/verification.md): scoped rollback of request-time relevance calibration and weak recovery, with cosine-tier parity on the same FAISS generation.

## 75 — Search Sidecar gRPC (2026-11-10)

- [Migration and measurement](75-search-sidecar-grpc/verification.md): shared engine admission, gRPC deadlines, HTTP rollback, search parity, and real CPU/FAISS transport measurements.

## 76 — Query Embedding Profile (2026-11-10)

- [Verification](76-query-embedding-profile/verification.md): gRPC phase attribution, exact vector LRU, cold and widened-query controls, response parity and rollback.

## 77 — Cold Query ONNX (2026-11-10)

- [Verification](77-cold-query-onnx/verification.md): query-only FP32 ONNX backend, true-cache-miss gRPC ABBA, rank parity, and memory cost.

## 78 — Lazy Query PyTorch (2026-11-10)

- [Verification](78-lazy-query-pytorch/verification.md): offline ONNX parity bundle, document-only weight lease, lazy fallback, RSS and cold gRPC replay, and real index update readback.

## 79 — gRPC Search Timing (2026-11-10)

- [Audit and verification](79-grpc-search-timing/verification.md): native RPC outcomes, transport-aware waterfall/comparison, worker waits, trace correlation, and real browser-to-sidecar verification.

## 80 — Search Timing Hydration (2026-11-11)

- [Root causes and verification](80-search-timing-hydration/verification.md): SSR history readiness, reconciliation of pre-hydration system theme changes, and transport regression checks.

## 81 — gRPC Production Release (2026-11-11)

- [Release verification](81-grpc-production-release/verification.md): ordered three-service release, project-local operational state, and production gRPC/ONNX gates.

## Search degradation and continuation

- [Root cause and verification](82-grpc-search-degradation/verification.md): distinguish weak semantic tails from cache-only keyword continuation; preserve keyword fallback and result interaction when a separate engine health request fails.

- [Search degradation patch release](82-grpc-search-degradation/release-verification.md): ordered patch rollout, unchanged gRPC/ONNX/cache configuration, deployed-code fault probes and public browser verification.

## 83 — Idle Search Latency

- [Production diagnosis](83-idle-search-latency/diagnosis.md): engine-side multi-second outliers, actual Python worker swap and major faults, cache-hit versus uncached inference controls, hourly update memory overlap, and evidence-qualified mitigation priorities. No runtime changes.
- [Local improvement](83-idle-search-latency/local-improvement.md): bounded FlatIP scratch, early input-buffer release, real document-update memory comparison, cache-bypassing ONNX/FAISS idle upkeep, process fault diagnostics and local-only verification.
- [Release verification](83-idle-search-latency/release-verification.md): signed 3.1.1 release, mandatory CI/deployment gates, hosted-runner mirror corrections, retained rollback and paired production idle measurements.

- [Warmup logging](83-idle-search-latency/warmup-logging.md): explicit development-only routine completion logs, unchanged native upkeep and production failure warnings, regression coverage and operational verification.

## 84 — Realtime SSR Isolation

- [Release and verification](84-ssr-cache-strategy/release.md): discussion/count CSR reads, shared urgent-notice revalidation, unchanged Cloudflare cache rules, error-response storage prevention, background-refresh focus preservation and release gates.
- [Production cache observation](84-ssr-cache-strategy/production-cache-observation.md): post-release hit ratios and response timings, real cf_clearance-induced bypass, sparse cache reuse, and read-only rule improvement priorities.
- [Clearance Cookie rollout](84-ssr-cache-strategy/clearance-cookie-rollout.md): v45 public-HTML Cookie exception, unchanged TTL/private/error bypasses, platform/live regression checks and matched timing results.

## 86 — Statistics Timeout Bottlenecks

- [Implementation invariants and release gates](86-stats-timeout-bottlenecks/release.md): ID-first backfill hydration, lifecycle/cursor preservation, cooperative paging, fork-free Linux browser enumeration, bounded cron-description caching, slow-stage correlation, and independent runtime telemetry. Raw verification evidence stays local in ignored workspace storage.
- [NSM sighting write scheduling](86-stats-timeout-bottlenecks/crawl-followup-profile.md): synchronous metadata-write attribution, bounded batches with timer progress, and concurrent crawler/audit measurement requirements.

## 87 — ONNX Offline Runtime Verification

- [Local profiles and balanced comparison](87-onnx-offline-runtime/verification.md): actual unfused Attention versus fused BiasGelu, six fresh processes per arm comparing runtime optimization with serialized optimized ONNX, unchanged vectors/top-100, small session-only startup saving without overall latency/memory gain, native and official-tool ORT serialization failures, and independent bundle rollback. No production changes.

## 88 — Transformer Attention Fusion

- [Local fusion and search parity](88-transformer-attention-fusion/verification.md): stock Transformer optimizer executes all 24 Attention kernels without re-export, but six-process-per-arm CPU comparison shows no inference win and slower concurrent short-query tails; 104 real search replays preserve rankings/tiers with small FP32 differences, plus mask/shape controls, memory measurements and independent bundle rollback. Production unchanged.


## 89 — Runtime Restart Downtime (2026-11-14)

- [Incident diagnosis](89-runtime-restart-downtime/diagnosis.md): unattended libc updates, needrestart containerd/nginx transaction, Docker's nginx hard dependency, failed workload restoration, host versus monitoring downtime, recovery recreation and historical-state evidence limits. Production remained read-only.

- [Runtime restart prevention](89-runtime-restart-downtime/prevention.md): explicitly approved weak nginx dependency and scoped needrestart deferrals, metadata-only reload, unchanged 14-container state, 30 passing external checks and independent-copy rollback.

- [Live-restore activation](89-runtime-restart-downtime/live-restore.md): Linux SIGHUP-only activation, preserved user namespaces/log settings and 14 container identities, copy-only rollback and no disruptive crash test.

- [Required container reconciliation](89-runtime-restart-downtime/reconciliation.md): fixed 14-container timer, confirmed start/create recovery, dependency/data/config gates, bounded retries, maintenance contract, isolated real fault tests and copy-only rollback.

- [Deployment integration](89-runtime-restart-downtime/deployment-integration.md): project-scoped repair holds around complete deployments, timer continuity, validated inventory adoption, failure/SIGKILL isolation, actual APP_VERSION capture, Linux fault tests and production smoke.

## 90 — Hashguard Adaptive Discussions (2026-11-16)

- [Implementation and verification](90-hashguard-adaptive-discussions/implementation-and-verification.md): SDK 2.0.0 assessment-first worker/fallback flow, context/IP-bound single-use introspection, required discussion-write proofs, in-form security feedback, real local HTTP and browser regression coverage, and independent-copy rollback. Local changes only; deployment unchanged.

## 91 — Frontend Design MCP

- [MCP module structure](91-frontend-design-mcp/module-structure.md): responsibility-based source directories, stable launchers/exports, clean generated builds and packed-consumer behavior parity.

- [Button cursor affordance](91-frontend-design-mcp/button-cursor.md): full source inventory, shared enabled-pointer ownership, MCP static and browser validation, disabled/loading and offline coverage.

- [SvelteKit/CSS design-debt audit](91-frontend-design-mcp/design-debt-audit.md): all-source inventory, Tailwind v4 token and CSS apply parity, explicit active/legacy counts, semantic switch cleanup and retained validation evidence.

- [CSR loading hierarchy and verification](91-frontend-design-mcp/csr-loading-ux.md): shared initial/append history skeleton, local busy/live semantics, MCP 0.1.8 async-loading rules, 189 selected Playwright passes, 55 MCP tests and follow-up-only rollback preserving prior SSR savings. Uncommitted; not deployed.

- [Implementation and ownership](91-frontend-design-mcp/implementation.md): source-backed UI/UX patterns, semantic token/component references, AST guardrails, real MCP protocol tests, fail-closed CLI and independent demo rollback. Tooling only; frontend source and deployment are unchanged.


## 93 — Semantic UI Configuration Regression (2026-11-24)

- [Production diagnosis](93-semantic-ui-config-regression/diagnosis.md): healthy sidecar and working public semantic API, empty effective Pages feature flag, configuration-update audit trail and before/after production SSR evidence. Diagnosis only; no production changes.

- [Runtime restoration](93-semantic-ui-config-regression/restoration.md): restored verified Pages bindings, retained current origin authentication, same-SHA production redeploy and real browser/search/sitemap verification.

## 94 — Database Mirror Resource Optimization (2026-11-25)

- [Investigation and verification](94-db-mirror-resource-optimization/investigation-and-verification.md): current host/DB measurements, historical-attribution limits, consistent allowlisted streaming instead of duplicate VACUUM rewrites, full-dataset parity, local time/RSS tradeoff, overlap protection, release and controlled production observation.

## Notice consultation status

- [Implementation and verification](95-notice-consultation-status/implementation-and-verification.md): shared pre-notice/open/ended/scheduled/unknown classification, SSR transfer evidence, consistent detail opinion action, and explicit metadata-free semantic results.

- [Classification and search-filter follow-up](95-notice-consultation-status/classification-and-filter-followup.md): completion/period evidence precedes missing PAL identifiers; period metadata survives board/semantic/cache mapping; SQL-before-pagination consultation filters preserve legacy links. Local implementation and verification only.

- [Consultation SQL short-circuit optimization](95-notice-consultation-status/sql-short-circuit-optimization.md): EXPLAIN and paired corpus replay identify eager history/UDF work on completed rows; a SQL CASE guard preserves all states and skips redundant lookups.

## 97 — Backend SQL optimization

- [Audit and verification](97-backend-sql-optimization/audit-and-verification.md): complete typed SQL-call inventory, event-first latest-value joins, lifecycle-aware partial indexes, bounded quote hydration, offset-filter repair, whole-corpus parity and reversible migration proof.

- [3.2.9 release](97-backend-sql-optimization/release.md): isolated release gates, signed backend/root PRs, actual main-push deployment success, production version/health/filter checks and preserved WIP.

- [Consultation release verification](95-notice-consultation-status/release-verification-20261201.md): backend/frontend release review, CI portability repair, production deployment evidence and all root agent-memory preservation.

## 101 — reCAPTCHA v3 Migration

- [Implementation and verification](101-recaptcha-v3-migration/implementation-and-verification.md): replaces active Hashguard SDK/worker/WASM paths with fresh reCAPTCHA v3 actions and fail-closed server score/action/hostname/time validation for all four protected writes; preserves existing authorization and rate limits, documents local secret configuration, source rollback and the pending design-snapshot gate. Local changes only.

## 102 — Mobile PWA experience

- [Ordered implementation and verification](102-mobile-pwa-experience/plan.md): published compact-navigation PRs, independent history restoration, visual viewport and safe-area ownership, installed-mobile navigation and explicitly selected offline law storage. Follow-up publication remains separate from the navigation PR.

## 103 — Rate-limit investigation

- [Local rate-limit findings](103-rate-limit-investigation/findings.md): inactivity-reset counter reproduction, frontend request-frequency comparison and local test/environment-collision evidence.
- [Correction and measured traffic](103-rate-limit-investigation/implementation-and-verification.md): fixed-window admission, isolated Playwright snapshots, one-shot home examples and actual local three-tab measurements; unchanged thresholds, independent rollback and pending publication gates.

- [Publication and PR235 repair](103-rate-limit-investigation/publication-and-ci.md): signed service/MCP publication, same-threshold comparison geometry stabilization and exact-source commit gates; no merge or deployment.

## 104 — Network loading feedback

- [Implementation and verification](104-network-loading-feedback/implementation.md): full client-read inventory, shared pending/slow/offline status, local noninteractive skeletons and retained refresh content; no added API calls or publication.

## 105 — PR237 shared UI CI

- [CI repair and evidence](105-pr237-shared-ui-ci/verification.md): font-CDN readiness reproduction with installed fonts disabled, same-origin original font assets and a disjoint required template suite; CI-only publication excludes pending UI redesign work.
