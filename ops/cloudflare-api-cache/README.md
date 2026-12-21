# 공개 백엔드 API 엣지 캐시

`https://lawcast-backend.viento.me/api`의 직접 요청을 Cloudflare 엣지에서 재사용하기 위한 정책입니다. 기존 프론트엔드 캐시와 인증 서비스 원본(`lawcast-origin.viento.me`)은 변경하지 않습니다. localhost, 원본 IP, DNS-only 원본으로 직접 들어오는 요청에는 적용되지 않으며 기존 백엔드 rate limit과 OG 렌더링 동시성 제한을 유지합니다.

## 정책

| 대상 | 엣지 TTL | 브라우저 |
| --- | --- | --- |
| 공개 목록·키워드·검색·상세·변경 이력, 발의 통계, 수집 투명성, 공개 공지, 버전·패키지 | 60초 | `max-age=0`으로 재검증 |
| `/api/stats?view=home` (정확히 이 쿼리) | 60초 | 재검증 |
| `/api/notices/<num>/og.png`, `/api/notices/<num>/screenshot`, `/api/sitemap/notices` | 300초 | 재검증 |
| 인증·서비스 토큰·세션/기타 쿠키·Range, 읽기 이외 메서드, 미등록 경로, 실시간 상태·토론·구독·내보내기 | 저장하지 않음 | `no-store` |
| 오류·리다이렉트·206, Set-Cookie, 비공개/미검토 원본 캐시 지시·예상하지 않은 콘텐츠 타입 | 저장하지 않음 | `no-store` |

GET/HEAD만 허용합니다. 쿠키가 없거나 기존 프론트엔드 규칙과 동일한 엄격한 단일 `cf_clearance` 쿠키만 허용합니다. 이는 캐시 적격성 조건이며 Cloudflare challenge 검증을 변경하지 않습니다. 모든 쿼리와 기본 `Origin` 캐시 키를 유지합니다. 검색·페이지·revision을 합치거나 CORS 허용 출처를 공유하지 않습니다.

`policy.py`가 명시적인 경로 allowlist를 소유합니다. 일반 `/api/stats`, `view=runtime`, health, Redis, batch, 웹훅 상태, semantic-search health와 토론은 제외됩니다. 새 API는 기본 비저장이며 공개·비개인화 계약을 검토한 뒤 추가합니다.

응답 규칙은 HTTP 200과 JSON/이미지 타입을 확인한 뒤 내부 `s-maxage`만 설정합니다. 원본 Cache-Control은 없거나 코드에서 검토한 정확한 값이어야 합니다. CDN 전용 지시가 있거나 헤더가 중복되는 등 미검토 계약은 우선 비저장합니다. 원본이 새로운 정상 지시를 추가하면 정책을 검토해야 하며, 단순히 private/no-store를 제거해 적중률을 높이지 않습니다. 누락된 Cloudflare map key는 빈 배열이 아니라 nil이므로 `len(missing) eq 0`을 사용하지 않습니다.

## LawCast 공통 오류 비저장 가드

프론트엔드 `law.viento.me`와 공개 백엔드 `lawcast-backend.viento.me`의 모든 경로에 응답 규칙 `lawcast_all_non200_no_store`를 **마지막 규칙**으로 둡니다. 장기 캐시 정적 자산·OG·HTML·사이트맵·API 모두 포함합니다. 200 이외의 새 응답은 `no-store, max-age=0`으로 처리하며, 304는 기존 정상 객체의 재검증이므로 예외로 보존합니다. 오류를 200으로 반환하는 애플리케이션까지 상태 코드만으로 판별하는 규칙은 아닙니다.

응답 규칙은 요청 규칙의 강제 TTL보다 우선합니다. 기존 요청 10개와 정상 TTL/쿠키 조건은 변경하지 않으며 다른 서비스의 호스트도 건드리지 않습니다. 새 정책 생성기에도 가드가 포함됩니다. 이미 백엔드 정책을 적용한 현재 snapshot에는 다음 명령으로 이 가드만 추가할 수 있습니다.

```sh
python3 ops/cloudflare-api-cache/error_policy.py current-bundle.json error-candidate.json
```

기존에 저장된 오류 객체는 이 규칙 추가만으로 삭제되지 않습니다. 확인된 오류 URL의 쿼리·Origin 키를 선택적으로 purge해야 합니다. 전체 zone/호스트 purge는 정상 객체까지 제거해 콜드 미스와 원본 부하를 늘리므로 별도 검토 없이 실행하지 않습니다. 브라우저에 이미 장기 저장된 응답은 CDN purge로 삭제되지 않습니다. 기존 백엔드 정책만 롤백할 때도 이 공통 가드는 유지합니다.

## 생성과 검증

현재 두 ruleset을 먼저 보존한 후 후보를 생성합니다. 생성기는 배포하지 않으며 기존 규칙 객체를 보존합니다.

```sh
python3 ops/cloudflare-api-cache/policy.py request-original.json response-original.json candidate.json
python3 -m unittest discover -s ops/cloudflare-api-cache -p 'test_*.py' -v
python3 ops/cloudflare-api-cache/probe.py public-api-results.json
```

probe는 실제 공개 API를 30회 순차 읽으며 `curl`과 Python 표준 라이브러리가 필요합니다. 실제 사용자 쿠키/토큰을 받지 않고 합성 테스트 값만 사용하며 본문 대신 크기와 SHA256을 기록합니다. 응답 시간은 CPU 측정값이 아닙니다.

운영 적용 전 두 payload를 Cloudflare `dry_run=true`로 검증하고, 현재 전체 ruleset을 재조회하여 기준선과 비교합니다. 응답 비저장/TTL 규칙을 먼저 적용하고 요청 적격성 규칙을 나중에 적용해 과도한 기본 TTL의 중간 상태를 피합니다. 두 단계는 원자적 트랜잭션이 아니므로 각 결과를 보존하고 재조회합니다. 적용은 사용자 요청에 따른 별도 운영 작업이며 생성기 실행만으로 수행되지 않습니다.

적용 후 실제 HIT, 오류/인증 비저장, 쿼리 및 CORS 분리, HEAD, 60초 만료를 검증합니다. Trace는 요청 적격성만 증명하며 저장/원본 성공을 증명하지 않습니다. Trace는 HEAD를 지원하지 않으므로 실제 HTTP로 확인합니다. 과거 캐시 객체를 확실히 제거해야 할 때는 해당 URL/Origin 조합만 purge하며 전체 zone purge는 하지 않습니다.

## 복구와 운영 한계

일상 복구는 현재 두 ruleset을 재조회하여 `lawcast_backend_`로 시작하는 이 정책의 다섯 ref만 제거하고, 관련 없는 후속 변경을 보존해야 합니다. 요청 적격성을 먼저 제거한 후 응답 규칙을 제거하고 각각 dry-run/readback합니다. 과거 전체 ruleset을 그대로 PUT해 다른 변경을 덮어쓰지 않습니다. 검증 증거의 `ROLLBACK.sh`는 독립 JSON 복사본 검증 전용이며 운영 배포 도구가 아닙니다.

Free zone의 요청 Cache Rules는 기존 8개와 이 정책 2개로 10개입니다. 백엔드 응답 규칙은 3개이고 공통 오류 가드 1개를 추가합니다. 새 Worker, KV/R2, 유료 기능, WAF 예외 또는 서버 배포를 추가하지 않습니다. TTL 내 짧은 지연은 허용되므로 긴급 정정/삭제 시 대상 URL의 쿼리·Origin별 캐시도 함께 무효화해야 합니다.

고유 검색어·쿼리를 계속 바꾸는 요청이나 다른 PoP의 최초 요청은 원본에 도달할 수 있습니다. 엣지 캐시는 기존 원본 rate limit/동시성 제어를 대체하지 않습니다. 새 OG 경로는 운영 백엔드 배포 후 HTTP 200 PNG를 반환할 때만 저장됩니다.

현재 운영 검증은 [API cache rollout memory](../../agent_memories/109-og-image-cache-review/backend-api-cache.md)를 참고하세요.
