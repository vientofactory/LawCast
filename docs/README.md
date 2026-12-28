# LawCast 문서 안내

프로젝트 실행은 [루트 README](../README.md)에서 시작합니다. 각 문서는 아래 주제의 원본을 관리하며, 다른 문서에서는 해당 원본으로 연결합니다.

## 프로젝트 사용 안내

| 문서 | 내용 |
| --- | --- |
| [백엔드](../backend/README.md) | 설치, API, 수집·알림 설정, 테스트와 운영 |
| [프론트엔드](../frontend/README.md) | 화면·검색, API 연결, PWA와 Pages·Node 배포 |
| [의미 검색](../semantic-search/README.md) | 인덱스 구축, gRPC·HTTP 연결, 갱신과 검색 품질 검증 |
| [프론트엔드 MCP](../frontend-mcp/README.md) | MCP 클라이언트 연결, 도구와 CLI 사용 |

## 운영과 복구

- [컨테이너 배포·복구 조정](../ops/container-reconcile/README.md): 배포 진입점, 실패 시 hold 확인과 복구 후 검증.
- [인증된 서비스 원본](../ops/lawcast-origin/README.md): 서버 간 원본 경로, 설치와 연결 검증.
- 서비스별 실행·배포·복구 명령은 해당 프로젝트 README의 운영 절을 따릅니다.

## 개발·기여 규정

- [AGENTS.md](../AGENTS.md): 코딩 에이전트 지침, README 작성·테스트·서명·병합 규정.
- [게시 지침](publication-guidelines.md): 이슈·PR·릴리스의 형식, 검증과 서명 절차.
- [기존 PR 지침 주소](pr-body-guidelines.md): 통합 게시 지침으로 연결하는 호환 문서.

## 설계와 조사 기록

- [분산 크롤링과 법률안 원문 보존 설계](distributed-crawl-network.md): Proxmox 워커 배치, PDF 버전 관리와 단계별 전환 제안.

[에이전트 메모리 인덱스](../agent_memories/README.md)는 설계, 조사와 과거 검증 기록을 안내합니다. 과거 시점의 기록은 현재 사용법이나 운영 상태를 대신하지 않습니다.

## 라이선스

루트 프로젝트의 배포 조건은 [MIT License](../LICENSE)를 참고하세요. 하위 프로젝트와 제3자 자산은 각 소유 문서의 라이선스·출처도 확인하세요.
