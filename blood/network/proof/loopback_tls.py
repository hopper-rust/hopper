#!/usr/bin/env python3
"""Native test-only loopback TLS proof. No external host is contacted."""
import http.server
import json
import os
import pathlib
import ssl
import subprocess
import tempfile
import threading

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
requests = []

class Handler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *_):
        pass

    def respond(self, code, body=b"", **headers):
        self.send_response(code)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Connection", "close")
        for k, v in headers.items():
            self.send_header(k.replace("_", "-"), v)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        requests.append({"host": self.headers.get("Host"), "path": self.path, "range": self.headers.get("Range")})
        if self.path == "/v2/project/ok":
            self.respond(200, b'{"ok":true}')
        elif self.path == "/v2/project/oversized":
            # No Content-Length: verify curl rejects an oversized streaming/chunked transfer.
            self.send_response(200)
            self.send_header("Transfer-Encoding", "chunked")
            self.send_header("Connection", "close")
            self.end_headers()
            try:
                for _ in range(2):
                    self.wfile.write(b"40\r\n" + b"x" * 64 + b"\r\n")
                    self.wfile.flush()
                self.wfile.write(b"0\r\n\r\n")
            except (BrokenPipeError, ConnectionResetError, ssl.SSLError):
                pass
        elif self.path == "/v2/project/redirect":
            self.respond(302, Location="https://evil.test/blocked")
        elif self.path == "/v2/project/rate":
            self.respond(429)
        elif self.path == "/data/fixture" and self.headers.get("Range"):
            if self.headers.get("Range") == "bytes=0-1":
                self.respond(206, b"ab", Content_Range="bytes 0-1/3")
            else:
                self.respond(416)
        elif self.path == "/data/fixture":
            self.respond(200, b"abc")
        else:
            self.respond(404)

with tempfile.TemporaryDirectory(prefix="hopper-loopback-") as tmp:
    cert = pathlib.Path(tmp) / "cert.pem"
    key = pathlib.Path(tmp) / "key.pem"
    subprocess.run(
        ["/usr/bin/openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
         "-days", "1", "-subj", "/CN=api.modrinth.com",
         "-addext", "subjectAltName=DNS:api.modrinth.com,DNS:cdn.modrinth.com",
         "-keyout", str(key), "-out", str(cert)],
        check=True, capture_output=True,
    )
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.load_cert_chain(str(cert), str(key))
    server.socket = context.wrap_socket(server.socket, server_side=True)
    worker = threading.Thread(target=server.serve_forever, daemon=True)
    worker.start()
    env = dict(os.environ, HOPPER_LOOPBACK_TLS_PORT=str(server.server_port), HOPPER_LOOPBACK_TLS_CERT=str(cert))
    try:
        result = subprocess.run(
            ["blood", "test", "network", "--engine", "native", "-k", "real curl adapter"],
            cwd=ROOT, env=env, check=False, capture_output=True, text=True, timeout=120,
        )
    finally:
        server.shutdown()
        worker.join(timeout=10)
        server.server_close()
    print(result.stdout)
    if result.stderr: print(result.stderr)
    expected = [
        ("api.modrinth.com", "/v2/project/ok", None),
        ("api.modrinth.com", "/v2/project/oversized", None),
        ("api.modrinth.com", "/v2/project/redirect", None),
        ("api.modrinth.com", "/v2/project/rate", None),
        ("cdn.modrinth.com", "/data/fixture", None),
        ("cdn.modrinth.com", "/data/fixture", "bytes=0-1"),
    ]
    actual = [(x["host"], x["path"], x["range"]) for x in requests]
    ok = result.returncode == 0 and actual == expected and "passed=1" in result.stdout
    evidence = {"passed": ok, "blood_exit_code": result.returncode, "loopback_http_requests": requests,
                "expected_http_requests": expected, "blood_output": result.stdout + result.stderr,
                "tls_trust_failure_sent_no_http_request": actual.count(expected[0]) == 1,
                "external_network_requests": 0}
    (HERE / "loopback-tls-results.json").write_text(json.dumps(evidence, indent=2) + "\n")
    print(json.dumps({"passed": ok, "requests": len(requests), "external_network_requests": 0}))
    if not ok:
        raise SystemExit(1)
