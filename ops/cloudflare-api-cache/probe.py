#!/usr/bin/env python3
"""Read a small fixed public API matrix and retain only nonsecret cache evidence."""
import argparse
import hashlib
import json
import time
import email
import subprocess
import tempfile
from pathlib import Path

CASES = [
    ('version', '/api/version', {}),
    ('detail', '/api/notices/2223999/detail', {}),
    ('archive_one', '/api/notices/archive?limit=1', {}),
    ('archive_two', '/api/notices/archive?limit=2', {}),
    ('sitemap', '/api/sitemap/notices', {}),
    ('og_pending_deployment', '/api/notices/2223999/og.png', {}),
    ('invalid_semantic', '/api/notices/semantic-search', {}),
    ('missing_detail', '/api/notices/99999999/detail', {}),
    ('runtime', '/api/stats?view=runtime', {}),
    ('session', '/api/version', {'Cookie': 'session=fixture'}),
    ('authorization', '/api/version', {'Authorization': 'Bearer fixture'}),
    ('clearance', '/api/version', {'Cookie': 'cf_clearance=fixture'}),
    ('cors_allowed', '/api/version', {'Origin': 'https://law.viento.me'}),
    ('cors_other', '/api/version', {'Origin': 'https://example.invalid'}),
    ('cors_absent', '/api/version', {}),
]
HEADERS = ['cf-cache-status', 'age', 'cache-control', 'content-type', 'vary',
           'access-control-allow-origin', 'access-control-allow-credentials', 'cf-ray']


def probe():
    rows = []
    for name, path, headers in CASES:
        for attempt in range(2):
            start = time.monotonic()
            with tempfile.TemporaryDirectory(prefix='lawcast-cache-probe-') as directory:
                header_file, body_file = Path(directory) / 'headers', Path(directory) / 'body'
                command = ['curl', '-sS', '--max-time', '30', '-D', str(header_file),
                           '-o', str(body_file), '-w', '%{http_code}']
                for name_header, value in headers.items():
                    command.extend(['-H', name_header + ': ' + value])
                command.append('https://lawcast-backend.viento.me' + path)
                result = subprocess.run(command, capture_output=True, text=True, check=True)
                blocks = header_file.read_text().strip().split('\n\n')
                response_headers = email.message_from_string(blocks[-1].split('\n', 1)[1])
                body = body_file.read_bytes()
                rows.append(dict(name=name, attempt=attempt, status=int(result.stdout),
                                 headers={h: ', '.join(response_headers.get_all(h, [])) or None for h in HEADERS},
                                 bytes=len(body), sha256=hashlib.sha256(body).hexdigest(),
                                 wall_ms=round((time.monotonic() - start) * 1000, 3)))
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    rows = probe()
    args.output.write_text(json.dumps(rows, indent=2) + '\n')
    for row in rows:
        print(row['name'], row['attempt'], row['status'], row['headers']['cf-cache-status'], row['headers']['age'])
