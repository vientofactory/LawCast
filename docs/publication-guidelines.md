# 제목·본문·PGP 서명 통합 규정

## 적용 범위와 원본

루트와 backend, frontend, semantic-search, frontend-mcp의 이슈·PR·릴리스에 적용합니다. 기존 문서와 충돌하면 [AGENTS.md](../AGENTS.md)의 프로젝트 규칙 및 이 문서를 기준으로 작성 예시를 고칩니다. 서비스 배포 순서·품질 게이트는 AGENTS.md를 그대로 따릅니다.

| 대상 | 제목 | 본문 원본 | 서명 |
| --- | --- | --- | --- |
| 이슈 | `bug(scope): 증상` 등 | [이슈 템플릿](../.github/ISSUE_TEMPLATE/standard.md) | Git 객체가 아니므로 PGP 서명 대상이 아닙니다. |
| PR | `fix(scope): 변경 결과` 등 | [PR 템플릿](../.github/pull_request_template.md) | 작성 커밋은 실제 작성자 자신의 PGP 키로 서명하고 검증합니다. main 병합 커밋은 유지보수자 키로 서명합니다. |
| 릴리스 | 태그와 같은 `backend-vX.Y.Z` 등 | [릴리스 템플릿](../.github/release_template.md) | 릴리스 대상의 annotated tag를 유지보수자 PGP로 서명합니다. |
| 작성 커밋 | Conventional Commits, 영어 요약 | 이유·핵심 변경·검증, 필요한 이슈/PR 참조 | 유지보수자 또는 외부 기여자 각각 자신의 키로 `git commit -S`를 명시합니다. |
| main 병합 커밋 | PR 의미를 유지한 Conventional Commits 형식과 `(#PR번호)` | 원본 PR 링크·정확한 PR head·두 부모 SHA | 3-way `--no-ff` 병합 결과를 유지보수자 PGP로 서명합니다. |

루트 공통 템플릿은 다른 저장소에 자동 상속되지 않습니다. 모든 서브모듈 작업은 루트의 원본을 파일로 복사해 사용합니다. 이슈 템플릿의 YAML front matter는 GitHub 양식 메타데이터이므로 CLI 제출 시 제거합니다. 릴리스 템플릿은 GitHub 자동 채움 기능이 아니라 `--notes-file`로 전달할 원본입니다. 중복 원본이나 작업별 임의 양식을 만들지 않습니다.

## 제목 규칙

- 제목은 앞뒤 공백·개행·제어문자·이모지 없이 1~100자로 씁니다. `TODO`, `TBD`, `작성 필요`를 요약으로 남기지 않습니다.
- 이슈·PR 제목과 본문은 한국어를 기본으로 합니다. 기술명·명령·URL·버전·실제 출력은 원문을 유지합니다. 커밋 메시지는 기존 이력과 일관되게 영어로 씁니다.
- PR/커밋: `type(scope)!: 요약`. `scope`와 `!`는 선택 사항입니다. type은 `feat`, `fix`, `docs`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert` 중 하나입니다. scope는 소문자 영문·숫자·하이픈으로 쓰며 첫 글자는 영문·숫자입니다. `!`는 실제 breaking change에만 사용하고 본문에 영향·이전 방법을 적습니다.
- 이슈: `type(scope): 요약`. type은 `bug`, `feature`, `question`, `docs`, `maintenance`입니다. 이슈에는 변경 완료나 해결을 미리 단정하지 않습니다. scope 규칙은 PR과 같고 `!`는 사용하지 않습니다.
- 릴리스: `<service>-vX.Y.Z`만 사용합니다. service는 `backend`, `frontend`, `semantic-search`, `frontend-mcp`입니다. 제목=태그=해당 manifest 버전이어야 합니다. 현재 규정은 안정 버전이며 prerelease는 별도 명명 규정 승인 후 도입합니다. 루트 포인터 PR은 서비스 릴리스를 새로 만들지 않습니다.
- 예: `bug(notification): 인용 알림이 중복 표시됨`, `fix(notification): 중복 인용 알림 방지`, `chore(release): backend-v3.2.13 포인터 갱신`, `backend-v3.2.13`.
- 제목에 작업 세션명·날짜·검증 완료 문구를 붙이지 않습니다. 세부 근거는 본문에 둡니다. PR 제목 변경 후 병합 커밋의 영어 요약과 PR 번호도 다시 확인합니다.

## 본문 규칙

PR은 `요약`으로 시작하고 `검증`을 포함합니다. 나머지 섹션은 리뷰에 필요한 경우에만 추가합니다. 이슈와 릴리스는 원본의 `##` 제목·순서·체크리스트 문구를 유지합니다. 별도 서문·후기를 덧붙이지 않습니다.

| 대상 | 고정 항목 순서 | 내용 기준 |
| --- | --- | --- |
| 이슈 | 요약 → 배경 및 관련 링크 → 재현 또는 제안 → 완료 조건 → 영향 및 참고 자료 → 체크리스트 | 버그는 버전·환경·재현 단계·기대/실제 결과, 제안은 필요성·접근안, 질문은 맥락·확인 내용을 적습니다. 완료 조건은 관찰 가능하게 씁니다. |
| PR | 요약 → 검증, 필요한 추가 섹션 | 해결할 문제와 달라지는 동작, 검증 명령·결과 또는 해당 커밋의 CI 링크를 적습니다. 위험·이전 절차·미완료 작업은 관련될 때 추가합니다. |
| 릴리스 | 요약 → 변경 사항 및 관련 PR → 호환성 및 업그레이드 → 검증 및 배포 상태 → 서명 및 출처 → 알려진 문제 및 롤백 → 체크리스트 | 사용자/운영자 영향, 병합 PR·이전 버전 비교 링크, manifest 버전·태그·대상 SHA, 서명 검증 근거, 배포 상태와 복구 한계를 적습니다. |

- 빈 항목·안내 주석·단독 `N/A`·`없음`·`해당 없음`·`TODO`·`TBD`를 남기지 않습니다. PR의 선택 항목은 해당하지 않으면 삭제합니다. 이슈·릴리스의 필수 항목에는 해당하지 않는 이유를 씁니다.
- 확인한 체크리스트만 체크합니다. PR에는 공통 확인 서약 대신 실제 남은 작업만 필요에 따라 체크리스트로 적고, 미완료 항목은 체크하지 않습니다. 체크 표시는 실제 테스트·서명 증거를 대체하지 않습니다. 미완성 PR은 draft로 유지하고 필수 검증 실패·미실행 상태에서는 ready/병합하지 않습니다.
- 이모지·토큰·비밀키·패스프레이즈·개인정보를 넣지 않습니다. 긴 로그는 공개 가능한 증거 링크로 대체합니다. 비공개 취약점·개인정보를 일반 이슈 본문에 공개하지 않습니다.
- 이슈 → PR → 릴리스가 서로 추적되도록 링크합니다. 실제 해결하는 이슈에만 `Fixes`/`Closes`를 쓰고, 관련성만 있으면 `Refs`를 씁니다. 다른 저장소의 이슈는 전체 URL을 씁니다.
- 실제 검증과 계획, mock과 실제 백엔드, 미배포와 배포 성공을 구분합니다. 버전 manifest와 lockfile 동기화·전체 frontend 게이트 등 기존 품질 기준은 줄이지 않습니다.
- 포인터 PR에는 서비스별 이전 SHA → 릴리스 SHA, 서브모듈 PR·Release 링크, 태그 및 `origin/main` 도달 가능성을 적습니다. 배포 시 `agent_memories/`와 인덱스·지침·문서 등 루트 저장소의 모든 변경을 검토하고, 릴리스된 서브모듈 포인터와 같은 서명 커밋에 포함합니다. 루트 변경을 WIP로 남기거나 별도 후속 커밋으로 미루지 않습니다. 비밀정보·무시된 로컬 산출물은 제외하며, 미해결 변경은 완료를 보류합니다. 서비스 소스는 해당 저장소 PR에서 처리하고 미릴리스 HEAD를 포인터에 넣지 않습니다. frontend 단독 배포에도 적용합니다.
- backend/semantic-search는 루트 `main` push, frontend는 자체 `main` push가 배포 트리거입니다. PR의 skipped deploy job은 배포 성공이 아닙니다. 릴리스 발행 자체도 배포 완료 증거가 아닙니다.
- 작업 위치와 게시 후 정리는 [AGENTS.md의 기본 작업트리 규칙](../AGENTS.md#working-checkout-and-completion)을 따릅니다. 기본적으로 현재 체크아웃에서 작업하고 커밋·푸시한 내용은 그곳에도 반영해 clean 상태로 마무리합니다. 기존 작업트리의 별도 보존은 사용자가 명시적으로 요청한 경우에만 하며, 별도 게시 worktree만 clean인 상태를 완료로 보고하지 않습니다. 미게시 변경은 제자리에서 이어받고 임의로 폐기하지 않습니다.
- 배포 후에는 [AGENTS.md Step 7](../AGENTS.md#mandatory-deployment--release-workflow)에 따라 추적된 `./tools/check-deployment-worktrees.sh`를 실행합니다. 에이전트가 임의로 검사 루프나 대상 목록을 다시 만들지 않습니다. 스크립트가 루트·모든 서브모듈·무시된 독립 저장소와 각각의 모든 로컬 워크트리를 자동 탐색하며, 종료 코드 0과 `RESULT CLEAN`일 때만 통과합니다. 명령·종료 코드·전체 경로/HEAD/결과 출력을 완료 보고에 남깁니다. 배포 후 새로 작성한 검증 메모도 서명된 루트 후속 PR로 반영한 뒤 전체 검사를 반복합니다. 미게시 작업을 reset·clean·stash·삭제로 숨기지 않으며, dirty 경로나 검사 오류가 남으면 배포 작업을 완료로 보고하지 않습니다.
- 병합/발행 전에는 확인 계획과 `미배포` 상태를 씁니다. 배포 후 같은 항목에 실제 push run·배포 ID·SHA·확인 결과를 갱신하고 다시 검사합니다. 롤백에는 복구 버전/SHA·명령과 데이터/마이그레이션 복구 한계를 구분합니다.

### PR을 짧고 구체적으로 쓰기

- **요약은 문제와 결과부터 씁니다.** 짧은 한 문단이나 1~3개 항목으로 시작합니다. 별도 배경 섹션에서 같은 이유를 반복하지 않습니다. 관련 이슈가 있으면 연결하고, 없으면 이슈를 만들지 않은 사유를 쓰지 않습니다.
- **diff를 다시 나열하지 않습니다.** 파일명·함수명 목록보다 리뷰어가 알아야 할 동작과 설계 이유를 씁니다. 중요 변경이 많으면 `변경 사항`을 추가하되 요약과 중복하지 않습니다.
- **검증은 근거를 남깁니다.** 로컬 검증은 명령·결과와 검증한 커밋을, CI는 해당 커밋의 실행 링크를 적습니다. 실패·미실행, mock과 실서비스의 차이는 숨기지 않습니다. 긴 로그·데이터 해시·표본별 수치·서명 검증 기록은 추적 가능한 문서나 CI에 두고 링크합니다. 공개할 수 있는 자료만 연결합니다.
- **위험과 남은 작업은 직접 씁니다.** 호환성 변경, 데이터 손실 가능성, 마이그레이션, 배포 순서·롤백의 제약이 있으면 짧게 적습니다. Draft에는 지금 막힌 일이나 검토할 질문만 남깁니다. 일반적인 병합·릴리스 절차와 변경하지 않은 API·DB·설정·의존성 목록은 반복하지 않습니다.
- **작업 보고체를 피합니다.** “사용자가 요청했습니다”, “별도 선행 이슈를 만들지 않고”, “성공을 주장하지 않습니다”, “범위로 축소해서 설명하지 않습니다” 같은 작성 경위·자기평가 대신 관찰한 사실을 씁니다. 예: “Web Push provider는 mock으로 검증했습니다. 실서비스 발송은 미검증입니다.”
- **강조와 나열을 줄입니다.** 문장 전체를 굵게 쓰거나 `검토 → 수렴 → 개선 → 재검증`처럼 절차를 늘어놓지 않습니다. `원문·이벤트·상세·해시·revision` 같은 긴 병렬 목록은 “변경 이력은 그대로 저장합니다”처럼 핵심 불변식으로 씁니다. 정확한 필드명이 리뷰에 필요하면 그대로 남깁니다.
- **분량보다 정보 보존을 우선합니다.** 보통 한 화면에서 문제·변경·검증을 파악할 수 있게 씁니다. 복잡한 변경은 더 길어도 되며, 줄이기 위해 위험·실패·검증 한계를 빼지 않습니다. 서명·버전·품질 게이트 의무는 그대로이며 본문에 절차를 복사하는 것으로 대신하지 않습니다.

에이전트 작성 지시문:

```text
실제 diff와 검증 근거를 읽고 PR 본문을 한국어로 작성한다.
요약은 문제와 동작 변화만 짧은 한 문단 또는 1~3개 항목으로 쓴다.
검증에는 명령·결과·검증 커밋 또는 CI 링크와 실패·미실행 항목을 적는다.
리뷰에 필요한 위험·이전/롤백 제약·Draft의 남은 작업만 추가한다.
중복 배경, 작업 경위, 자기평가, 변경하지 않은 시스템 목록, 일반 절차와 확인 서약은 뺀다.
긴 근거는 공개 가능한 추적 문서에 연결하고, 원문에 없는 사실이나 실행 결과를 만들지 않는다.
```

## 작성·검사·제출·재조회

1. 대상 저장소·기준 브랜치·diff 또는 이슈 증상을 확인하고 문서별 원본을 복사합니다. PR과 루트 포인터 PR에는 별도 파일을 사용합니다.
2. 실제 증거로 본문을 채우고 아래 통합 검사기로 **제목과 본문 모두** 검사합니다. 이슈/릴리스도 같은 순서를 따릅니다.
3. PR/이슈는 `--body-file`, 릴리스는 `--notes-file`로만 전달합니다. 자유 형식 `--body`/`--notes`, `--fill*`, `--generate-notes`, `--notes-from-tag`로 최종 양식을 대체하지 않습니다. 자동 생성 노트는 작성 참고자료로만 사용합니다.
4. 제출·수정 직후 저장된 제목과 본문을 한 번에 재조회해 검사합니다. API 실패가 빈 본문 검사로 이어지지 않도록 `&&`로 연결합니다. 변경 후, PR 병합 전, 릴리스 발행 전에도 최신 SHA·증거를 다시 대조합니다.

아래 예시는 **루트 체크아웃에서 시작**합니다. `REPO`, `TITLE`, `BRANCH`, `NUMBER`, `TAG`, `RELEASE_SHA`는 작업에 맞게 지정합니다. 명령 블록은 실제 게시 요청이 있을 때만 실행하며, 규정 정리만으로 원격 객체를 생성하지 않습니다.

```bash
LAWCAST_ROOT="$(git rev-parse --show-toplevel)"
CHECKER="$LAWCAST_ROOT/tools/check-publication.py"
BODY="$(mktemp -t lawcast-publication.XXXXXX)"
SAVED="$(mktemp -t lawcast-publication-saved.XXXXXX)"
```

### PR

```bash
cp "$LAWCAST_ROOT/.github/pull_request_template.md" "$BODY"
# Fill BODY from the actual diff and verification evidence.
python3 "$CHECKER" --kind pr --title "$TITLE" "$BODY" &&
  gh pr create --repo "$REPO" --base main --head "$BRANCH" --title "$TITLE" --body-file "$BODY"
# Set NUMBER from the created PR. Use the same validation before editing.
# gh pr edit "$NUMBER" --repo "$REPO" --title "$TITLE" --body-file "$BODY"
gh pr view "$NUMBER" --repo "$REPO" --json title,body --jq '{pull_request: .}' > "$SAVED" &&
  python3 "$CHECKER" --event-file "$SAVED"
gh pr view "$NUMBER" --repo "$REPO" --json headRefOid,baseRefName,url
```

### 이슈

```bash
python3 - "$LAWCAST_ROOT/.github/ISSUE_TEMPLATE/standard.md" "$BODY" <<'PY'
from pathlib import Path
import sys
text = Path(sys.argv[1]).read_text(encoding='utf-8')
Path(sys.argv[2]).write_text(text.split('---\n', 2)[2].lstrip(), encoding='utf-8')
PY
# Fill BODY with the report, proposal or question and acceptance criteria.
python3 "$CHECKER" --kind issue --title "$TITLE" "$BODY" &&
  gh issue create --repo "$REPO" --title "$TITLE" --body-file "$BODY"
# gh issue edit "$NUMBER" --repo "$REPO" --title "$TITLE" --body-file "$BODY"
gh issue view "$NUMBER" --repo "$REPO" --json title,body --jq '{issue: .}' > "$SAVED" &&
  python3 "$CHECKER" --event-file "$SAVED"
```

### 릴리스

버전 위치는 frontend/backend/frontend-mcp의 `package.json`, semantic-search의 `pyproject.toml`입니다. AGENTS.md의 릴리스 순서에서 병합된 정확한 SHA를 선택하고, 다음 서명 절차를 완료한 후 발행합니다.

```bash
cp "$LAWCAST_ROOT/.github/release_template.md" "$BODY"
# Fill BODY with merged PRs, the release SHA, signature evidence and deployment status.
python3 "$CHECKER" --kind release --title "$TAG" --tag "$TAG" "$BODY" &&
  gh release create "$TAG" --repo "$REPO" --verify-tag --title "$TAG" --notes-file "$BODY"
# gh release edit "$TAG" --repo "$REPO" --title "$TAG" --notes-file "$BODY"
gh release view "$TAG" --repo "$REPO" --json name,body,tagName \
  --jq '{release: {name: .name, body: .body, tag_name: .tagName}}' > "$SAVED" &&
  python3 "$CHECKER" --event-file "$SAVED"
```

draft 릴리스도 발행 직전 같은 검사를 수행합니다. `--verify-tag`는 원격 태그의 **존재**만 확인하며, PGP 서명·서명자·대상 SHA 확인을 대신하지 않습니다.

## OpenPGP 서명 기준

### 유지보수자 공개키

| 항목 | 승인된 값 |
| --- | --- |
| 공개키 파일 | [maintainer.asc](keys/maintainer.asc) — 공개 부분만 포함합니다. |
| Primary fingerprint | `9E6D413B62D9507D20BFF5247D8F151D0BBB09A1` |
| 현재 서명 subkey fingerprint | `04B8807C90356AD507038C9B5833CA6C4D52602A` |

이 전체 primary fingerprint가 유지보수자 식별 기준입니다. `user.signingkey`, 짧은 key ID, UID 문자열 또는 GitHub Verified 배지만으로 키 소유자를 승인하지 않습니다. 공개키의 유효기간·폐기 상태와 signing subkey가 승인된 primary에 연결되는지 확인합니다. 키 교체·추가·폐기는 소유자의 별도 확인 후 공개키와 기록을 함께 갱신합니다. 비밀키·패스프레이즈·ownertrust 설정은 저장소에 넣지 않습니다.

```bash
MAINTAINER_PRIMARY_FINGERPRINT=9E6D413B62D9507D20BFF5247D8F151D0BBB09A1
# Inspect the public file and compare its full fingerprint before importing it.
gpg --show-keys --with-colons --fingerprint --fingerprint "$LAWCAST_ROOT/docs/keys/maintainer.asc"
gpg --import "$LAWCAST_ROOT/docs/keys/maintainer.asc"
# An unset gpg.format defaults to openpgp; configuration is not proof of identity.
git config --show-origin --get user.signingkey
git config --show-origin --get gpg.format
```

### 작성자별 커밋 서명

- **유지보수자 작성 커밋:** 위 유지보수자 키로 `git commit -S`를 명시하고 서명과 전체 primary fingerprint를 검증합니다.
- **외부 기여자 작성 커밋:** 기여자 자신의 키로 서명해야 합니다. 유지보수자는 기여자를 대신해 서명하거나 재서명하지 않습니다. 공개키의 소유자를 확인하고 커밋별 예상 primary fingerprint, 실제 signing/primary fingerprint 및 검증 결과를 검증 기록에 남겨 PR에서 연결합니다. 임의의 유효한 키나 UID 문자열만으로 작성자 일치를 판단하지 않습니다.
- 서명 누락·만료·폐기·불일치가 있으면 기여자가 자신의 PR 브랜치에서 정정·재서명한 새 SHA를 제출하고 다시 검증합니다. 유지보수자 서명으로 기여자 커밋을 대체하거나 검증을 생략하지 않습니다.
- 병합할 때 외부 기여분의 원본 SHA와 서명을 보존합니다. 충돌 해결은 유지보수자가 서명하는 병합 커밋에 남깁니다. 원본 커밋을 squash·rebase-and-merge·cherry-pick으로 바꾸어 병합하지 않습니다.
- amend 등으로 작성 커밋이 바뀌면 실제 작성자의 새 서명이 필요하며 이전 SHA의 CI·서명 결과를 새 SHA의 근거로 쓰지 않습니다. `Signed-off-by`는 DCO 표기이며 PGP 서명이 아닙니다. SSH/S/MIME 서명은 이 OpenPGP 요건의 대체가 아닙니다.
- **GitHub 플랫폼 서명 예외를 폐지**합니다. 새 main 병합 커밋과 릴리스 태그는 유지보수자 키로 서명합니다. 기존 이력을 소급해서 재작성하지 않습니다. 과거에 승인된 병합·태그는 당시의 근거를 보존합니다.

```bash
# Authored commits use the actual author's approved primary fingerprint.
git -c gpg.format=openpgp commit -S"$AUTHOR_PRIMARY_FINGERPRINT" -m "$COMMIT_TITLE"
git -c gpg.format=openpgp verify-commit "$COMMIT_SHA"
test "$(git log -1 --format=%GP "$COMMIT_SHA")" = "$AUTHOR_PRIMARY_FINGERPRINT"
git log -1 --format='%H %G? %GF %GP' "$COMMIT_SHA"
```

### 서명된 3-way 병합과 이력 확인

PR은 **Merge (3-way / `--no-ff`)** 방식만 사용합니다. fast-forward가 가능해도 두 부모를 갖는 병합 커밋을 만듭니다. 첫 부모는 병합 직전 `origin/main`, 둘째 부모는 검토·CI가 통과한 정확한 PR head입니다. PR 번호·링크와 head SHA를 병합 메시지에 남기면 first-parent 이력의 병합 시점과 기능 브랜치의 개별 기여를 함께 추적할 수 있습니다.

다음 절차는 대상 저장소에서 검토가 끝난 PR에만 실행합니다. `PR_NUMBER`, `PR_URL`, 영어 Conventional Commits 형식의 `MERGE_TITLE`, 위 유지보수자 fingerprint를 먼저 지정합니다. 작업 트리가 깨끗하고 리뷰·필수 CI·버전/의존성 선행 조건이 충족되어야 합니다. 로컬 `main`/`dev`를 원격과 맞추는 `--ff-only` 동기화는 PR 병합과 구분합니다.

```bash
set -e
test -z "$(git status --porcelain)"
git fetch origin main
BASE_SHA=$(git rev-parse origin/main)
git fetch origin "pull/$PR_NUMBER/head"
PR_HEAD_SHA=$(git rev-parse FETCH_HEAD)
test "$PR_HEAD_SHA" = "$(gh pr view "$PR_NUMBER" --json headRefOid --jq .headRefOid)"
gh pr checks "$PR_NUMBER" --required --watch

# Verify every original commit and match its primary fingerprint to its author.
for commit in $(git rev-list --reverse "$BASE_SHA..$PR_HEAD_SHA"); do
  git -c gpg.format=openpgp verify-commit "$commit"
  git log -1 --format='%H %G? %GF %GP' "$commit"
done
# Review the per-author fingerprint record before continuing; cryptographic validity alone is insufficient.
git switch main
git merge --ff-only origin/main
test "$(git rev-parse HEAD)" = "$BASE_SHA"
git merge --no-ff --no-commit "$PR_HEAD_SHA"
# Conflicts stop this procedure. Resolve, stage and review the merged tree before resuming.
test -z "$(git ls-files -u)"
git diff --check
git diff --cached --check
# Run the owning quality gates on this exact merged tree, including test:e2e:all for frontend changes.
# A missing merge hook does not waive the gates. Never bypass branch protection or required checks.
git -c gpg.format=openpgp commit -S"$MAINTAINER_PRIMARY_FINGERPRINT" \
  -m "$MERGE_TITLE (#$PR_NUMBER)" -m "PR: $PR_URL" -m "Base: $BASE_SHA" -m "Head: $PR_HEAD_SHA"
MERGE_SHA=$(git rev-parse HEAD)
git -c gpg.format=openpgp verify-commit "$MERGE_SHA"
test "$(git log -1 --format=%GP "$MERGE_SHA")" = "$MAINTAINER_PRIMARY_FINGERPRINT"
test "$(git show -s --format=%P "$MERGE_SHA")" = "$BASE_SHA $PR_HEAD_SHA"
# Recheck the remote base and reviewed head to reject concurrent updates.
test "$(git ls-remote origin refs/heads/main | cut -f1)" = "$BASE_SHA"
test "$PR_HEAD_SHA" = "$(gh pr view "$PR_NUMBER" --json headRefOid --jq .headRefOid)"
git push origin "$MERGE_SHA:refs/heads/main"
test "$(git ls-remote origin refs/heads/main | cut -f1)" = "$MERGE_SHA"
git log --first-parent --merges --format='%h %cI %s' origin/main
git log --graph --decorate --oneline origin/main
```

검증·CI·push가 실패하면 중단하고 현재 원격 상태부터 다시 확인합니다. 보호 규칙이 서명된 병합 후보의 별도 CI·승인을 요구하면 승인된 후보 검토 절차를 완료하며, 강제 push나 보호 규칙 해제로 우회하지 않습니다. GitHub 웹/CLI가 생성한 플랫폼 서명만으로 유지보수자 병합 서명을 대체하지 않습니다. 원격 객체 SHA와 로컬에서 검증한 SHA가 같음을 확인한 뒤 병합 완료로 기록합니다.

병합 뒤 merge SHA, 두 부모 SHA, 유지보수자 signing/primary fingerprint와 검증 결과를 검증 기록에 남기고 PR에서 연결합니다. `dev`, 공유 브랜치, 다른 PR의 기준 브랜치는 삭제하지 않습니다. 단기 기능 브랜치 삭제는 원격 병합 확인 후 별도 승인된 대상에만 적용합니다. 저장소의 실제 merge-method/branch-protection 설정 변경은 별도 관리 작업이며 이 문서 편집만으로 변경되지 않습니다.

### 서명된 릴리스 태그

아래 명령은 **해당 서브모듈**에서 실행합니다. manifest 버전·기존 로컬/원격 태그 충돌·승인된 키·검증된 병합 SHA를 먼저 확인합니다. 태그가 이미 존재하면 강제 덮어쓰거나 삭제하지 말고 기존 객체와 서명을 검증합니다. 기존 릴리스에 소급해서 태그를 재생성하지 않습니다.

```bash
git fetch origin main
git merge-base --is-ancestor "$RELEASE_SHA" origin/main &&
  git -c gpg.format=openpgp tag -s -u "$MAINTAINER_PRIMARY_FINGERPRINT" \
    "$TAG" "$RELEASE_SHA" -m "$TAG" &&
  git -c gpg.format=openpgp verify-tag "$TAG" &&
  test "$(git rev-parse "$TAG^{commit}")" = "$RELEASE_SHA"
# Inspect verify-tag --raw: match the VALIDSIG signing and primary fingerprints.
git -c gpg.format=openpgp verify-tag --raw "$TAG"
# Push only after the approved fingerprint and exact target SHA are confirmed.
git push origin "refs/tags/$TAG"
test "$(git ls-remote origin "refs/tags/$TAG" | cut -f1)" = "$(git rev-parse "$TAG")"
```

태그 생성 시 지정한 키와 `verify-tag --raw`의 `VALIDSIG` primary fingerprint가 승인값과 일치하는지 확인하고 기록합니다. 원격 태그 객체 ID가 로컬의 검증된 signed tag와 같아야 합니다. 릴리스 본문에는 태그·대상 SHA·primary/signing fingerprint·검증 결과를 기록합니다. 서명은 릴리스 아티팩트 전체나 변경 가능한 노트의 서명을 뜻하지 않습니다.

## 검사 범위와 적용 상태

[통합 검사기](../tools/check-publication.py)는 문서 종류별 제목, 릴리스 제목/태그 일치, 빈 내용·기본 작성용 문구·이모지를 검사합니다. PR은 첫 항목 `요약`과 필수 `검증`, 중복 섹션 여부를 검사하며 선택 섹션의 이름·순서나 체크리스트 완료를 강제하지 않습니다. 이슈·릴리스의 고정 항목·순서·완료 체크리스트 검사는 유지합니다. 서명·manifest 버전·실제 테스트 실행·증거 최신성·배포 성공은 검사하지 않으며 별도 확인이 필수입니다. 기존 `check-pr-body.py`는 PR 본문만 검사하던 호출의 호환용으로 남기며 새 작성/병합 절차의 대체 수단으로 사용하지 않습니다.

[루트 workflow](../.github/workflows/pr-body.yml)는 main 대상 PR 이벤트와 이슈 생성/수정/재오픈, 릴리스 발행/수정 이벤트에서 검사하도록 정의했습니다. 이벤트 JSON을 데이터 파일로 읽으며 셸에 본문을 삽입하지 않습니다. 이슈·릴리스 이벤트 검사는 게시 후 탐지이지 게시 전 차단이 아닙니다. PR도 branch protection의 required check 지정 없이 병합 차단을 보장하지 않습니다.

이 지침을 편집하는 것만으로 submodule workflow, branch protection, 로컬/원격 키 설정이 바뀌지는 않습니다. 서브모듈에는 로컬 검사와 저장된 제목/본문 재조회 의무를 적용하며 자동 CI 상속을 가정하지 않습니다. 원격 검증 결과는 실제 실행을 확인한 경우에만 기록합니다.

## 근거와 재사용 지시문

제목·서명 규정은 2026-12-02, PR 작성 지침은 2026-12-12에 확인한 근거입니다. LawCast의 타입 목록·100자 제한·문서별 항목·서명 의무는 프로젝트 결정이며 아래 프로젝트의 공통 의무라고 주장하지 않습니다.

- [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/): type/scope/breaking change 구조를 참고했습니다.
- [Rails PR 템플릿](https://github.com/rails/rails/blob/main/.github/pull_request_template.md): 변경 내용·동기를 설명하고 오타 수정처럼 작은 변경은 템플릿을 생략할 수 있게 합니다. 필요한 내용만 남기는 기준을 참고했습니다.
- [PyTorch PR 템플릿](https://github.com/pytorch/pytorch/blob/main/.github/PULL_REQUEST_TEMPLATE.md): 설계 논의는 이슈로 연결하고 요약은 한 문단 이내로 권합니다. 제출 전 체크리스트는 삭제하도록 안내합니다. 사람만 요약을 작성하도록 하는 정책은 PyTorch 고유 규칙이며 LawCast에 그대로 도입하지 않습니다.
- [Rust PR 템플릿](https://github.com/rust-lang/rust/blob/main/.github/pull_request_template.md): 관련 추적 이슈가 없으면 해당 안내를 무시할 수 있습니다. 이슈 부재 사유를 강제하지 않는 기준을 참고했습니다.
- [Kubernetes PR 가이드](https://github.com/kubernetes/community/blob/master/contributors/guide/pull-requests.md#commit-message-guidelines): 커밋 메시지에 무엇을 왜 바꿨는지 남기도록 권합니다. 변경 이유를 남기는 원칙을 참고했습니다. 프로젝트별 Draft·병합 방식·AI 사용 정책은 각 프로젝트에 속하며 LawCast의 기존 승인·서명 절차를 대체하지 않습니다.
- [GitHub 서명 검증](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification): 서명과 signoff, 여러 서명 방식과 Verified 상태를 구분합니다.
- [Git tag 문서](https://git-scm.com/docs/git-tag), [gh release create](https://cli.github.com/manual/gh_release_create): signed tag 생성·검증 및 기존 태그로 릴리스를 만드는 절차의 근거입니다.

```text
AGENTS.md와 docs/publication-guidelines.md를 읽고 대상 종류의 공통 템플릿을 복사한다.
PR은 요약·검증을 기본으로 쓰고 리뷰에 필요한 선택 항목만 추가한다. 이슈·릴리스는 고정 항목·체크리스트를 지킨다. 실제 diff/증상/릴리스 증거로 작성한다.
제목·본문 검사 → 파일로 제출/수정 → 저장된 제목·본문 재조회 검사를 수행한다.
작성 커밋은 실제 작성자 자신의 승인된 OpenPGP 키로 서명·검증한다.
원본 기여자 커밋을 보존하며 main에는 유지보수자 키로 서명한 두 부모의 --no-ff 병합 커밋을 남긴다.
GitHub 플랫폼 서명은 유지보수자 병합 서명의 대체가 아니다.
최신 SHA·버전·서명자·품질 게이트·배포 상태·롤백 근거를 확인한 후 완료를 보고한다.
```
