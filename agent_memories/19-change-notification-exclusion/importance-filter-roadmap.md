# 법률안 저중요도 변경 알림 필터: 운영 분석과 실행 로드맵

## 1. 이번 수정의 결론

**핵심은 제안이유의 공백·줄바꿈·표제 추가/삭제만 달라진 이벤트를 알리지 않는 것이다.** 전체 중요도 점수화, AI 심사, 구독 개인화, 전송 큐 개편을 첫 릴리스에 묶지 않는다.

권고하는 최소 구조는 다음과 같다.

```text
변경 이벤트 및 상세 저장, 기존 요약 상태 처리: 그대로 유지
  → 기존 created/bootstrap/백필/suppression 게이트: 그대로 유지
  → 알림 전용 비교로 proposalReason의 표시상 변경만 제거
  → 알림에 남은 필드가 없으면 전송 제외
  → 다른 필드가 남으면 해당 필드만 표시해 기존 채널로 전송
```

즉 **필드 단위로 먼저 거르고, 이벤트 단위로 마지막에 판단한다.** 이관·종료·실제 수정이 함께 있는 이벤트 전체를 제거하지 않는다. Discord와 Web Push, 단건과 디제스트에 같은 결과를 적용한다.

이 문서는 [기존 백필 제외 계획](plan.md)의 후속 설계다. 2026-12-11 첫 로컬 분석을 운영 DB 분석으로 보완했으며, 이번 사용자 요청에 맞춰 범위를 좁혔다. 서비스 구현·배포는 수행하지 않았다.

## 2. 운영 확인 기준

### 접속과 런타임

- 조회 시각: **2026-12-11 16:40:31 JST**, `07:40:31 UTC`.
- 운영 컨테이너: `lawcast-backend`, package version **4.0.4**.
- 서버 backend checkout SHA: `bb6b2b4672d9a49f2667d7303cf30dd6231b69da`. 로컬 분석 소스 SHA와 같다.
- 실제 실행 중인 `/app/dist/utils/proposal-reason.utils.js`도 읽어 현재 공백 비교 함수를 확인했다. 전체 컨테이너와 checkout 파일의 전수 일치를 검증한 것은 아니다.
- 운영 DB: Docker `lawcast_lawcast_db` 볼륨의 `lawcast.db`.
- SQLite `mode=ro`, `query_only=ON`, busy timeout 1초, SQL progress deadline 18초를 사용했다. 필요한 이벤트·상세만 일관된 read transaction으로 읽고 즉시 종료했다. 최종 조회/집계 실행 시간은 **3.69초**다. 서버에 분석 스크립트를 저장하거나 DB를 복제하지 않았다.
- 최초 SSH 설정의 다른 주소는 timeout이었다. 실제 운영 분석은 저장소 배포 workflow의 WireGuard 대상 경로로 성공했다.

### 시간 구간과 해석

운영 전체 이벤트는 **60,494건**이며, 첫 기록은 `2026-07-08 21:35:25.379`, 최종 기록은 `2026-12-11 07:32:35.132`다. 구간은 이 최종 DB 시각에 고정했다.

- 7일: `2026-12-04 07:32:35.132` 이후.
- 30일: `2026-11-11 07:32:35.132` 이후.
- 90일: `2026-09-12 07:32:35.132` 이후.

위 세 경계는 **DB 저장 문자열 기준**이다. 접속 UTC/JST 시각과 별개로, 과거 DB 시각 전체의 시간대 규약을 이번 조사에서 재검증하지 않았다.

이벤트 건수는 실제 전달 메시지 수가 아니다. created/bootstrap/기존 복구 소스를 제외해 전송 후보를 추렸지만 과거 런의 suppression 적용 여부, 디제스트 조합, 수신자 수, 성공/실패까지 DB 이벤트만으로 복원하지 않았다. 따라서 아래 수치는 **과거 이벤트 재생 시 필터 적용 후보**이며 실제 발송·수신 건수로 표현하지 않는다.

첫 로컬 집계는 전체 55,339건, 최근 30일 3,822건이었다. 운영은 전체 60,494건, 최근 30일 4,283건으로 더 많다. 최초 로컬 수치로 운영 효과를 대신 계산하지 않는다.

## 3. 운영 DB의 동향

### 3.1 최근 7일

- 전체 이벤트: **1,134건**.
- upsert updated: **275건** = 일반 38건 + PAL 전환 237건.
- isDoneSync updated: 256건.
- created 317건, NSM 상세 백필 286건은 기존 제외 범주다.
- 제안이유의 공백/표제만 다른 이벤트: **228건**.
- 그중 **1건**은 전체 이벤트를 전송 제외할 수 있다.
- **227건**은 다른 필드가 함께 바뀌어 이벤트는 유지하되 제안이유 변경 표시를 제거할 대상이다.

### 3.2 최근 30일

- 전체 이벤트: **4,283건**.
- upsert updated: **1,219건** = 일반 135건 + PAL 전환 1,084건.
- isDoneSync updated: 1,059건.
- created 1,217건, NSM 상세 백필 788건은 기존 제외 범주다.
- 제안이유 표시상 변경 후보: **1,062건**.
- **20건**은 전체 이벤트를 전송 제외할 수 있다. 일반 변경 135건 중 **14.8%**다.
- **1,042건**은 다른 변경을 유지하면서 무의미한 제안이유 변경 표시만 제거할 대상이다.

제안이유의 세부 분류:

- 일반 변경: 공백만 8건, 표제+공백만 12건, 나머지 텍스트 차이 25건, 한쪽 값 없음/공백 83건.
- PAL 전환: 공백만 150건, 표제+공백만 892건, 나머지 텍스트 차이 22건.
- 표제가 달라진 904건 중 추가 방향은 898건, 삭제 방향은 6건이다.

### 3.3 최근 90일

- 전체 이벤트: **9,335건**.
- upsert updated: **2,708건** = 일반 835건 + PAL 전환 1,873건.
- isDoneSync updated: 2,312건.
- created 2,737건, NSM 상세 백필 1,559건, LIKMS 복구 19건은 기존 제외 범주다.
- 제안이유 표시상 변경 후보: **1,801건**, 서로 다른 법안 1,710개.
- **363건**은 이벤트 전체의 전송 제외 후보다. 일반 변경 835건 중 **43.5%**, upsert 변경 2,708건 중 **13.4%**다.
- **1,438건**은 혼합 이벤트이므로 다른 변경을 유지해야 한다.

세부적으로 일반 변경의 공백만 65건, 표제+공백만 298건이 합계 363건을 구성한다. PAL 전환에는 공백만 205건, 표제+공백만 1,233건이 있다. 표제 변경 방향은 추가 1,437건, 삭제 94건이다.

### 3.4 주별 변화와 해석

아래 ISO 주차의 수치는 조회한 90일 구간 안에 있는 이벤트만 집계했다. W50은 조사 시점까지의 부분 주간이며, 이벤트가 없는 주차는 생략했다.

- W41: upsert 변경 267건 중 표시상 제안이유 변경 51건, 전체 제외 후보 51건.
- W44: 290건 중 103건, 전체 제외 후보 0건.
- **W45: 478건 중 357건, 전체 제외 후보 221건.**
- W46: 288건 중 253건, 전체 제외 후보 71건.
- W47: 296건 중 252건, 전체 제외 후보 0건.
- W48: 318건 중 282건, 전체 제외 후보 16건.
- W49: 245건 중 220건, 전체 제외 후보 2건.
- W50: 254건 중 215건, 전체 제외 후보 1건.

**표시 차이는 계속 발생하지만, 이벤트 전체를 제외할 효과는 특정 시기에 집중됐다.** 최근에도 PAL 전환과 함께 표제·줄바꿈이 바뀌므로 혼합 이벤트의 메시지 정리는 지속적으로 유효하다. 주차별 차이가 특정 배포/작업 때문인지는 실행 로그와 대조하지 않아 인과관계를 단정하지 않는다.

## 4. 운영 사례와 반드시 남길 반례

### 전송 제외 후보

- event `59628`, notice `2222966`, `2026-11-24 16:57:01.175`: proposalReason 단일 필드 변경. `제안이유 및 주요내용` 추가와 줄바꿈→공백만 있다.
- event `60337`, `60338`, notice `2223314`, `2026-11-30`: 같은 본문의 줄바꿈/공백 배치가 약 10분 간격으로 왕복했다. 두 이벤트 모두 proposalReason 단일 변경이다. 디제스트의 짧은 묶음 시간만으로 제거하기 어려운 잡음이다.
- event `61592`, notice `2223662`, `2026-12-08`: proposalReason 내부 공백 하나 삭제다.

### 이벤트는 살리고 제안이유 표시만 제거할 후보

- event `62091`, notice `2223480`, `2026-12-11`: 제안이유는 표제 추가·줄바꿈 치환뿐이다. 그러나 `contentId`, 위원회, 회부일, 예고 기간 등이 함께 바뀌었다. 기존 이관 알림을 보존하고 제안이유를 실제 수정처럼 표시하지 않는다.

### 자동 억제하면 안 되는 반례

- event `61609`, notice `2223665`: 숫자 **2→1**. 전체 문장의 유사도와 무관하게 남긴다.
- event `61612`, notice `2223671`: `제안이유` 표제 추가 **외에** 쉼표→`및` 변경이 동반됐다. 표제가 있다는 이유로 전체 차이를 무시하지 않는다.
- event `61977`, notice `2223851`: `개정` 문자열 삭제. 현재 좁은 규칙의 범위가 아니다.
- event `62027`, notice `2223803`: 표제 추가 외에 `‧`→`？` 차이가 남았다. 출처 변환/인코딩 문제의 가능성은 있지만, 이번 필터에서 물음표나 문장부호를 전부 지워 동등 처리하지 않는다.

사례의 시간은 DB 문자열 기준이다. 이 분류는 기록된 텍스트 차이의 판정이며 원 출처의 법적 개정 사실을 독립 확인한 라벨은 아니다.

## 5. 비교 규칙: 정확히 무엇을 무시할 것인가

### 알림 비교 전용 normal form

`proposalReason`의 양쪽 값에만 다음 처리를 적용한다.

1. null/누락과 실제 문자열을 구분한다. 한쪽이 비었거나 실질 본문이 없으면 이번 규칙으로 억제하지 않는다.
2. CRLF/CR, Unicode line separator를 줄바꿈으로 통일한다.
3. 승인한 **표제 위치**의 `제안이유`, `제안이유 및 주요내용`, `주요내용`을 제거한다. 문두 표제 또는 독립된 표제 행만 인정한다. 추가·삭제·서로 다른 표제로의 교체에 대칭적으로 적용한다.
4. 공백·탭·줄바꿈·NBSP 및 지정한 zero-width 표시 문자를 제거해 비교한다. 기존 helper와 겹치는 처리는 재사용하되, 기존 체인 비교 함수의 의미를 바꾸지 않는다.
5. 숫자 토큰 열이 달라지는 공백 제거는 보호한다. 예: `1 0원`→`10원`, `1\n2`→`12`는 단순 표시 차이로 제외하지 않는다.
6. 양쪽에 비어 있지 않은 본문이 남고 비교값이 같을 때만 `presentation_only`로 판정한다.

**표제 제거는 전역 문자열 replace가 아니다.** `제안이유를 검토한다`, `제안이유 및 주요내용을 검토한다`, 본문 중 인용된 표제 문구를 지우지 않는다. 긴 표제를 먼저 해석하고, 긴 표현이 본문 문장일 때 짧은 `제안이유`로 재매칭해 잘라내지 않는 경계 조건이 필요하다. 숫자 목록, 임의 HTML, 문장부호·특수문자의 전량 삭제, NFKC에 따른 기호 변환은 초기 범위에 넣지 않는다.

운영 진단은 이 경계의 후보 규칙으로 계산했다. 숫자 토큰이 달라지는 후보는 7/30/90일 모두 **0건**이었다. 따라서 숫자 보호 조건을 추가해도 위 집계는 변하지 않는다. 진단용 Python과 실제 구현할 TypeScript의 공백/Unicode 처리 차이는 실데이터 fixture parity로 검증한다.

### 기존 비교와 분리해야 하는 이유

운영 `canonicalizeProposalReasonForComparison`은 연속 공백을 하나의 공백으로 접는다. 줄바꿈→공백은 이미 일부 무시하지만 **공백 있음↔없음**, 소스별 표제 추가/삭제까지 같게 보지는 않는다. 따라서 canon v2 이벤트에도 이런 차이가 남는다.

이 helper나 `computeDiff`의 기존 의미를 바로 바꾸면 이벤트 생성·체인 감사·head 재구성에 영향을 줄 수 있다. 이번 목표는 전송 필터이므로 **원문, 저장 diff, eventHash, canonVersion은 그대로 두고 별도 알림 normalizer를 둔다.** 제안이유가 실제로 바뀌었을 때의 기존 AI 요약 초기화도 유지한다.

## 6. 최소 구현 설계

### full detail 전달

현재 `NoticeArchiveService`의 두 append 경로는 before/after 값을 이미 알고 있지만, `dispatchChangeNotification`에는 fieldPath/changeType만 넘긴다. 두 호출에서 full detail을 전달한다. 별도 DB 조회나 최근 20개 이력 복원은 필요하지 않다.

### 필드 projection 후 이벤트 gate

작은 순수 함수 `selectNotificationChangeDetails`를 제안한다. 범용 룰 엔진이나 새 Nest 서비스는 필요하지 않다.

```typescript
const visibleDetails = details.filter((detail) => {
  if (detail.fieldPath !== 'proposalReason') return true;
  return !isProposalReasonPresentationOnly(
    detail.beforeValue,
    detail.afterValue,
  );
});

if (visibleDetails.length === 0) {
  recordDecision('suppressed_presentation_only');
  return;
}

queueNotification({
  ...originalPayload,
  changedFields: visibleDetails.map((detail) => detail.fieldPath),
});
```

이 코드는 설계 예시이며 아직 서비스에 적용하지 않았다. 실제 계약은 full details가 검증된 경우에만 위 gate를 실행한다. detail이 누락되거나 legacy 호출이 기존 changedFields만 제공하면 **기존 전송을 유지**한다. 빈 details를 “중요한 변경 0개”로 오해하지 않는다.

- 기존 source/created/suppression 게이트는 유지한다.
- 전체 저장 필드와 알림용 필드를 구별한다. timeline·revision·hash에는 원본을 쓰고 메시지의 변경 필드/개수에는 projection을 쓴다.
- 남은 필드가 있으면 eventId/hash/height/detectedAt은 원 이벤트를 유지한다. 비교 링크도 원 revision을 가리킨다.
- 삭제/종료/이관 판정에 쓰는 필드는 제거하지 않는다. 기존 NSM→PAL 플래그도 유지한다.
- suppressed 이벤트는 큐에 들어가기 전에 제거하므로 Discord/Web Push의 단건·디제스트 수와 링크에 다시 섞이지 않는다.
- 혼합 이벤트는 양쪽 채널에서 `proposalReason`을 실질 변경 필드로 표시하지 않게 한다.
- 보호된 lifecycle/explicit 사건은 detail 누락이나 예상 밖의 구조 때문에 억제하지 않는다.

주요 소스 위치는 위 SHA 기준이다.

- `backend/src/modules/notice/notice-archive.service.ts:2632,2945`: 두 append/dispatch 경로.
- `backend/src/modules/change-tracking/change-tracking.service.ts:794`: 기존 공통 dispatch gate.
- `backend/src/utils/proposal-reason.utils.ts`: 원문/체인 비교 규칙. 기존 함수의 동작은 유지한다.
- 제안 파일 `backend/src/modules/notification/change-notification-policy.ts`: 알림 전용 normalizer와 필드 projection.
- `backend/src/modules/notification/notification.service.ts`: payload 계약과 표시 필드.
- `backend/src/modules/notification/notification-batch.service.ts:470`: 기존 카테고리/디제스트. 별도 중요도 판정 복제 없이 projection 결과 사용 여부를 검증한다.
- `backend/src/modules/notification/web-push-notification.service.ts:147`: 같은 projection 결과 전달 확인.

## 7. 좁힌 실행 로드맵

### P0 — 운영 사례를 회귀 fixture로 고정, 반나절–1일

- 363건 전체 제외 후보와 1,438건 혼합 후보의 분류를 안정된 eventId/전후 값으로 재생한다. 실제 구현용 fixture는 필요한 익명 법안 텍스트만 선별한다.
- 순수 공백, 표제 추가/삭제/교체, 본문 수정 동반, 숫자 보호, 빈 값·누락 계약을 확정한다.
- Python 진단의 7/30/90일 결과와 TypeScript 구현 결과를 동일 고정 입력으로 비교한다. 움직이는 운영 DB에서 수치만 비교하지 않는다.
- 완료 조건: 표시 차이의 정의와 반례가 테스트로 고정되고 서비스 코드 변경 범위가 확정된다.

### P1 — 공통 전송 필터 구현, 1–2일

- 두 append 경로가 full details를 전달하게 한다.
- 순수 normalizer/projection을 추가하고 dispatch에서 기존 게이트 뒤에 적용한다.
- 무의미한 proposalReason만 제거하고, 남은 변경이 없을 때만 전송 제외한다.
- 명확한 reason code와 집계 로그를 남긴다. 본문 전체, webhook URL, push endpoint/auth는 로그에 넣지 않는다.
- 기존 큐, 30초 quiet/120초 max-wait 디제스트, 전송 retry/backoff를 재사용한다.
- 완료 조건: 전 채널의 단건/디제스트에서 같은 결과가 나오고 append/hash/timeline/요약 상태의 기존 동작이 유지된다.

### P2 — 고정 재생과 짧은 shadow 검증 후 적용, 반나절–1일 + 24–72시간 관찰

- 90일 고정 fixture 재생으로 드문 표제 삭제/왕복 사건까지 검증한다.
- 운영에서는 짧은 shadow 구간에 같은 판정을 계산하되 기존 전송을 유지해 예외·부하·최근 입력 형태를 확인한다. shadow/enforce 모드가 필요하면 작은 스위치 하나만 둔다.
- 단순 표제/공백 필터 때문에 일률적으로 7–14일을 기다리지는 않는다. 최근 7일 전체 제외 후보가 1건이라 짧은 관찰만으로 과거 사례를 대체할 수는 없으므로 고정 재생이 필수다.
- 완료 조건: 반례 오억제 0, known presentation fixture 미검출 0, 두 채널의 결과 일치, 기존 DB/전송 회귀 통과.

### P3 — 배포 및 운영 판정 확인

- backend patch version, 필수 검증, 서명 PR·릴리스 및 루트 포인터 승격 절차를 따른다. 루트 main push deploy와 운영 버전 확인까지 수행한다.
- `suppressed_presentation_only`, `projected_presentation_field`, `kept_missing_details`, `kept_numeric_change`를 원인별 집계한다.
- 중요한 실제 변경이 억제되면 새 gate만 해제해 기존 전송으로 되돌린다. 기존 백필 제외와 suppression은 유지한다.
- 이미 억제된 이벤트를 무차별 재발송하지 않는다. 누락 사례만 검토해 필요 시 원 revision 링크로 제한적으로 알린다.

**첫 구현은 P0–P2, 배포 지시는 별도 P3다.** 개발 소요는 약 2–4일, 운영 관찰은 별도이며 실제 작업·리뷰 상황에 따라 조정한다.

### 별도 후속 범위

- 최초 제안이유 보강, 메타데이터 전반의 중요도, PAL 참여 가능 여부 재정의는 이번에 차단하지 않는다.
- 인접 이벤트 통합, 숫자 외 의미 분석, 기호/인코딩 복구, AI 판정, 구독 개인화, 영속 outbox는 별도 필요가 확인될 때 다룬다.
- 제안이유 복구 후 일반 신규 알림을 보내는 `crawling-scheduler-proposal-retry.ts` 경로도 이번 필터로 통째로 막지 않는다. 신규/복구 알림과 변경 알림은 계약이 다르다.

## 8. 필수 검증과 롤백 조건

### 정책 단위 테스트

- spaces/tabs/CRLF/LF/NBSP/지정 zero-width 차이와 단어 사이 공백 삽입·삭제.
- 문두/독립 행 표제 추가·삭제·교체, 본문 안의 같은 문구는 보존.
- 긴 표제 경계의 조사·접속 표현, 빈 본문, null/누락은 기존 전달.
- 숫자·금액·비율·조문·부정·기관명 변경, 표제와 본문 수정의 혼합은 전달.
- `1 0`/`10`, `1\n2`/`12`를 같다고 처리하지 않음.

### 통합 및 전송 테스트

- proposalReason만 presentation-only: queue 및 Discord/Web Push에 전달되지 않음.
- proposalReason presentation-only + 다른 필드: 이벤트 유지, 알림 필드에서 proposalReason만 제외.
- 이미 제외된 created/bootstrap/복구가 다시 살아나지 않고, 바로 뒤 실제 변경은 정상 전달.
- 단건 및 디제스트의 건수·URL·변경 필드가 projection과 일치.
- 디제스트 종료 시 timer가 정리되고 shutdown flush의 기존 동작 유지.
- 실제 SQLite e2e에서 알림 제외 후에도 원 event/detail, event hash/체인 검증, revision, 요약 초기화가 기존과 동일.

구현 후에는 관련 Jest 및 정책 spec부터 실행하고 backend `npm run check`, lint/build/test, 소유 e2e와 루트 가이드라인 checker를 통과시킨다. 이번 문서 수정은 이 구현 검증을 완료했다는 뜻이 아니다.

롤백은 알림 policy gate만 우회하거나 해당 코드 릴리스를 이전 버전으로 되돌리는 방식이다. DB/체인 포맷을 바꾸지 않으므로 데이터 down migration이나 과거 이벤트 재작성은 필요하지 않다.

## 9. 증거와 재현

서버 DB는 변경하지 않았다. 집계 스크립트를 SSH stdin으로 실행했고, 출력만 로컬 ignored workspace에 저장했다.

- 분석 코드: `_workspace/change-notification-prod-20261211/analyze.py`.
- 최종 운영 집계: `_workspace/change-notification-prod-20261211/production-analysis-final.json`.
- 운영 버전/실행 비교 helper 확인: `_workspace/change-notification-prod-20261211/runtime-evidence.txt`.
- 진단 규칙 테스트: `_workspace/change-notification-prod-20261211/test_analysis.py`.
- 테스트 결과: `_workspace/change-notification-prod-20261211/analysis-test.txt`.
- 수정 전 로드맵: `_workspace/change-notification-prod-20261211/original-roadmap.md`.

재현 명령:

```bash
ssh -o BatchMode=yes -o ConnectTimeout=10 root@10.20.0.1 'python3 -' \
  < _workspace/change-notification-prod-20261211/analyze.py \
  > _workspace/change-notification-prod-20261211/production-analysis-final.json
python3 _workspace/change-notification-prod-20261211/test_analysis.py
```

원격 집계는 exit 0, `readTransactionSeconds=3.69`였다. 진단 테스트는 **18개 표시/반례 케이스 + 2개 숫자 보호 단정**이 통과했다(`Ran 2 tests`, `OK`, exit 0). 이는 설계용 진단 검증이며 아직 없는 backend policy의 구현 테스트가 아니다. 앞선 현행 backend 기준선은 6 suites/114 tests 통과였다.

운영 진단의 공백 정규화는 `whitespace_only`, 표제 제거까지 필요한 경우는 `heading_and_whitespace_only`로 분류한다. 양쪽 비교의 비어 있지 않은 본문이 같아야 후보로 계산한다. 이 필드 외 다른 detail이 하나라도 있으면 mixed로 분류했다. 기존 런 단위 suppression 이력이나 실제 채널별 발송 내역을 분석 결과에 포함했다고 주장하지 않는다.
