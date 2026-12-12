# 법률안 전체 필드의 의미 기반 알림 필터: 최종 설계와 로드맵

> 현재 구현은 전송 경로에 연결돼 있으며 운영 배포는 하지 않았다. [연결·검증 기록](delivery-integration.md)을 참고한다. 아래 독립 프로토타입의 “미연결” 설명은 당시 상태를 기록한 것이다.

## 1. 최종 결론과 범위

**모든 추적 필드를 대상으로 값의 의미를 비교하고, 사용자에게 의미 있는 변경이나 상태 전환이 남을 때만 알린다.** 제안이유의 공백·줄바꿈·표제 추가/삭제 필터는 이 공통 정책의 첫 번째 필드 규칙이다. 모든 문자열에 같은 정규식을 적용하거나 중요도 점수 하나로 일괄 차단하지 않는다.

```text
이벤트·상세 저장 및 기존 요약 상태 처리: 유지
  → 기존 created/bootstrap/백필/suppression 게이트: 유지
  → 전체 전후 맥락에서 보호할 상태·참여·식별 전환 추출
  → 필드별 값 비교: 표시 차이 / 확인된 보강 / 실제 변경 / 불명
  → 같은 의미의 중복 필드는 한 설명으로 묶음
  → 보호할 전환 또는 실제 변경·불명이 있으면 전송
  → 확실한 표시 차이·보강·관리 변경만 있으면 전송 제외
```

**기록 전체와 알림용 필드/사건은 분리한다.** 원문, diffchain, 해시, revision, 요약 초기화는 유지하고 알림 직전 projection만 추가한다. Discord/Web Push의 단건·디제스트가 같은 판정을 사용한다.

목표는 “의미가 같다고 확인한 차이만 제거”하는 것이다. 판정 불명·맥락 부족·신규 필드는 기존 전달을 유지한다. 특히 `added`라는 이유만으로 보강이라 단정하지 않는다. 실제 위원회 배정, 최초 참여 기회, 기간 변경이 섞여 있을 수 있다.

첫 릴리스에는 모든 필드의 명시적 처리 규칙을 넣되, 자동 제외는 검증된 동등성·보강에 한정한다. AI·개인화·영속 큐·범용 룰 엔진은 묶지 않는다. 이 문서는 [기존 백필 제외 계획](plan.md)의 최종 확장안이며 전송 경로 연결·배포는 수행하지 않았다. 독립 정책 프로토타입의 현재 상태는 §10에 기록했다.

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

## 6. 전체 필드 정책: 무엇이 같고 무엇이 중요한가

현재 `DEFAULT_TRACKED_FIELDS`의 **16개 필드 전부**를 아래 정책으로 다룬다. 필드별 판정은 `equivalent`, `presentation_only`, `enrichment_only`, `substantive`, `unknown`으로 구분한다. 상태 사건은 필드 판정과 별개로 보호한다.

### 6.1 본문과 제목

- **`proposalReason`**: §5의 공백·줄바꿈·표제 동등화. 숫자·의무·부정·대상·조문 등 다른 차이가 남으면 `substantive`로 전달한다. 최초 본문 수집이나 삭제는 같은 본문이 확인되지 않으므로 이 규칙으로 억제하지 않는다.
- **`subject`**: 공백 정돈과 출처가 명확한 표시용 접미부만 동등화한다. 법률명, 일부/전부개정, 제정/폐지, 실제 대상의 차이는 유지한다. 괄호 안 전체를 삭제하거나 유사도로 같은 제목이라고 판단하지 않는다. 발의자 표기가 본문 필드로 분리돼 있다면 제목 장식의 중복 설명만 제거하고 실제 발의자 변경은 남긴다.

기존 archive upsert canonicalization은 일부 발의자 접미부를 이미 제거한다. 알림 필터가 입력에 없는 차이를 새로 감지할 수는 없다. 저장 이벤트 생성 단계의 정보 손실 보완은 별도 작업으로 기록하고 이번 범위에서 canon을 변경하지 않는다.

### 6.2 날짜와 예고 기간

- **`proposalDate`**, **`referralDate`**: 허용된 형식의 유효한 연·월·일 tuple로 비교한다. 예: `2026. 12. 1.`과 `2026-12-01`은 같다. 실제 일자가 다르면 전달한다. locale 의존 `Date.parse`, 불가능한 날짜의 자동 보정, 날짜 없는 텍스트의 추측 파싱은 피한다.
- **`noticePeriod`**: 시작일·종료일을 각각 비교한다. 표기·구분자만 바뀌고 같은 기간이면 제외한다. 시작일 이동, 종료일 연장/단축, 유효한 신규 기간은 전달한다. 당장 open/ended 분류가 같아도 날짜가 실제로 다르면 제거하지 않는다.
- 단일 날짜·부분 기간·명시적 시각·파싱 실패는 확실한 비교 근거가 부족하면 `unknown`으로 유지한다. 날짜만 추출하고 나머지 의미 있는 조건/시각을 버려 같은 값으로 만들지 않는다.
- 누락→날짜는 실제 신규 사실인지 늦은 수집인지 구분해야 한다. 같은 사실의 복구가 출처/기존 상태로 확인된 때만 보강으로 제외한다. 최초 회부일 추가가 실제 회부를 뜻하면 알린다.

현재 `backend/src/utils/consultation-kind.ts`의 `classifyConsultation`을 상태 해석에 재사용한다. 내부 `periodDates`는 공개 함수가 아니고 문자열 안의 날짜를 추출하는 함수이므로 곧바로 엄격한 기간 동등성 검사로 쓰지 않는다. 정확히 맞는 부분만 공통 typed parser로 추출하고 기존 분류 테스트를 유지한다. `consultation-sql.ts`의 SQL 분류/필터 의미는 바꾸지 않는다.

### 6.3 위원회

- **`committee`**, **`contentCommittee`**: 공백과 검증된 동일 기관의 표시 별칭만 동등화한다. 다른 기관, 소관 변경, 특별위원회 전환은 전달한다.
- `위원회` 접미부 일괄 삭제, 부분 문자열 매칭, 과거 기관명과 개편 후 기관명의 무조건 동일시는 하지 않는다. 별칭은 실측 근거가 있는 작은 상수 목록만 사용한다.
- 두 필드가 같은 위원회 사실을 동시에 바꾸면 알림 설명은 한 번만 만든다. 원본 필드 참조는 둘 다 보존한다.
- content 쪽에 같은 위원회가 뒤늦게 채워지고 현재 committee 값은 그대로라면, 같은 시점·같은 역할의 동일 기관임이 확인된 경우 중복 보강으로 제외할 수 있다. 두 필드의 역할/시점이 다르거나 충돌하면 `unknown`으로 남긴다.

### 6.4 제안자

- **`proposer`**: 공백·확인된 표시 래퍼만 정리한다. 인명, 대표발의자, 공동발의 인원, 정부/위원회 명의가 달라지면 전달한다.
- 명시적으로 구조화된 목록인 경우에만 대표발의자·인원은 별도 보존하고, 공동발의자 목록의 순서만 다른 경우를 동등 처리한다. 임의 쉼표 분리나 문자열 정렬로 동일인을 추측하지 않는다. parser가 없거나 해석이 모호하면 그대로 전달한다.
- **`proposerCategory`**: 실제 수집 enum/코드의 검증된 동의 표기만 매핑한다. 의원↔정부↔위원회처럼 실제 구분이 바뀌면 전달한다. 이름이 비슷하다는 이유로 범주를 합치지 않는다.

### 6.5 회기와 식별자

- **`proposalSession`**: 국회 대수, 회기 번호, 정기/임시 구분을 제공된 범위에서 보존해 비교한다. 충분한 맥락에서 같은 회기의 띄어쓰기·표기 차이만 제거한다. `제439회`만 추출하고 대수/구분 차이를 버려 동등 처리하지 않는다. 한쪽 정보가 부족하면 `unknown`이다.
- **`billNumber`**: 표시 라벨/공백 차이가 확인된 경우만 제거하고 값 자체는 문자열로 비교한다. 선행 0이나 자릿수·접두부를 숫자 변환으로 지우지 않는다. 같은 법안의 번호가 실제 바뀌면 식별 정정/번호개편 사건으로 전달한다.
- **`num`**: 소스에서 `row.noticeNum`을 담는 LawCast 기록 키다. UI 라벨과 달리 `billNumber`와 혼동하지 않는다. 값이 바뀌면 높은 중요도의 식별 변경으로 보호하고, 단순 숫자 표기 차이만 엄격한 타입 검증 후 동등 처리한다.
- **`contentId`**: PAL 타깃 식별자다. 같은 ID의 바깥 공백만 다르면 제외한다. null→ID는 기술적 보강과 참여 기회를 구분한다. 기존과 같은 참여 경로의 늦은 보강임이 확인될 때만 제외하고, 신규 PAL 전환·참여 가능 진입 또는 판정 불명이면 기존 이관 알림을 유지한다. 서로 다른 비어 있지 않은 ID는 식별/링크 변경으로 전달한다.

### 6.6 상태와 관리 시각

- **`isDone`**: 엄격하게 파싱한 boolean 방향으로 판단한다. false→true 종료/처리 상태 변경과 true→false 재개를 구분한다. `Boolean('false')` 같은 coercion은 금지한다. 이를 법률안 가결·폐기라고 표현하지 않는다.
- **`lifecycleStatus`**: 실제 상태 전환은 보호한다. `active`→`source_deleted`, `renumbered`, 복구 등은 방향별 사건으로 남긴다. 같은 enum의 표기 차이만 동등 처리하며 알 수 없는 상태를 임의의 active로 정규화하지 않는다.
- **`sourceDeletedAt`**: 같은 lifecycle의 삭제 감지 시각만 정정된 경우 관리 변경으로 제외할 수 있다. 같은 순간의 timezone 표기 차이도 제외한다. 다만 최초 삭제/복구와 함께 바뀌었거나 이전 lifecycle을 모르면 사건 또는 `unknown`으로 유지한다. timezone 없는 시각은 임의 timezone을 대입하지 않는다.

삭제 사건을 감지 시각 필드 제거 후 다시 추정하면 놓칠 수 있다. **항상 원본 전체 맥락에서 사건을 먼저 결정하고 관리 필드를 나중에 제거한다.** 기존 소스 삭제 이중 확인은 유지한다.

### 6.7 보강과 불명확한 입력의 공통 규칙

- `added`/`removed`/`modified`는 diff 형태이지 중요도가 아니다.
- 같은 사실의 다른 필드/출처 보강이나 복구 전용 작업임이 확인됐고, 참여·내용·식별·lifecycle 사건이 없을 때만 `enrichment_only`로 제외한다.
- 빈 값으로 지워진 본문·위원회·기간은 파싱 실패일 수도 있으므로 일괄 묵음하지 않는다. 품질 이상 이유를 기록하고, 재확인 큐가 없는 초기 구현에서는 중립적인 확인 필요 알림을 유지한다.
- 신규 필드, 실패한 parser, 누락된 before/after, 불완전한 맥락은 `unknown`으로 전달한다. 모든 규칙에 대해 빈 값 처리를 명시한다.

## 7. 최종 구현 구조

### 7.1 입력·출력과 소유권

작은 `change-notification-policy.ts` 순수 모듈이 필드 판정과 이벤트 결정을 소유한다. 고정된 16개 필드의 명시적 switch/함수 조합으로 충분하다. 범용 규칙 엔진, single-implementation interface, 필드별 설정 UI, 신규 Nest 서비스는 만들지 않는다.

입력은 full details, 원 event 식별자/type/source, 필요한 전후 snapshot context다. 두 append 경로에서 이미 가진 체인 헤드 기반 before와 실제 after를 전달한다. stale immutable DB 행을 최신 before로 대체하거나, 필요한 필드마다 DB를 재조회하지 않는다. 변경되지 않은 위원회·기간·ID·lifecycle도 context에 포함해야 보강/상태를 구별할 수 있다. canon 처리로 이미 잃은 정보는 추측하지 않는다.

출력은 이벤트 `deliver/suppress`, 필드별 `reasonCode`, `visibleFields`, 보호할 복수의 `semanticEvents`, `policyVersion`이다. 별도 숫자 중요도 threshold는 두지 않는다.

```typescript
const semanticEvents = deriveSemanticEvents(input);
const fieldDecisions = input.details.map((detail) =>
  evaluateFieldChange(detail, input.context),
);
const visibleFields = collectSubstantiveOrUnknownFields(fieldDecisions);
const deliver = semanticEvents.length > 0 || visibleFields.length > 0;
```

예시는 설계이며 서비스 구현은 아니다. full details/context 계약 검증에 실패한 legacy 입력은 위 계산으로 억제하지 않고 기존 전달을 유지한다. 이벤트의 전체 `changedFields`와 `details`가 일치하는지도 검증한다. 일부 detail만 전달돼 남은 중요 필드를 놓치는 경우를 방지한다.

### 7.2 상태 사건과 카테고리

- `classifyConsultation(before, todayAtDetection)`와 `after`는 **같은 감지 시각의 KST 날짜**로 평가한다. 양쪽에 서로 다른 날을 대입해 단순 시간 경과를 수집 변경으로 만들지 않는다. 수동 재생도 고정 감지 시각을 사용한다.
- 실제 기간 변경은 consultation 분류가 같아도 전달한다. 반대로 ID 추가만 있고 참여 상태가 불명이면 기존 전환 알림을 유지한다.
- 종료·재개, PAL 전환, 기간 변경, 삭제·복구·번호개편을 별도 의미로 표현한다. 불명 상태는 확정적인 종료/삭제 대신 중립적인 상태 변경 안내로 표시한다.
- 현재 `getChangeNotificationCategory`는 `isDone` 필드가 있으면 무조건 ended로 분류한다. 최종 구현은 필드 존재가 아닌 판정 결과의 방향을 사용해야 한다. 번호개편은 source_deleted와 같은 문구로 단정하지 않는다.
- 기존 배치의 삭제 우선 정책은 유지하되 같은 법안의 동반된 중요한 내용/기간 변경을 삭제 알림 설명과 링크에 보존한다. 원 payload를 버려 설명까지 사라지게 하지 않는다.
- 카테고리는 transport 표현이며 중요도 판정기를 대체하지 않는다. 단건 push가 기존 helper로 독립 재판정하고 digest만 새 semanticEvents를 쓰는 불일치를 방지한다.

### 7.3 집계·표시·불변식

알림에서 같은 의미의 위원회/날짜 보강을 합치더라도 원 eventId/hash/height와 필드 참조는 유지한다. 메시지의 변경 필드/사건 수와 원 diff 필드 수는 별도로 표시한다. timeline 비교 링크는 원 revision을 가리키므로 일부 표시 차이가 보일 수 있으며 이를 이력 손상으로 오해하지 않게 한다.

suppressed 이벤트는 기존 큐 앞에서 제거해 디제스트 건수·링크에 섞이지 않게 한다. 단건/디제스트/Discord/Web Push는 같은 policy result를 소비하고 원 `changedFields`로 다시 중요도를 판단하지 않는다. 새 필드와 불명 입력의 fallback은 공통 policy 경계에 둔다.

변경 이력·해시·요약 초기화와 일반 신규/제안이유 복구 알림·토론 인용 알림은 유지한다. 메모리 큐와 기존 30초/120초 디제스트·retry/backoff도 재사용한다.

### 7.4 변경 파일

- `notice-archive.service.ts`의 두 append/dispatch 경로: full details와 최소 전후 context 전달.
- `change-tracking.service.ts`의 공통 dispatch: 기존 게이트 뒤에 policy 호출과 reason 기록.
- 신규 `notification/change-notification-policy.ts` 및 `.spec.ts`: 16개 필드 판정, semanticEvents, projection.
- `utils/consultation-kind.ts` 및 소유 테스트: 정확히 필요한 parser를 공유할 때만 작은 추출. 기존 분류 의미 유지.
- `notification.service.ts`, `notification-helpers.ts`, `notification-batch.service.ts`, `web-push-notification.service.ts`: 동일 policy result와 상태 방향·중복 없는 표시를 사용.
- 기존 diff/canon helper와 hash payload는 변경하지 않는다. 초기 단계에는 DB migration이나 별도 큐를 추가하지 않는다.

## 8. 최종 실행 로드맵과 검증

### P0 — 모든 필드의 기준선·fixture, 1일

- 기존 90일 운영 결과는 제안이유 필터 효과의 근거로 보존한다. **363건을 전체 필드 필터의 총 절감량으로 확대 해석하지 않는다.** 이번 문서 수정에서 운영 DB를 다시 조회하지 않았다.
- 구현 착수 시 같은 read-only 제한으로 다른 15개 필드의 값쌍·source·추가/수정/삭제·혼합 조합을 집계한다. 각 필드별 equivalent/enrichment/substantive/unknown 수를 별도 산출하고 합계 중복 이벤트를 제거한다.
- 위원회 배정, 제안자 변경, 회기 정보 부족, 기간 연장/단축, sourceDeletedAt-only, 번호개편과 복구는 현재 90일 표본에 없더라도 과거/합성 fixture로 보강한다.
- 희소 필드는 실제 source parser/enum 근거가 확인될 때까지 기본 전달로 둔다. 별칭·보강 정책별 근거를 기록한다.
- 완료 조건: 16개 필드와 fallback의 기대 결과가 고정되고, 규칙별 예상 제외 후보와 미확정 사례가 분리된다.

### P1 — 공통 정책·텍스트·형식 동등성, 1–2일

- full details/context 계약, 공통 판정 출력과 전 채널 연결을 먼저 만든다.
- 제안이유·제목의 확실한 표시 차이, 엄격한 날짜/기간·동일 식별자/boolean의 형식 차이를 처리한다. 나머지 필드는 명시적 unknown fallback을 구현한다.
- 숫자·조문·기관명·부정 변경, parser 실패, 불완전 detail은 전달한다.
- 완료 조건: 보호 대상 실제 변경 누락 0, known presentation fixture 미검출 0, 전체 필드 커버리지 검사 통과.

### P2 — 맥락 기반 전환·보강·중복 설명, 1–2일

- 종료/재개/참여 가능 진입/기간 변경/삭제/복구/번호개편을 원본 context에서 추출한다.
- 위원회 중복 보강, 확인된 발의자·회기 표시 차이, 삭제 시각-only 보정을 적용한다. 증거 없는 별칭·보강 추정은 넣지 않는다.
- `isDone` 방향과 혼합 이벤트의 표현을 단건·디제스트 양쪽에 통합한다.
- 완료 조건: 필드가 전부 projection에서 빠져도 중요한 semanticEvent가 있으면 반드시 전달하고, 같은 사건의 중복 설명은 줄어든다.

### P3 — 고정 재생·shadow·회귀, 1일 + 24–72시간 관찰

- 고정된 동일 입력으로 TypeScript 결과와 사람이 검토한 기대 판정을 비교한다. 움직이는 운영 DB의 총수만 비교하지 않는다.
- 짧은 shadow에서 현재 전송은 유지하고 새 판정/이유를 기록한다. 신규 규칙은 통과한 field family부터 적용하고 미통과 그룹은 전달 fallback으로 둔다. 필요하면 policy mode 하나만 사용하며 영구 필드별 설정 체계는 만들지 않는다.
- 소스·필드 그룹별 suppress/project/keep_unknown/semantic_event를 집계한다. 원문 전체·webhook URL·push endpoint/auth는 기록하지 않는다. 이벤트 수와 메시지/수신자 수는 구별한다.
- 완료 조건: 반례 오억제 0, 전 채널 판정 일치, 기존 append/hash/timeline/요약 및 큐 종료 동작 보존.

### P4 — 배포·관측·되돌리기

backend 버전은 변경의 외부 계약에 따라 결정한다. 종료/재개/번호개편 등 새 알림 의미가 추가되는 최종안은 non-breaking feature로 minor를 기본 검토하고, 표현 계약을 유지하는 필터 수정만 별도 릴리스한다면 patch를 검토한다. 버전 태그 중복과 서명 PR/릴리스·루트 포인터 승격·main push deploy 결과를 확인한다.

관측 중 중요한 변경 누락이 확인되면 새 policy gate만 해제해 기존 전달로 복귀한다. 기존 bootstrap/백필/폭주 suppression은 유지한다. 억제됐던 이벤트는 무조건 일괄 발송하지 않고 필요한 누락만 검토해 원 revision 링크로 보완한다. 저장 형식은 바꾸지 않아 down migration은 필요하지 않다.

예상 개발은 **4–6일 + 운영 관찰·리뷰/배포 대기**다. 첫 구현에 AI·구독 UI·영속 outbox를 넣지 않는다. 실측 근거가 없는 alias/parser 구현 비용은 별도 산정하며 기본 전달로 종료할 수 있다.

### 필수 검증 목록

- `DEFAULT_TRACKED_FIELDS` 전부의 판정 소유권을 검사하고 새 필드 추가 시 테스트가 알려주도록 한다. 런타임에는 unknown으로 전달한다.
- 각 필드에서 형식만 동일/실제 값 변경/최초 보강/빈 값 삭제/파싱 실패를 테스트한다. 회기·번호의 정보 손실과 대표발의자/인원 손실 반례를 포함한다.
- 기간이 달라졌지만 open 분류가 같은 경우, 같은 순간의 timezone 표기, 날짜만으로 비교하면 틀리는 명시 시각, 윤년/불가능한 날짜를 검증한다.
- false→true/true→false, 같은 시각 기준 consultation 전환, 삭제/복구/번호개편, sourceDeletedAt-only 및 lifecycle 맥락 누락을 검증한다.
- 의미 없는 필드만 있으면 미전송, 중요한 필드/semanticEvent/unknown 하나라도 있으면 전송한다. 서로 다른 변경을 noticeNum 하나로 dedupe하지 않는다.
- `제안이유 + 기간 단축`, `위원회 보강 + 실제 제안자 변경`, `삭제 + 내용 수정`, `contentId 보강 + 새 참여 기회`의 혼합을 검증한다.
- Discord/Web Push 단건·디제스트의 필드·사건·건수·비교 링크 일치와 shutdown timer 정리를 검증한다.
- 실제 SQLite e2e에서 원 event/detail/height/hash 검증, head revision, 요약 초기화가 기존과 같음을 증명한다.

관련 Jest·정책 spec 후 backend `npm run check`, lint/build/test, 소유 e2e와 루트 가이드라인 checker를 실행한다. 이번 문서 검증은 아직 없는 policy의 구현 검증이 아니다.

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

## 10. Independent policy prototype (2026-12-11)

The pure module `backend/src/modules/notification/change-notification-policy.ts`
and its co-located Jest spec now implement the independent decision seam. No
producer, dispatch gate, transport, database schema or hash/canon function imports
or invokes the new policy. Deployment and notification behavior are unchanged.

### Implemented boundary

- All 16 tracked fields have explicit ownership, with unknown fields and
  incomplete/mismatched details failing open.
- Proposal presentation comparison preserves numeric tokens and meaningful
  punctuation; typed dates/periods reject invalid calendar values and extra
  conditions instead of silently truncating them.
- Identity changes, directed lifecycle/ending/reopening events, and consultation
  transitions use full available context and a fixed detection date in KST.
- Deletion timestamp-only corrections require stable deleted lifecycle context.
- Unproven aliases, proposer-list parsing, cross-field enrichment and committee
  role equivalence deliberately remain deliverable. They need source evidence
  before automatic suppression; this prototype does not invent such evidence.
- No database calls, network calls, timers, wall-clock reads or input mutations
  occur inside the policy.

### History-derived regressions

The existing local SQLite snapshot was read in `mode=ro`. Its recent changes
cover 12 fields; older invalidation events add lifecycle and deletion-time
coverage. `num` and `proposerCategory` edge cases are synthetic because matching
historical changes were not established in this investigation.

Minimized cases retain local event IDs, edit structure and essential values,
not complete proposal bodies or actual proposer identities. Examples include:

- `50574/50575`: dotted versus ISO proposal dates, plus a separately unproven
  session expansion that must not be erased by a lossy session parser.
- `55549/52975`: genuine period extensions.
- `49503`: ministry versus committee is an institution change, not an alias.
- `56971`: PAL/committee/referral/period additions accompany proposal heading
  noise; only the proposal field is projected out.
- `56490`: one-digit article reference change remains deliverable.
- `56489`: heading insertion plus conjunction edits remains deliverable.
- `56662`: inspection of the actual record corrected an initially oversimplified
  fixture. A full stop moved across the article-reference parentheses, so this
  is not a whitespace-only case.
- `47467/47469`: older explicit deletion events remain protected.

The actual unminimized local input was also evaluated for 19 selected events;
all decisions matched the reviewed expectations. Only IDs, decisions and reason
codes were written to `local-history-replay.json`, not the complete input text.
These are local snapshot IDs, not production IDs from the earlier report.

An attempted fresh production export was rejected by automatic review because
it would copy before/after contents into a local fixture. Approval was requested;
no alternative production export was attempted. The local-snapshot evaluation is
not presented as a fresh production replay.

### Reproduction

```bash
cd backend
NODE_OPTIONS=--experimental-vm-modules npx jest --runInBand --silent \
  --testPathPatterns='change-notification-policy.spec.ts$'
```

Verification artifacts live under `_workspace/notification-policy-unit-20261211/`.
`VERIFICATION.txt` records exact commands, baseline/modified results, strict
compiler and lint/build checks, mutation controls and a hash-guarded rollback on
an independent copy. The working module remains present and disconnected from
production dispatch.

Final prototype validation: 137 independent Jest tests passed, with 95.29% branch
and 99.39% line coverage. The actual local replay matched all 19 reviewed events.
Always-deliver and always-suppress mutants failed 33 and 85 tests respectively.
Both strict compilers, lint, check and build passed. The initial full regression
run encountered local socket EPERM; its socket-enabled rerun passed all 130
suites / 1,858 tests. No tests or discovery were weakened.

See [local history refinement](local-history-refinement.md) for the subsequent full-corpus audit and independent policy version 2.
