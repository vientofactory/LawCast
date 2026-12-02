# 제목·본문·PGP 서명 통합 규정

## 적용 범위와 원본

루트와 backend, frontend, semantic-search, frontend-mcp의 이슈·PR·릴리스에 적용합니다. 기존 문서와 충돌하면 [AGENTS.md](../AGENTS.md)의 프로젝트 규칙 및 이 문서를 기준으로 작성 예시를 고칩니다. 서비스 배포 순서·품질 게이트는 AGENTS.md를 그대로 따릅니다.

| 대상 | 제목 | 본문 원본 | 서명 |
| --- | --- | --- | --- |
| 이슈 | `bug(scope): 증상` 등 | [이슈 템플릿](../.github/ISSUE_TEMPLATE/standard.md) | Git 객체가 아니므로 PGP 서명 대상이 아닙니다. |
| PR | `fix(scope): 변경 결과` 등 | [PR 템플릿](../.github/pull_request_template.md) | 본문이 아닌 작성 커밋을 유지보수자 PGP로 서명합니다. |
| 릴리스 | 태그와 같은 `backend-vX.Y.Z` 등 | [릴리스 템플릿](../.github/release_template.md) | 릴리스 대상의 annotated tag를 유지보수자 PGP로 서명합니다. |
| 작성 커밋 | Conventional Commits, 영어 요약 | 이유·핵심 변경·검증, 필요한 이슈/PR 참조 | `git commit -S`가 필수입니다. |
| GitHub squash 커밋 | PR 제목의 의미와 Conventional Commits 형식 유지 | 실제 변경·원본 PR 참조, 중복 체크리스트나 작업 로그 제외 | 아래의 한정된 GitHub Verified 예외를 적용합니다. |

루트 공통 템플릿은 다른 저장소에 자동 상속되지 않습니다. 모든 서브모듈 작업은 루트의 원본을 파일로 복사해 사용합니다. 이슈 템플릿의 YAML front matter는 GitHub 양식 메타데이터이므로 CLI 제출 시 제거합니다. 릴리스 템플릿은 GitHub 자동 채움 기능이 아니라 `--notes-file`로 전달할 원본입니다. 중복 원본이나 작업별 임의 양식을 만들지 않습니다.

## 제목 규칙

- 제목은 앞뒤 공백·개행·제어문자·이모지 없이 1~100자로 씁니다. `TODO`, `TBD`, `작성 필요`를 요약으로 남기지 않습니다.
- 이슈·PR 제목과 본문은 한국어를 기본으로 합니다. 기술명·명령·URL·버전·실제 출력은 원문을 유지합니다. 커밋 메시지는 기존 이력과 일관되게 영어로 씁니다.
- PR/커밋: `type(scope)!: 요약`. `scope`와 `!`는 선택 사항입니다. type은 `feat`, `fix`, `docs`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert` 중 하나입니다. scope는 소문자 영문·숫자·하이픈으로 쓰며 첫 글자는 영문·숫자입니다. `!`는 실제 breaking change에만 사용하고 본문에 영향·이전 방법을 적습니다.
- 이슈: `type(scope): 요약`. type은 `bug`, `feature`, `question`, `docs`, `maintenance`입니다. 이슈에는 변경 완료나 해결을 미리 단정하지 않습니다. scope 규칙은 PR과 같고 `!`는 사용하지 않습니다.
- 릴리스: `<service>-vX.Y.Z`만 사용합니다. service는 `backend`, `frontend`, `semantic-search`, `frontend-mcp`입니다. 제목=태그=해당 manifest 버전이어야 합니다. 현재 규정은 안정 버전이며 prerelease는 별도 명명 규정 승인 후 도입합니다. 루트 포인터 PR은 서비스 릴리스를 새로 만들지 않습니다.
- 예: `bug(notification): 인용 알림이 중복 표시됨`, `fix(notification): 중복 인용 알림 방지`, `chore(release): backend-v3.2.13 포인터 갱신`, `backend-v3.2.13`.
- 제목에 작업 세션명·날짜·검증 완료 문구를 붙이지 않습니다. 세부 근거는 본문에 둡니다. PR 제목 변경 후 squash 메시지도 다시 확인합니다.

## 본문 규칙

원본의 `##` 제목·순서·체크리스트 문구를 유지합니다. 상세 내용은 해당 항목 안에 목록·표·코드 블록·`###` 소제목으로 적습니다. 별도 서문·후기를 덧붙이지 않습니다.

| 대상 | 고정 항목 순서 | 내용 기준 |
| --- | --- | --- |
| 이슈 | 요약 → 배경 및 관련 링크 → 재현 또는 제안 → 완료 조건 → 영향 및 참고 자료 → 체크리스트 | 버그는 버전·환경·재현 단계·기대/실제 결과, 제안은 필요성·접근안, 질문은 맥락·확인 내용을 적습니다. 완료 조건은 관찰 가능하게 씁니다. |
| PR | 요약 → 배경 및 관련 이슈 → 변경 사항 → 검증 → 호환성 및 위험 → 배포 및 롤백 → 체크리스트 | 실제 diff, 유지한 동작, 검증 SHA·명령·환경·결과, 미실행·실패, API/DB/설정/의존성 영향, 배포 순서와 롤백을 적습니다. |
| 릴리스 | 요약 → 변경 사항 및 관련 PR → 호환성 및 업그레이드 → 검증 및 배포 상태 → 서명 및 출처 → 알려진 문제 및 롤백 → 체크리스트 | 사용자/운영자 영향, 병합 PR·이전 버전 비교 링크, manifest 버전·태그·대상 SHA, 서명 검증 근거, 배포 상태와 복구 한계를 적습니다. |

- 빈 항목·안내 주석·단독 `N/A`·`없음`·`해당 없음`·`TODO`·`TBD`를 남기지 않습니다. `해당 없음: 문서 전용 변경이며 API·DB·런타임 설정을 유지합니다.`처럼 이유를 씁니다.
- 확인한 체크리스트만 체크합니다. 체크 표시는 실제 테스트·서명 증거를 대체하지 않습니다. 미완성 PR은 draft로 유지하고 필수 검증 실패·미실행 상태에서는 ready/병합하지 않습니다.
- 이모지·토큰·비밀키·패스프레이즈·개인정보를 넣지 않습니다. 긴 로그는 공개 가능한 증거 링크로 대체합니다. 비공개 취약점·개인정보를 일반 이슈 본문에 공개하지 않습니다.
- 이슈 → PR → 릴리스가 서로 추적되도록 링크합니다. 실제 해결하는 이슈에만 `Fixes`/`Closes`를 쓰고, 관련성만 있으면 `Refs`를 씁니다. 다른 저장소의 이슈는 전체 URL을 씁니다.
- 실제 검증과 계획, mock과 실제 백엔드, 미배포와 배포 성공을 구분합니다. 버전 manifest와 lockfile 동기화·전체 frontend 게이트 등 기존 품질 기준은 줄이지 않습니다.
- 포인터 PR에는 서비스별 이전 SHA → 릴리스 SHA, 서브모듈 PR·Release 링크, 태그 및 `origin/main` 도달 가능성을 적습니다. 관련 없는 WIP를 포함하지 않습니다.
- backend/semantic-search는 루트 `main` push, frontend는 자체 `main` push가 배포 트리거입니다. PR의 skipped deploy job은 배포 성공이 아닙니다. 릴리스 발행 자체도 배포 완료 증거가 아닙니다.
- 병합/발행 전에는 확인 계획과 `미배포` 상태를 씁니다. 배포 후 같은 항목에 실제 push run·배포 ID·SHA·확인 결과를 갱신하고 다시 검사합니다. 롤백에는 복구 버전/SHA·명령과 데이터/마이그레이션 복구 한계를 구분합니다.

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

### 서명 대상과 예외

- **작성 커밋:** 유지보수자가 승인한 OpenPGP 키로 `git commit -S`를 명시합니다. `commit.gpgsign=true`만 믿고 플래그를 생략하지 않습니다. amend·rebase·cherry-pick으로 커밋 SHA가 바뀌면 새 커밋도 서명하고 다시 검증합니다.
- **릴리스 태그:** 유지보수자 PGP로 서명된 annotated tag만 새 릴리스에 사용합니다. lightweight tag, unsigned annotated tag, GitHub CLI가 자동 생성한 태그는 이 요건을 충족하지 않습니다.
- **GitHub squash 커밋의 한정 예외:** 2026-12-02 사용자 승인에 따라 GitHub가 squash 병합으로 생성한 최종 커밋은 GitHub 플랫폼의 Verified 서명을 허용합니다. 원본 작성 커밋과 릴리스 태그의 유지보수자 PGP 의무는 유지합니다. 이 예외를 로컬 unsigned 커밋, 임의 외부 키, SSH/S/MIME 서명 허용으로 확대하지 않습니다.
- squash는 새 SHA와 새 서명을 만듭니다. 원본 커밋의 PGP 서명이 최종 squash 커밋으로 보존된다고 쓰지 않습니다. 최종 SHA·GitHub 서명 출처를 별도로 기록하고, 그 SHA를 가리키는 릴리스 태그는 다시 유지보수자 PGP로 서명합니다.
- GitHub Verified는 서명자 종류를 구분한 후 판단합니다. 단순 배지나 `Good signature` 출력만으로 유지보수자 fingerprint 일치를 주장하지 않습니다. 서명 성공은 CI 성공·코드 리뷰·배포 성공과도 별개입니다.
- `git commit -s`/`Signed-off-by`는 DCO 표기이며 `-S`의 암호학적 서명이 아닙니다. 이슈·PR·릴리스 본문은 수정 가능한 GitHub 텍스트이므로 커밋/태그 서명으로 본문까지 보호된다고 주장하지 않습니다.

### 키 선택과 검증

승인된 **전체 primary fingerprint**를 별도 신뢰 경로로 확인합니다. `user.signingkey` 값이나 짧은 key ID를 승인 근거로 삼지 않습니다. 서명 subkey를 사용하는 경우 signing fingerprint와 primary fingerprint를 함께 기록하고 승인된 primary로 연결되는지 확인합니다. 임의 키 생성·신뢰 설정·키 변경은 하지 않습니다. 비밀키와 패스프레이즈는 터미널 인자·로그·본문에 남기지 않습니다.

```bash
# Inspect effective settings; an unset gpg.format defaults to openpgp.
git config --show-origin --get user.signingkey
git config --show-origin --get commit.gpgsign
git config --show-origin --get gpg.format
# Confirm the approved public key and any signing subkeys; never export secret keys.
gpg --list-keys --with-colons --fingerprint --fingerprint "$APPROVED_PRIMARY_FINGERPRINT"
# Run in the owning repository after its required quality gates.
git -c gpg.format=openpgp commit -S"$APPROVED_PRIMARY_FINGERPRINT" -m "$COMMIT_TITLE"
git -c gpg.format=openpgp verify-commit "$COMMIT_SHA" &&
  test "$(git log -1 --format=%GP "$COMMIT_SHA")" = "$APPROVED_PRIMARY_FINGERPRINT"
git log -1 --format='%H %G? %GF %GP' "$COMMIT_SHA"
```

원본 작성 커밋은 `origin/main..HEAD` 범위에서 각각 검증합니다. 서명 없음·검증 실패·알 수 없는 키·만료·폐기·fingerprint 불일치는 성공으로 기록하지 않습니다. 키 문제를 우회하려고 `--no-gpg-sign`을 쓰거나 미서명 커밋을 push하지 않습니다. 키 갱신/교체가 필요하면 유지보수자 확인을 먼저 받습니다.

GitHub squash 결과는 병합 후 다음 API에서 정확한 SHA와 `commit.verification.verified=true`, `reason=valid`, GitHub 생성 서명 및 committer 출처를 확인합니다. 검증되지 않은 결과에 태그를 붙여 릴리스하지 않습니다.

```bash
gh api "repos/$REPO/commits/$MERGE_SHA" \
  --jq '{sha, committer: .committer.login, verification: .commit.verification}'
```

### 서명된 릴리스 태그

아래 명령은 **해당 서브모듈**에서 실행합니다. manifest 버전·기존 로컬/원격 태그 충돌·승인된 키·검증된 병합 SHA를 먼저 확인합니다. 태그가 이미 존재하면 강제 덮어쓰거나 삭제하지 말고 기존 객체와 서명을 검증합니다. 기존 릴리스에 소급해서 태그를 재생성하지 않습니다.

```bash
git fetch origin main
git merge-base --is-ancestor "$RELEASE_SHA" origin/main &&
  git -c gpg.format=openpgp tag -s -u "$APPROVED_PRIMARY_FINGERPRINT" \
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

[통합 검사기](../tools/check-publication.py)는 문서 종류별 제목, 릴리스 제목/태그 일치, 고정 항목·순서·빈 내용·기본 작성용 문구·체크리스트·이모지를 검사합니다. 서명·manifest 버전·실제 테스트 실행·증거 최신성·배포 성공은 검사하지 않으며 별도 확인이 필수입니다. 기존 `check-pr-body.py`는 PR 본문만 검사하던 호출의 호환용으로 남기며 새 작성/병합 절차의 대체 수단으로 사용하지 않습니다.

[루트 workflow](../.github/workflows/pr-body.yml)는 main 대상 PR 이벤트와 이슈 생성/수정/재오픈, 릴리스 발행/수정 이벤트에서 검사하도록 정의했습니다. 이벤트 JSON을 데이터 파일로 읽으며 셸에 본문을 삽입하지 않습니다. 이슈·릴리스 이벤트 검사는 게시 후 탐지이지 게시 전 차단이 아닙니다. PR도 branch protection의 required check 지정 없이 병합 차단을 보장하지 않습니다.

이번 규정 정리는 실제 원격 게시·서명·태그 생성·배포, submodule workflow, branch protection, 로컬/원격 키 설정을 변경하지 않습니다. 루트 workflow의 원격 실행을 검증했다고 보고하지 않습니다. 서브모듈에는 로컬 검사와 저장된 제목/본문 재조회 의무를 적용하며 자동 CI 상속을 가정하지 않습니다.

## 근거와 재사용 지시문

2026-12-02에 확인한 근거입니다. LawCast의 타입 목록·100자 제한·문서별 항목·서명 의무는 프로젝트 결정이며 아래 프로젝트의 공통 의무라고 주장하지 않습니다.

- [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/): type/scope/breaking change 구조를 참고했습니다.
- [Kubernetes PR 원본](https://github.com/kubernetes/kubernetes/blob/master/.github/PULL_REQUEST_TEMPLATE.md), [PyTorch PR 원본](https://github.com/pytorch/pytorch/blob/main/.github/PULL_REQUEST_TEMPLATE.md): 이유·관련 이슈·영향 구분과 제출 전 증거 점검을 참고했습니다.
- [GitHub 서명 검증](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification): 서명과 signoff, 여러 서명 방식과 Verified 상태를 구분합니다.
- [Git tag 문서](https://git-scm.com/docs/git-tag), [gh release create](https://cli.github.com/manual/gh_release_create): signed tag 생성·검증 및 기존 태그로 릴리스를 만드는 절차의 근거입니다.

```text
AGENTS.md와 docs/publication-guidelines.md를 읽고 대상 종류의 공통 템플릿을 복사한다.
제목 규칙과 고정 항목·체크리스트를 지키고 실제 diff/증상/릴리스 증거로 작성한다.
제목·본문 검사 → 파일로 제출/수정 → 저장된 제목·본문 재조회 검사를 수행한다.
작성 커밋·릴리스 태그는 승인된 유지보수자 OpenPGP 키로 서명·검증한다.
GitHub 생성 squash 커밋만 GitHub Verified 예외로 구분하고 유지보수자 서명으로 오인하지 않는다.
최신 SHA·버전·서명자·품질 게이트·배포 상태·롤백 근거를 확인한 후 완료를 보고한다.
```
