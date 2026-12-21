#!/usr/bin/env python3
"""Build narrowly scoped public-backend cache rules without changing existing rules."""
import argparse
import copy
import json
from pathlib import Path

HOST = 'http.host eq "lawcast-backend.viento.me"'
BASE = f'({HOST} and starts_with(http.request.uri.path, "/api/"))'
CLEARANCE = r'''(len(http.request.headers["cookie"]) eq 1 and len(http.request.cookies["cf_clearance"]) eq 1 and http.request.cookies["cf_clearance"][0] ne "" and http.cookie eq concat("cf_clearance=", http.request.cookies["cf_clearance"][0]) and not (http.cookie contains ";") and not (http.cookie contains ",") and not (http.cookie contains " ") and not (http.cookie contains "\x09") and not (http.cookie contains "\x22") and not (http.cookie contains "\x5c"))'''
GUARD = f'''(http.request.method in {{"GET" "HEAD"}} and not any(http.request.headers["authorization"][*] ne "") and not any(http.request.headers["x-lawcast-service-token"][*] ne "") and not any(http.request.headers["range"][*] ne "") and (not any(http.request.headers["cookie"][*] ne "") or {CLEARANCE}))'''
JSON_PATHS = [
    '/api/notices/recent', '/api/notices/keywords', '/api/notices/archive',
    '/api/notices/search', '/api/notices/semantic-search', '/api/notices/changes',
    '/api/notices/changes/summary', '/api/stats/proposals', '/api/crawling-transparency',
    '/api/announcements', '/api/announcements/top', '/api/version', '/api/packages',
]


def segment(suffix):
    """Match exactly one notice segment; the backend owns numeric validation."""
    return f'(http.request.uri.path wildcard "/api/notices/*/{suffix}" and not http.request.uri.path wildcard "/api/notices/*/*/{suffix}")'


def exact(paths):
    return 'http.request.uri.path in {' + ' '.join(json.dumps(p) for p in paths) + '}'


JSON_SCOPE = '(' + exact(JSON_PATHS) + ' or ' + segment('detail') + ' or ' + segment('changes') + ' or (http.request.uri.path eq "/api/stats" and http.request.uri.query eq "view=home"))'
BINARY_SCOPE = '(' + segment('og.png') + ' or ' + segment('screenshot') + ' or http.request.uri.path eq "/api/sitemap/notices")'
JSON_REQUEST = f'({HOST} and {GUARD} and {JSON_SCOPE})'
BINARY_REQUEST = f'({HOST} and {GUARD} and {BINARY_SCOPE})'
PUBLIC_REQUEST = f'({HOST} and {GUARD} and ({JSON_SCOPE} or {BINARY_SCOPE}))'

# Fail closed for unreviewed origin caching contracts, including duplicate headers.
# The long max-age is nginx's existing image default; edge/browser TTLs are capped below.
SAFE_CONTROL = '{"public, max-age=300" "public, max-age=86400" "public, max-age=300, s-maxage=300" "max-age=2678400"}'
# Missing map keys are nil, not empty arrays: len(missing) eq 0 is false.
RESPONSE_GUARD = f'''(http.response.code eq 200 and not any(lower(http.response.headers.names[*])[*] in {{"set-cookie" "cdn-cache-control" "cloudflare-cdn-cache-control" "surrogate-control"}}) and (not len(http.response.headers["cache-control"]) ge 0 or (len(http.response.headers["cache-control"]) eq 1 and http.response.headers["cache-control"][0] in {SAFE_CONTROL})))'''

JSON_TYPE = 'any(http.response.headers["content-type"][*] wildcard "application/json*")'
BINARY_TYPE = f'(({segment("og.png")} and any(http.response.headers["content-type"][*] eq "image/png")) or ({segment("screenshot")} and any(http.response.headers["content-type"][*] in {{"image/png" "image/jpeg"}})) or (http.request.uri.path eq "/api/sitemap/notices" and {JSON_TYPE}))'
VALID = f'({PUBLIC_REQUEST} and {RESPONSE_GUARD} and (({JSON_SCOPE} and {JSON_TYPE}) or ({BINARY_SCOPE} and {BINARY_TYPE})))'


def rule(ref, description, expression, action, parameters):
    return dict(ref=ref, description=description, expression=expression, action=action,
                action_parameters=parameters, enabled=True)


def error_response_rule():
    """Reject new non-200 representations without breaking valid 304 revalidation."""
    return rule('lawcast_all_non200_no_store', 'LawCast all hosts - do not cache incomplete or failed responses',
                '(http.host in {"law.viento.me" "lawcast-backend.viento.me"} and not http.response.code in {200 304})',
                'set_cache_control', {'no-store': {'operation': 'set'},
                                      'max-age': {'operation': 'set', 'value': 0}})


def additions():
    requests = [
        rule('lawcast_backend_default_bypass', 'LawCast backend API - default bypass', BASE,
             'set_cache_settings', {'cache': False, 'browser_ttl': {'mode': 'bypass'}}),
        rule('lawcast_backend_public_reads', 'LawCast backend public reads - response-owned TTL',
             PUBLIC_REQUEST, 'set_cache_settings', {
                 'cache': True, 'browser_ttl': {'mode': 'respect_origin'},
                 'edge_ttl': {'mode': 'bypass_by_default', 'status_code_ttl': [
                     {'status_code_range': {'from': 100, 'to': 199}, 'value': -1},
                     {'status_code_range': {'from': 201, 'to': 999}, 'value': -1},
                 ]},
             }),
    ]
    responses = [
        rule('lawcast_backend_uncacheable', 'LawCast backend unreviewed or failed responses - no-store',
             f'({BASE} and not {VALID})', 'set_cache_control', {'no-store': {'operation': 'set'}}),
    ]
    for ref, scope, kind, ttl in [
        ('json', JSON_REQUEST, JSON_TYPE, 60),
        ('images_snapshot', BINARY_REQUEST, BINARY_TYPE, 300),
    ]:
        responses.append(rule('lawcast_backend_' + ref,
                              f'LawCast public backend {ref} - {ttl}s edge',
                              f'({scope} and {RESPONSE_GUARD} and {kind})',
                              'set_cache_control', {
                                  's-maxage': {'operation': 'set', 'value': ttl, 'cloudflare_only': True},
                                  'max-age': {'operation': 'set', 'value': 0},
                              }))
    responses.append(error_response_rule())
    return requests, responses


def writable(ruleset):
    """Strip only server-generated metadata from the complete existing ruleset."""
    result = {key: copy.deepcopy(ruleset[key]) for key in ['name', 'description', 'kind', 'phase'] if key in ruleset}
    result['rules'] = [
        {key: copy.deepcopy(value) for key, value in item.items()
         if key not in {'version', 'last_updated'}} for item in ruleset.get('rules', [])
    ]
    return result


def build(request_baseline, response_baseline):
    request, response = writable(request_baseline), writable(response_baseline)
    new_request, new_response = additions()
    for original, new in [(request, new_request), (response, new_response)]:
        existing = {item['ref'] for item in original['rules']}
        if existing.intersection(item['ref'] for item in new):
            raise ValueError('Policy already present; reconcile current state instead of appending duplicates')
        original['rules'].extend(new)
    return {'request': request, 'response': response}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('request_baseline', type=Path)
    parser.add_argument('response_baseline', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    args.output.write_text(json.dumps(build(json.loads(args.request_baseline.read_text()),
                                          json.loads(args.response_baseline.read_text())), indent=2) + '\n')
