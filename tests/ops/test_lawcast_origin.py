import os
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]


class LawcastOriginTests(unittest.TestCase):
    def test_missing_and_malformed_credentials_fail_closed(self):
        for value in ("", "short", "g" * 64):
            result = subprocess.run(
                [sys.executable, str(ROOT / "ops/lawcast-origin/check-env.py")],
                env={**os.environ, "LAWCAST_API_SERVICE_TOKEN": value},
                capture_output=True,
            )
            self.assertNotEqual(result.returncode, 0)
            if value:
                self.assertNotIn(value.encode(), result.stderr)

    def test_valid_credentials_are_accepted_without_output(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "ops/lawcast-origin/check-env.py")],
            env={**os.environ, "LAWCAST_API_SERVICE_TOKEN": "a" * 64},
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, b"")
        self.assertEqual(result.stderr, b"")

    def test_proxy_authentication_precedes_loopback_forwarding(self):
        source = (ROOT / "ops/lawcast-origin/Caddyfile").read_text()
        self.assertLess(source.index('respond @unauthorized "Forbidden" 403'), source.index("reverse_proxy @api"))
        self.assertIn("header_up -X-Lawcast-Service-Token", source)
        self.assertIn("request>headers>X-Lawcast-Service-Token delete", source)
        self.assertIn("disable_http_challenge", source)
        self.assertIn("127.0.0.1:3001", source)

    def test_service_is_independent_and_unprivileged(self):
        source = (ROOT / "ops/lawcast-origin/lawcast-origin.service").read_text()
        self.assertIn("DynamicUser=yes", source)
        self.assertIn("CapabilityBoundingSet=CAP_NET_BIND_SERVICE", source)
        self.assertIn("EnvironmentFile=/etc/lawcast-origin/service.env", source)
        self.assertNotIn("Requires=nginx", source)
        self.assertNotIn("Requires=docker", source)


class OriginCacheContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import http.server
        import socket
        import tempfile
        import threading
        import time
        import urllib.error
        import urllib.request

        cls.http = urllib.request
        cls.http_error = urllib.error.HTTPError
        cls.token = 'a' * 64
        cls.requests = []

        class Upstream(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                cls.requests.append((self.path, dict(self.headers)))
                status = 404 if '/3/' in self.path else 503 if '/4/' in self.path else 200
                self.send_response(status)
                self.send_header('Content-Type', 'image/png' if self.path.endswith('/og.png') else 'application/json')
                if '/5/' not in self.path:
                    self.send_header('Cache-Control', 'private, no-store' if status != 200 or '/2/' in self.path else 'public, max-age=300')
                self.end_headers()
                if self.command != 'HEAD':
                    self.wfile.write(b'upstream payload')

            do_HEAD = do_GET
            do_POST = do_GET

            def log_message(self, *_args):
                pass

        binary = os.environ.get('LAWCAST_TEST_CADDY')
        if not binary or not Path(binary).is_file():
            raise RuntimeError('Install the pinned Caddy test runtime and set LAWCAST_TEST_CADDY')
        version = subprocess.check_output([binary, 'version'], text=True).split()[0]
        if version != 'v2.11.9':
            raise RuntimeError('Origin tests require the production-pinned Caddy v2.11.9')
        cls.upstream = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Upstream)
        cls.thread = threading.Thread(target=cls.upstream.serve_forever, daemon=True)
        cls.thread.start()
        with socket.socket() as reserved:
            reserved.bind(('127.0.0.1', 0))
            port = reserved.getsockname()[1]
        cls.origin = f'http://127.0.0.1:{port}'
        cls.directory = tempfile.TemporaryDirectory(prefix='lawcast-origin-contract-')
        path = Path(cls.directory.name)
        source_path = Path(os.environ.get('LAWCAST_ORIGIN_CADDYFILE_UNDER_TEST', ROOT / 'ops/lawcast-origin/Caddyfile'))
        source = source_path.read_text()
        tls = '\ttls {\n\t\tissuer acme {\n\t\t\tdisable_http_challenge\n\t\t}\n\t}\n'
        if tls not in source:
            raise RuntimeError('Unexpected production TLS configuration')
        source = source.replace('admin unix//run/lawcast-origin/admin.sock', 'admin off').replace('lawcast-origin.viento.me {', cls.origin + ' {').replace(tls, '').replace('127.0.0.1:3001', f'127.0.0.1:{cls.upstream.server_port}')
        (path / 'Caddyfile').write_text(source)
        cls.log = (path / 'caddy.log').open('w+')
        cls.process = subprocess.Popen([binary, 'run', '--config', str(path / 'Caddyfile'), '--adapter', 'caddyfile'], env={**os.environ, 'HOME': str(path), 'XDG_CONFIG_HOME': str(path / 'config'), 'XDG_DATA_HOME': str(path / 'data'), 'LAWCAST_API_SERVICE_TOKEN': cls.token}, stdout=cls.log, stderr=cls.log)
        try:
            deadline = time.monotonic() + 10
            while time.monotonic() < deadline:
                if cls.process.poll() is not None:
                    raise RuntimeError('Caddy exited before readiness')
                try:
                    with cls.http.urlopen(cls.origin + '/api/health', timeout=0.2):
                        pass
                except cls.http_error as error:
                    status = error.code
                    error.close()
                    if status == 403:
                        return
                except OSError:
                    pass
                time.sleep(0.02)
            raise RuntimeError('Caddy did not become ready')
        except BaseException:
            cls.tearDownClass()
            raise

    @classmethod
    def tearDownClass(cls):
        cls.process.terminate()
        cls.process.wait(timeout=5)
        cls.upstream.shutdown()
        cls.upstream.server_close()
        cls.thread.join(timeout=5)
        cls.log.seek(0)
        log = cls.log.read()
        cls.log.close()
        cls.directory.cleanup()
        if cls.token in log:
            raise AssertionError('Caddy logs disclosed the test credential')

    def request(self, path, method='GET', token=None):
        headers = {'X-Lawcast-Client-IP': '203.0.113.7', 'CF-Connecting-IP': '192.0.2.1'}
        if token is not None:
            headers['X-Lawcast-Service-Token'] = token
        request = self.http.Request(self.origin + path, method=method, headers=headers)
        try:
            response = self.http.urlopen(request, timeout=3)
        except self.http_error as error:
            response = error
        with response:
            return response.status, response.headers, response.read()

    def test_public_og_get_and_head_preserve_single_upstream_cache_policy(self):
        for method in ['GET', 'HEAD']:
            with self.subTest(method=method):
                status, headers, body = self.request('/api/notices/1/og.png', method, self.token)
                self.assertEqual(status, 200)
                self.assertEqual(headers.get_all('Cache-Control'), ['public, max-age=300'])
                self.assertEqual(body, b'' if method == 'HEAD' else b'upstream payload')

    def test_unauthorized_public_image_requests_fail_before_upstream(self):
        before = len(self.requests)
        for token in [None, 'b' * 64]:
            status, headers, _body = self.request('/api/notices/1/og.png', token=token)
            self.assertEqual(status, 403)
            self.assertIn('no-store', ','.join(headers.get_all('Cache-Control', [])))
        self.assertEqual(len(self.requests), before)

    def test_private_missing_failed_and_unspecified_origin_responses_remain_uncached(self):
        for number, expected in [(2, 200), (3, 404), (4, 503), (5, 200)]:
            with self.subTest(number=number):
                status, headers, _body = self.request(f'/api/notices/{number}/og.png', token=self.token)
                self.assertEqual(status, expected)
                self.assertIn('no-store', ','.join(headers.get_all('Cache-Control', [])))

    def test_non_og_invalid_identifier_and_write_responses_keep_transport_no_store(self):
        for path, method, expected in [('/api/version', 'GET', 200), ('/api/notices/01/og.png', 'GET', 200), ('/api/notices/1/og.png', 'POST', 200), ('/not-api', 'GET', 404)]:
            with self.subTest(path=path, method=method):
                status, headers, _body = self.request(path, method, self.token)
                self.assertEqual(status, expected)
                self.assertIn('no-store', ','.join(headers.get_all('Cache-Control', [])))

    def test_credentials_and_untrusted_ip_headers_are_stripped_before_loopback(self):
        self.request('/api/notices/1/og.png', token=self.token)
        _path, headers = self.requests[-1]
        headers = {key.lower(): value for key, value in headers.items()}
        self.assertNotIn('x-lawcast-service-token', headers)
        self.assertNotIn('cf-connecting-ip', headers)
        self.assertEqual(headers['x-lawcast-client-ip'], '203.0.113.7')


class OriginReloadTests(unittest.TestCase):
    def run_reload(self, failure=''):
        import json
        import shutil
        import tempfile

        directory = tempfile.TemporaryDirectory(prefix='lawcast-origin-reload-')
        root = Path(directory.name)
        source = root / 'source'
        config = root / 'etc'
        binary = root / 'bin'
        source.mkdir()
        config.mkdir()
        binary.mkdir()
        shutil.copy2(ROOT / 'ops/lawcast-origin/Caddyfile', source / 'Caddyfile')
        shutil.copy2(ROOT / 'ops/lawcast-origin/check-env.py', source / 'check-env.py')
        (config / 'Caddyfile').write_text('original configuration\n')
        (config / 'service.env').write_text('LAWCAST_API_SERVICE_TOKEN=' + 'a' * 64 + '\n')
        (config / 'service.env').chmod(0o600)
        script = (ROOT / 'ops/lawcast-origin/reload-config.sh').read_text().replace('/etc/lawcast-origin', str(config)).replace('/usr/local/bin/lawcast-origin-caddy', str(binary / 'caddy')).replace('/var/backups/lawcast-origin', str(root / 'backups'))
        (source / 'reload-config.sh').write_text(script)
        command = '''#!/usr/bin/env python3
import json,os,sys,struct
from pathlib import Path
name=Path(sys.argv[0]).name;args=sys.argv[1:];root=Path(os.environ['PROBE_ROOT'])
with (root/'calls.jsonl').open('a') as f:f.write(json.dumps({'command':name,'args':args})+'\\n')
if name=='id':print('0')
elif name=='stat':print('0:600')
elif name=='systemctl':assert args==['is-active','--quiet','lawcast-origin.service']
elif name=='caddy':
 if args==['version']:print('v2.11.9')
 elif args[0]=='validate':sys.exit(1 if os.environ['FAILURE']=='validate' else 0)
 elif args[0]=='reload':
  p=root/'reload-count';n=int(p.read_text() if p.exists() else '0')+1;p.write_text(str(n))
  sys.exit(1 if os.environ['FAILURE']=='reload' and n==1 else 0)
 else:sys.exit(91)
elif name=='curl':
 credential=sys.stdin.read() if '--config' in args else ''
 assert 'a'*64 not in str(args)
 if credential:assert 'X-Lawcast-Service-Token: '+'a'*64 in credential
 assert '--resolve' in args and '--insecure' not in args and '-k' not in args
 assert args[-1].startswith('https://lawcast-origin.viento.me/')
 if os.environ['FAILURE']=='health':sys.exit(22)
 headers=Path(args[args.index('-D')+1]);body=Path(args[args.index('-o')+1])
 if 'archive?' in args[-1]:
  headers.write_text('HTTP/2 200\\nCache-Control: no-store\\n');body.write_text(json.dumps({'success':True,'data':{'items':[{'num':1}]}}))
 elif credential:
  headers.write_text('HTTP/2 200\\nContent-Type: image/png\\nCache-Control: public, max-age=300\\n');body.write_bytes(b'\\x89PNG\\r\\n\\x1a\\n'+struct.pack('>I',13)+b'IHDR'+struct.pack('>II',1200,630))
 else:
  headers.write_text('HTTP/2 403\\nCache-Control: no-store\\n');body.write_bytes(b'Forbidden');print('403',end='')
else:sys.exit(92)
'''
        for name in ['id', 'stat', 'systemctl', 'caddy', 'curl']:
            (binary / name).write_text(command)
            (binary / name).chmod(0o755)
        result = subprocess.run(['bash', str(source / 'reload-config.sh')], env={**os.environ, 'PATH': str(binary) + os.pathsep + os.environ['PATH'], 'PROBE_ROOT': str(root), 'FAILURE': failure}, capture_output=True, text=True)
        calls = [json.loads(line) for line in (root / 'calls.jsonl').read_text().splitlines()]
        self.assertNotIn('a' * 64, result.stdout + result.stderr + str(calls))
        return directory, root, result, calls

    def test_reload_verifies_contract_without_restarting_other_services(self):
        directory, root, result, calls = self.run_reload()
        try:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual((root / 'etc/Caddyfile').read_text(), (root / 'source/Caddyfile').read_text())
            self.assertEqual((root / 'reload-count').read_text(), '1')
            self.assertTrue(list((root / 'backups').glob('*/Caddyfile.original')))
            self.assertTrue(all(call['command'] not in ['docker', 'iptables'] for call in calls))
        finally:
            directory.cleanup()

    def test_failed_validation_does_not_apply_configuration(self):
        directory, root, result, _calls = self.run_reload('validate')
        try:
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual((root / 'etc/Caddyfile').read_text(), 'original configuration\n')
            self.assertFalse((root / 'reload-count').exists())
        finally:
            directory.cleanup()

    def test_failed_reload_or_contract_restores_original_and_reloads_it(self):
        for failure in ['reload', 'health']:
            with self.subTest(failure=failure):
                directory, root, result, _calls = self.run_reload(failure)
                try:
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual((root / 'etc/Caddyfile').read_text(), 'original configuration\n')
                    self.assertEqual((root / 'reload-count').read_text(), '2')
                finally:
                    directory.cleanup()

    def test_backend_deploy_applies_origin_contract_before_image_skip_guard(self):
        source = (ROOT / '.github/workflows/deploy-backend.yml').read_text()
        self.assertLess(source.index('bash ops/lawcast-origin/reload-config.sh'), source.index('if .github/scripts/deploy-change-guard.sh check backend'))
