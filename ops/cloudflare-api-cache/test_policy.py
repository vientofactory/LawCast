"""Check isolation and bounded cache settings before platform validation."""
import copy
import unittest
import policy


class PolicyTests(unittest.TestCase):
    def test_existing_rules_remain_unchanged(self):
        original = {'name': 'default', 'kind': 'zone', 'phase': 'http_request_cache_settings',
                    'rules': [{'id': 'original', 'ref': 'original', 'action': 'set_cache_settings',
                               'expression': 'http.host eq "other.example"', 'version': '49',
                               'action_parameters': {'cache': True}}]}
        saved = copy.deepcopy(original)
        result = policy.build(original, {'name': 'default', 'rules': []})
        self.assertEqual(original, saved)
        self.assertEqual(result['request']['rules'][0], policy.writable(original)['rules'][0])
        self.assertEqual(len(result['request']['rules']), 3)

    def test_every_response_and_request_is_host_scoped(self):
        for rules in policy.additions():
            for rule in rules:
                if rule['ref'] == 'lawcast_all_non200_no_store':
                    self.assertEqual(rule, policy.error_response_rule())
                else:
                    self.assertIn(policy.HOST, rule['expression'])
                self.assertLessEqual(len(rule['expression']), 4096)

    def test_default_bypass_precedes_narrow_eligibility(self):
        rules, _ = policy.additions()
        self.assertFalse(rules[0]['action_parameters']['cache'])
        self.assertTrue(rules[1]['action_parameters']['cache'])
        for name in ['authorization', 'cookie', 'x-lawcast-service-token', 'range']:
            self.assertIn(name, rules[1]['expression'])
        self.assertIn('"GET" "HEAD"', rules[1]['expression'])
        self.assertNotIn('custom_key', str(rules))

    def test_only_success_can_be_stored_without_forcing_private_responses(self):
        request, responses = policy.additions()
        edge = request[1]['action_parameters']['edge_ttl']
        self.assertEqual(edge['mode'], 'bypass_by_default')
        self.assertTrue(all(row['value'] == -1 for row in edge['status_code_ttl']))
        for rule in responses[1:3]:
            self.assertIn('http.response.code eq 200', rule['expression'])
            self.assertIn('"set-cookie"', rule['expression'])
            self.assertIn('not len(http.response.headers["cache-control"]) ge 0', rule['expression'])
            self.assertIn('len(http.response.headers["cache-control"]) eq 1', rule['expression'])
            self.assertNotIn('len(http.response.headers["set-cookie"]) eq 0', rule['expression'])
            self.assertNotIn('override_origin', str(rule))
        self.assertEqual(responses[0]['action_parameters'], {'no-store': {'operation': 'set'}})

    def test_freshness_is_edge_only_and_browsers_revalidate(self):
        _, rules = policy.additions()
        self.assertEqual([rule['action_parameters']['s-maxage']['value'] for rule in rules[1:3]], [60, 300])
        for rule in rules[1:3]:
            self.assertTrue(rule['action_parameters']['s-maxage']['cloudflare_only'])
            self.assertEqual(rule['action_parameters']['max-age']['value'], 0)

    def test_only_reviewed_routes_are_allowlisted(self):
        self.assertIn('og.png', policy.BINARY_SCOPE)
        self.assertIn('screenshot', policy.BINARY_SCOPE)
        self.assertIn('sitemap/notices', policy.BINARY_SCOPE)
        for path in ['health', 'batch/status', 'discussions', 'push/subscriptions', 'redis/status']:
            self.assertNotIn('/api/' + path, policy.JSON_SCOPE)
        self.assertIn('http.request.uri.query eq "view=home"', policy.JSON_SCOPE)

    def test_global_guard_covers_all_non_200_representations(self):
        guard = policy.error_response_rule()
        self.assertEqual(guard['expression'], '(http.host in {"law.viento.me" "lawcast-backend.viento.me"} and not http.response.code in {200 304})')
        self.assertEqual(guard['action_parameters']['no-store'], {'operation': 'set'})
        self.assertEqual(guard['action_parameters']['max-age']['value'], 0)
        _, responses = policy.additions()
        self.assertEqual(responses[-1], guard)
        for code in [201, 202, 204, 206, 301, 302, 307, 308, 400, 401, 403, 404, 429, 500, 502, 503, 504]:
            self.assertNotIn(code, {200, 304})

    def test_error_only_update_preserves_existing_rules(self):
        from error_policy import build
        original = {'request': {'name': 'request', 'rules': []},
                    'response': {'name': 'response', 'rules': [{'ref': 'existing', 'expression': 'true'}]}}
        saved = copy.deepcopy(original)
        result = build(original)
        self.assertEqual(original, saved)
        self.assertEqual(result['request'], policy.writable(original['request']))
        self.assertEqual(result['response']['rules'][:-1], original['response']['rules'])
        with self.assertRaises(ValueError):
            build(result)

    def test_reapplying_requires_reconciliation(self):
        request, response = policy.additions()
        with self.assertRaises(ValueError):
            policy.build({'name': 'default', 'rules': request}, {'name': 'default', 'rules': response})


if __name__ == '__main__':
    unittest.main()
