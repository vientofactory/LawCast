import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
CHECKER = ROOT / 'tools/check-pr-body.py'
spec = importlib.util.spec_from_file_location('pr_body', CHECKER)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)
TEMPLATE = checker.TEMPLATE.read_text(encoding='utf-8')
VALID = TEMPLATE.replace('작성 필요', '- 실제 변경 및 근거: 문서 규정만 변경하며 런타임 영향은 없습니다.').replace('[ ]', '[x]')


class PrBodyTests(unittest.TestCase):
    def test_accepts_complete_template(self):
        self.assertEqual(checker.validate(VALID), [])

    def test_rejects_unfilled_template(self):
        self.assertTrue(checker.validate(TEMPLATE))

    def test_rejects_missing_duplicate_and_reversed_required_sections(self):
        for body in (
            VALID.replace('## 요약', '## Summary'),
            VALID.replace('## 검증', '## 요약'),
            VALID.replace('## 요약', '## SWAP').replace('## 검증', '## 요약').replace('## SWAP', '## 검증'),
            VALID.replace('## 요약', '# 요약'),
            VALID.replace('## 요약', ''),
            VALID.replace('## 검증', '## 변경 사항'),
        ):
            with self.subTest(body=body[:80]):
                self.assertTrue(checker.validate(body))

    def test_accepts_only_required_sections_and_relevant_optional_sections(self):
        self.assertEqual(checker.validate(VALID), [])
        self.assertEqual(checker.validate(VALID + '\n## 주의 사항\n알림 억제 기준을 검토해야 합니다.'), [])
        self.assertEqual(checker.validate(VALID.replace('## 검증', '## 변경 사항\n알림 정책 변경\n\n## 검증')), [])
        self.assertTrue(checker.validate(VALID + '\n## 주의 사항\n'))
        self.assertTrue(checker.validate(VALID + '\n## 주의 사항\nA\n## 주의 사항\nB'))

    def test_accepts_existing_seven_section_pr_bodies(self):
        headings = ('요약', '배경 및 관련 이슈', '변경 사항', '검증', '호환성 및 위험', '배포 및 롤백', '체크리스트')
        body = '\n\n'.join('## ' + heading + '\n검증된 기존 본문입니다.' for heading in headings)
        self.assertEqual(checker.validate(body), [])

    def test_rejects_empty_comment_only_and_placeholder_sections(self):
        sections, _ = checker.parse_body(VALID)
        content = sections[0][1].strip()
        for replacement in ('', '<!-- hidden evidence -->', 'TODO', '- TBD', 'N/A', '해당 없음', '---'):
            with self.subTest(replacement=replacement):
                self.assertTrue(checker.validate(VALID.replace(content, replacement, 1)))

    def test_accepts_explained_non_applicability(self):
        self.assertEqual(checker.validate(VALID.replace('실제 변경 및 근거:', '해당 없음:')), [])

    def test_accepts_honest_incomplete_draft_tasks_without_a_generic_checklist(self):
        body = VALID + '\n## 남은 작업\n- [ ] 운영 표본 검토\n- [x] 로컬 재현'
        self.assertEqual(checker.validate(body), [])

    def test_ignores_commented_and_fenced_fake_headings(self):
        for fence in ('```', '~~~~'):
            body = VALID.replace('## 요약', f'<!-- ## fake -->\n## 요약\n\n{fence}text\n## fake\n{fence}')
            self.assertEqual(checker.validate(body), [])
        self.assertTrue(checker.validate('```md\n' + VALID + '\n```'))

    def test_rejects_preamble_and_unclosed_fence(self):
        self.assertTrue(checker.validate('Free-form summary\n' + VALID))
        self.assertTrue(checker.validate(VALID + '\n```'))

    def test_accepts_bom_crlf_and_nested_headings(self):
        self.assertEqual(checker.validate('\ufeff' + VALID.replace('\n', '\r\n')), [])
        self.assertEqual(checker.validate(VALID.replace('## 요약', '## 요약\n\n### 세부 내용')), [])

    def run_cli(self, data, event=False):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'input'
            path.write_text(data, encoding='utf-8')
            args = ['--event-file', str(path)] if event else [str(path)]
            return subprocess.run([sys.executable, '-B', str(CHECKER), *args], capture_output=True, text=True)

    def test_cli_accepts_markdown_and_event_json(self):
        for data, event in ((VALID, False), (json.dumps({'pull_request': {'body': VALID}}), True)):
            result = self.run_cli(data, event)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, 'PR body: PASS\n')

    def test_cli_rejects_invalid_bodies(self):
        for body in ('', '## Summary\nTests passed', TEMPLATE):
            self.assertEqual(self.run_cli(body).returncode, 1)
        self.assertEqual(self.run_cli(json.dumps({'pull_request': {'body': None}}), True).returncode, 1)

    def test_cli_reports_bad_input(self):
        for data in ('invalid JSON', '{}', '{"pull_request":{"body":42}}'):
            self.assertEqual(self.run_cli(data, True).returncode, 2)
        result = subprocess.run([sys.executable, '-B', str(CHECKER), '/nonexistent/pr-body.md'], capture_output=True)
        self.assertEqual(result.returncode, 2)


if __name__ == '__main__':
    unittest.main()
