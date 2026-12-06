"""Atomically provision the backend verifier without exposing its secret."""

import os
from pathlib import Path
import re
import stat
import sys
import tempfile


def configure(path, secret):
    if not re.fullmatch(r'[A-Za-z0-9_-]{40}', secret):
        raise ValueError('Invalid reCAPTCHA secret format')
    path = Path(path)
    if path.is_symlink() or not stat.S_ISREG(path.stat().st_mode):
        raise ValueError('Expected a regular environment file')
    original = path.read_bytes()
    lines = original.decode('utf-8').splitlines(keepends=True)
    keys = {'RECAPTCHA_SECRET_KEY', 'RECAPTCHA_HOSTNAMES', 'RECAPTCHA_MIN_SCORE', 'HASHGUARD_API_URL'}
    retained = [line for line in lines if not re.match(
        r'^\s*(?:export\s+)?(' + '|'.join(keys) + r')\s*=', line
    )]
    text = ''.join(retained).rstrip('\n') + '\n'
    text += f'RECAPTCHA_SECRET_KEY={secret}\nRECAPTCHA_HOSTNAMES=law.viento.me\nRECAPTCHA_MIN_SCORE=0.5\n'
    if original == text.encode():
        print('reCAPTCHA configuration already current')
        return
    backup_fd, backup = tempfile.mkstemp(prefix='.env.before-recaptcha-', dir=path.parent)
    with os.fdopen(backup_fd, 'wb') as stream:
        stream.write(original)
        stream.flush()
        os.fsync(stream.fileno())
    fd, temporary = tempfile.mkstemp(prefix='.env.recaptcha-', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(text.encode())
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    print('reCAPTCHA configuration installed (0600); previous environment backed up')


if __name__ == '__main__':
    configure(sys.argv[1], sys.stdin.read().strip())
