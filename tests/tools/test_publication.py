import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
CHECKER = ROOT / 'tools/check-publication.py'
spec = importlib.util.spec_from_file_location('publication_contract', CHECKER)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


def filled(kind):
    body = checker.TEMPLATES[kind].read_text(encoding='utf-8')
    body = re.sub(r'\A---\n.*?\n---\n', '', body, count=1, flags=re.S)
    return body.replace('작성 필요', '- 검증용 fixture: 런타임 영향이 없는 규정 변경입니다.').replace('[ ]', '[x]')


class PublicationTests(unittest.TestCase):
    def test_accepts_each_document_kind(self):
        for kind in checker.TEMPLATES:
            self.assertEqual(checker.validate(filled(kind), kind), [])

    def test_rejects_unfilled_or_wrong_kind_templates(self):
        for kind, template in checker.TEMPLATES.items():
            self.assertTrue(checker.validate(template.read_text(), kind))
            other = 'release' if kind != 'release' else 'issue'
            self.assertTrue(checker.validate(filled(other), kind))

    def test_issue_and_release_still_require_exact_completed_checklists(self):
        for kind in ('issue', 'release'):
            body = filled(kind)
            self.assertTrue(checker.validate(body.replace('[x]', '[ ]', 1), kind))
            self.assertTrue(checker.validate(body.rsplit('\n- [x]', 1)[0], kind))
            self.assertTrue(checker.validate(body + '\n## 추가\n내용', kind))

    def test_issue_frontmatter_is_not_part_of_submitted_body(self):
        self.assertTrue(checker.validate('---\nname: example\n---\n' + filled('issue'), 'issue'))

    def test_titles_accept_scopes_and_pr_breaking_changes(self):
        for kind, title in [('pr', 'fix(api): 알림 누락 수정'), ('pr', 'feat(api)!: 응답 형식 변경'), ('issue', 'bug(api): 알림 누락'), ('issue', 'question: 설정 문의')]:
            self.assertEqual(checker.validate_title(title, kind), [])

    def test_titles_reject_wrong_types_whitespace_controls_and_placeholders(self):
        for kind, title in [('pr', 'bug: 오류'), ('issue', 'fix: 수정'), ('issue', 'bug!: 오류'), ('pr', 'fix: '), ('pr', ' fix: 오류'), ('pr', 'fix: 오류 '), ('pr', 'fix: 오류\n추가'), ('pr', 'fix: 오류\x7f'), ('pr', 'fix: ' + 'x' * 100), ('pr', 'fix: TODO')]:
            with self.subTest(kind=kind, title=title):
                self.assertTrue(checker.validate_title(title, kind))

    def test_titles_reject_emoji(self):
        self.assertTrue(checker.validate_title('fix: ' + chr(0x1F680) + ' 수정', 'pr'))

    def test_titles_reject_unicode_line_separators(self):
        for separator in ('\u0085', '\u2028', '\u2029'):
            self.assertTrue(checker.validate_title('fix: first' + separator + 'second', 'pr'))

    def test_bodies_reject_emoji(self):
        for kind in checker.TEMPLATES:
            self.assertTrue(checker.validate(filled(kind).replace('fixture', chr(0x1F680)), kind))

    def test_release_title_must_match_supported_tag(self):
        for service in ('frontend', 'backend', 'semantic-search', 'frontend-mcp'):
            tag = service + '-v1.2.3'
            self.assertEqual(checker.validate_title(tag, 'release', tag), [])
        for title, tag in [('v1.2.3', 'v1.2.3'), ('backend-v1.2.3', 'backend-v1.2.4'), ('backend-v01.2.3', 'backend-v01.2.3'), ('root-v1.2.3', 'root-v1.2.3'), ('backend-v1.2.3-rc.1', 'backend-v1.2.3-rc.1')]:
            self.assertTrue(checker.validate_title(title, 'release', tag))

    def run_cli(self, args, data):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'input'
            path.write_text(data, encoding='utf-8')
            return subprocess.run([sys.executable, '-B', str(CHECKER), *args, str(path)], capture_output=True, text=True)

    def test_cli_requires_title(self):
        self.assertEqual(self.run_cli([], filled('pr')).returncode, 2)
        result = self.run_cli(['--title', 'docs: 문서 규정 정리'], filled('pr'))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, 'Publication: PASS\n')

    def test_event_payloads_validate_both_title_and_body(self):
        for kind, key, title in [('pr', 'pull_request', 'docs: 규정 정리'), ('issue', 'issue', 'bug: 알림 누락'), ('release', 'release', 'backend-v1.2.3')]:
            record = {'body': filled(kind), 'title': title} if kind != 'release' else {'body': filled(kind), 'name': title, 'tag_name': title}
            result = self.run_cli(['--event-file'], json.dumps({key: record}))
            self.assertEqual(result.returncode, 0, result.stderr)
            record['name' if kind == 'release' else 'title'] = 'invalid title'
            self.assertEqual(self.run_cli(['--event-file'], json.dumps({key: record})).returncode, 1)

    def test_malformed_events_fail_closed(self):
        for event in ('{}', '[]', '{"issue":null}', '{"issue":{"body":42,"title":"bug: problem"}}'):
            self.assertEqual(self.run_cli(['--event-file'], event).returncode, 2)

    def test_saved_title_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'title'
            path.write_text('docs: 규정 정리\n', encoding='utf-8')
            self.assertEqual(self.run_cli(['--title-file', str(path)], filled('pr')).returncode, 0)

    def test_release_cli_requires_matching_tag(self):
        args = ['--kind', 'release', '--title', 'backend-v1.2.3']
        self.assertEqual(self.run_cli(args, filled('release')).returncode, 1)
        self.assertEqual(self.run_cli([*args, '--tag', 'backend-v1.2.3'], filled('release')).returncode, 0)

    def test_documentation_links_and_legacy_redirect(self):
        for relative in ('AGENTS.md', 'docs/publication-guidelines.md', 'docs/pr-body-guidelines.md'):
            source = ROOT / relative
            for link in re.findall(r'\]\(([^)]+)\)', source.read_text()):
                if '://' not in link:
                    self.assertTrue((source.parent / link.split('#')[0]).exists(), (relative, link))
        self.assertIn('publication-guidelines.md', (ROOT / 'docs/pr-body-guidelines.md').read_text())

    def test_agent_examples_use_unified_validator_and_signed_release_flow(self):
        rules = (ROOT / 'AGENTS.md').read_text()
        self.assertNotIn('tools/check-pr-body.py', rules)
        self.assertNotIn('--notes "', rules)
        self.assertIn('maintainer-signed PR merge', rules)
        self.assertIn('git merge --no-ff --no-commit', rules)
        self.assertNotIn('owner-approved 2026-12-02', rules)
        self.assertIn('--verify-tag --title "$TAG" --notes-file "$RELEASE_BODY"', rules)


if __name__ == '__main__':
    unittest.main()
