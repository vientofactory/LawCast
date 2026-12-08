"""Check the public signing identity and active merge-policy documentation."""

import os
import re
from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(os.environ.get('LAWCAST_POLICY_ROOT_UNDER_TEST', Path(__file__).resolve().parents[2]))
PRIMARY = '9E6D413B62D9507D20BFF5247D8F151D0BBB09A1'
SIGNING = '04B8807C90356AD507038C9B5833CA6C4D52602A'


class SigningPolicyTests(unittest.TestCase):
    def test_publishes_only_the_approved_public_key(self):
        key = ROOT / 'docs/keys/maintainer.asc'
        self.assertTrue(key.is_file())
        armor = key.read_text(encoding='ascii')
        self.assertIn('-----BEGIN PGP PUBLIC KEY BLOCK-----', armor)
        self.assertNotIn('PRIVATE KEY', armor)
        self.assertNotIn('SECRET KEY', armor)
        with tempfile.TemporaryDirectory(prefix='lawcast-public-key-') as home:
            result = subprocess.run(
                ['gpg', '--batch', '--no-options', '--homedir', home, '--with-colons',
                 '--import-options', 'show-only', '--dry-run', '--import', str(key)],
                text=True, capture_output=True, check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        records = [line.split(':') for line in result.stdout.splitlines()]
        self.assertEqual(sum(row[0] == 'pub' for row in records), 1)
        fingerprints = [row[9] for row in records if row[0] == 'fpr']
        self.assertEqual(fingerprints[0], PRIMARY)
        self.assertIn(SIGNING, fingerprints)
        guide = (ROOT / 'docs/publication-guidelines.md').read_text()
        self.assertIn(PRIMARY, guide)
        self.assertIn(SIGNING, guide)
        self.assertIn('(keys/maintainer.asc)', guide)

    def test_keeps_the_original_contributor_signature_and_maintainer_merge_roles(self):
        agents = (ROOT / 'AGENTS.md').read_text()
        guide = (ROOT / 'docs/publication-guidelines.md').read_text()
        self.assertIn('External contributors', agents)
        self.assertIn('their own OpenPGP key', agents)
        self.assertIn('외부 기여자', guide)
        self.assertIn('기여자 자신의 키', guide)
        self.assertIn('서명하거나 재서명하지 않습니다', guide)
        self.assertIn('GitHub 플랫폼 서명 예외를 폐지', guide)
        self.assertIn('기존 이력을 소급해서 재작성하지 않습니다', guide)
        self.assertNotIn('every authored commit MUST use the approved maintainer', agents)

    def test_requires_two_parent_signed_merges_and_removes_active_squash_commands(self):
        agents = (ROOT / 'AGENTS.md').read_text()
        guide = (ROOT / 'docs/publication-guidelines.md').read_text()
        for text in [agents, guide]:
            self.assertNotRegex(text, r'gh pr merge[^\n]*--squash')
            self.assertNotIn('via squash merge', text)
            self.assertIn('--no-ff', text)
        self.assertIn('git merge --no-ff --no-commit "$PR_HEAD_SHA"', guide)
        self.assertIn('commit -S"$MAINTAINER_PRIMARY_FINGERPRINT"', guide)
        self.assertIn('"$BASE_SHA $PR_HEAD_SHA"', guide)
        self.assertIn('--format=%GP', guide)
        self.assertIn('git log --first-parent --merges', guide)
        self.assertIn('git log --graph --decorate --oneline', guide)
        self.assertIn('git ls-remote origin refs/heads/main', guide)


if __name__ == '__main__':
    unittest.main()
