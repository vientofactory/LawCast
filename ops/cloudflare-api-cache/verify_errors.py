#!/usr/bin/env python3
"""Verify the shared LawCast error guard using preserved rules and live headers."""
import json
import sys
from pathlib import Path


def verify(directory):
    before = json.loads((directory / 'ORIGINAL_FILE.json').read_text())
    after = json.loads((directory / 'applied-readback.json').read_text())
    assert before['request'] == after['request']
    assert before['response']['rules'] == after['response']['rules'][:-1]
    guard = after['response']['rules'][-1]
    assert guard['ref'] == 'lawcast_all_non200_no_store'
    assert guard['expression'] == '(http.host in {"law.viento.me" "lawcast-backend.viento.me"} and not http.response.code in {200 304})'
    assert guard['action_parameters']['no-store']['operation'] == 'set'
    baseline = (directory / 'baseline-static-2.headers').read_text().lower()
    assert 'http/2 404' in baseline and 'cf-cache-status: hit' in baseline
    for group in ['modified-new-static', 'modified-old-static', 'missing-backend']:
        for attempt in [1, 2]:
            headers = (directory / f'{group}-{attempt}.headers').read_text().lower()
            assert 'http/2 404' in headers
            assert 'no-store' in headers and 'max-age=0' in headers
            assert 'cf-cache-status: bypass' in headers
            assert '\nage:' not in headers
    for group in ['healthy-frontend', 'healthy-backend']:
        headers = (directory / f'{group}-2.headers').read_text().lower()
        assert 'http/2 200' in headers and 'no-store' not in headers
        assert any('cf-cache-status: ' + value in headers for value in ['hit', 'revalidated'])
        assert (directory / f'{group}-1.body').read_bytes() == (directory / f'{group}-2.body').read_bytes()
    headers = (directory / 'revalidation-304.headers').read_text().lower()
    assert 'http/2 304' in headers and 'no-store' not in headers
    print('PASS: unchanged request rules and original response rules; 404 HIT reproduced; 6 later 404s BYPASS/no-store; healthy 200 and 304 preserved')


if __name__ == '__main__':
    verify(Path(sys.argv[1]))
