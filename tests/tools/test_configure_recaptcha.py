import importlib.util
from pathlib import Path
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[2] / '.github/scripts/configure-recaptcha.py'
spec = importlib.util.spec_from_file_location('configure_recaptcha', SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ConfigureRecaptchaTests(unittest.TestCase):
    def test_preserves_unrelated_values_and_backs_up_exact_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / '.env'
            original = b'OTHER=keep # literal\nHASHGUARD_API_URL=https://old.invalid\nexport RECAPTCHA_MIN_SCORE=0\nRECAPTCHA_SECRET_KEY=old\n'
            path.write_bytes(original)
            module.configure(path, 'x' * 40)
            self.assertEqual(path.stat().st_mode & 0o777, 0o600)
            self.assertEqual(path.read_text(), 'OTHER=keep # literal\nRECAPTCHA_SECRET_KEY=' + 'x' * 40 + '\nRECAPTCHA_HOSTNAMES=law.viento.me\nRECAPTCHA_MIN_SCORE=0.5\n')
            backups = list(Path(directory).glob('.env.before-recaptcha-*'))
            self.assertEqual(len(backups), 1)
            self.assertEqual(backups[0].read_bytes(), original)
            self.assertEqual(backups[0].stat().st_mode & 0o777, 0o600)
            module.configure(path, 'x' * 40)
            self.assertEqual(len(list(Path(directory).glob('.env.before-recaptcha-*'))), 1)
            path.write_bytes(backups[0].read_bytes())
            self.assertEqual(path.read_bytes(), original)

    def test_rejects_invalid_secret_before_mutation(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / '.env'
            path.write_text('OTHER=keep\n')
            for secret in ['', 'x\nINJECTED=yes', 'x' * 39, 'x' * 41]:
                with self.assertRaises(ValueError):
                    module.configure(path, secret)
                self.assertEqual(path.read_text(), 'OTHER=keep\n')
            self.assertEqual(list(Path(directory).glob('.env.before-*')), [])

    def test_rejects_symlink(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / '.env'
            target = Path(directory) / 'target'
            target.write_text('OTHER=keep\n')
            path.symlink_to(target)
            with self.assertRaises(ValueError):
                module.configure(path, 'x' * 40)
            self.assertEqual(target.read_text(), 'OTHER=keep\n')
