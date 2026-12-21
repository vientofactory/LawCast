#!/usr/bin/env python3
"""Assert successful public cache reuse and isolation in recorded live probes."""
import json
import sys
from pathlib import Path


def verify(directory):
    original = json.loads((directory / 'ORIGINAL_FILE.json').read_text())
    actual = json.loads((directory / 'final-readback.json').read_text())
    candidate = json.loads((directory / 'MODIFIED_FILE.json').read_text())
    assert actual['request']['rules'][:8] == original['rules']
    for phase in ['request', 'response']:
        by_ref = {rule['ref']: rule for rule in actual[phase]['rules']}
        for expected in candidate[phase]['rules']:
            observed = by_ref[expected['ref']]
            for key in ['expression', 'action', 'enabled']:
                assert observed[key] == expected[key], expected['ref']
            def compare(expected_value, observed_value):
                if isinstance(expected_value, dict):
                    for key, value in expected_value.items():
                        compare(value, observed_value[key])
                elif isinstance(expected_value, list):
                    assert len(expected_value) == len(observed_value)
                    for left, right in zip(expected_value, observed_value):
                        compare(left, right)
                else:
                    assert expected_value == observed_value
            compare(expected['action_parameters'], observed['action_parameters'])
    rows = json.loads((directory / 'http-final.json').read_text())
    by_name = {}
    for row in rows:
        by_name.setdefault(row['name'], []).append(row)
    public = ['version', 'detail', 'archive_one', 'archive_two', 'sitemap', 'clearance',
              'cors_allowed', 'cors_other', 'cors_absent']
    for name in public:
        pair = by_name[name]
        assert all(row['status'] == 200 for row in pair), name
        assert pair[-1]['headers']['cf-cache-status'] == 'HIT', name
        assert pair[0]['sha256'] == pair[1]['sha256'], name
    assert by_name['archive_one'][0]['sha256'] != by_name['archive_two'][0]['sha256']
    for name in ['runtime', 'session', 'authorization', 'og_pending_deployment',
                 'invalid_semantic', 'missing_detail']:
        for row in by_name[name]:
            assert row['headers']['cf-cache-status'] not in {'HIT', 'STALE', 'UPDATING'}, name
            assert row['headers']['age'] is None, name
            assert 'no-store' in row['headers']['cache-control'], name
    assert all(row['status'] == 404 for row in by_name['og_pending_deployment'])
    assert all(row['status'] == 400 for row in by_name['invalid_semantic'])
    assert all(row['status'] == 404 for row in by_name['missing_detail'])
    for row in by_name['cors_allowed']:
        assert row['headers']['access-control-allow-origin'] == 'https://law.viento.me'
    for name in ['cors_other', 'cors_absent']:
        assert all(row['headers']['access-control-allow-origin'] is None for row in by_name[name])
    checks = json.loads((directory / 'trace-checks.json').read_text())
    assert len(checks) == 37 and all(row['pass'] for row in checks)
    for name, expected in [('ttl-cold', 'MISS'), ('ttl-warm', 'HIT'), ('ttl-expired', 'REVALIDATED')]:
        text = (directory / (name + '.headers')).read_text().lower()
        assert 'cf-cache-status: ' + expected.lower() in text, name
    assert (directory / 'ttl-cold.body').read_bytes() == (directory / 'ttl-expired.body').read_bytes()
    for name in ['screenshot-1', 'screenshot-2']:
        assert 'http/2 200' in (directory / (name + '.headers')).read_text().lower()
    assert 'cf-cache-status: hit' in (directory / 'screenshot-2.headers').read_text().lower()
    assert (directory / 'screenshot-1.body').read_bytes() == (directory / 'screenshot-2.body').read_bytes()
    assert 'http/2 200' in (directory / 'head-version.headers').read_text().lower()
    assert 'http/2 404' in (directory / 'head-og.headers').read_text().lower()
    assert 'no-store' in (directory / 'head-og.headers').read_text().lower()
    print('PASS: TTL MISS/HIT/REVALIDATED; screenshot HIT; live HEAD success/error')
    print('PASS: 30 HTTP reads; 9 public second reads HIT; query/CORS isolation; 6 bypass cohorts; 37 Trace cases')


if __name__ == '__main__':
    verify(Path(sys.argv[1]))
