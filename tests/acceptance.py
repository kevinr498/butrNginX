"""Local-only fixture: validate real native responses, not a simulated server."""
import hashlib
import http.client
import json
from pathlib import Path
import subprocess
import time

ROOT = Path(__file__).resolve().parents[1]
BIN = ROOT / "build/butrNginX"
assets = [("/", "index.html", "text/html"), ("/styles.css", "styles.css", "text/css"),
          ("/app.js", "app.js", "text/javascript")]
proc = subprocess.Popen([str(BIN)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
latencies = []
verified = 0
try:
    for i in range(16):
        route, filename, mime = assets[i % len(assets)]
        expected = (ROOT / "src" / filename).read_bytes()
        start = time.monotonic()
        # A refused connection consumes no accepted-connection budget.
        for attempt in range(50):
            conn = http.client.HTTPConnection("127.0.0.1", 18084, timeout=2)
            try:
                conn.putrequest("GET", route, skip_accept_encoding=True)
                conn.putheader("Connection", "close")
                conn.endheaders()
                break
            except ConnectionRefusedError:
                conn.close()
                time.sleep(.01)
        else:
            raise RuntimeError("native listener unavailable")
        try:
            response = conn.getresponse()
            body = response.read()
            assert response.status == 200, response.status
            assert response.getheader("Content-Type") == mime + "; charset=utf-8"
            assert int(response.getheader("Content-Length")) == len(expected)
            assert response.getheader("Connection") == "close"
            assert body == expected
            verified += 5
        finally:
            conn.close()
        latencies.append((time.monotonic() - start) * 1000)
    assert proc.wait(timeout=3) == 0
    verified += 1
finally:
    if proc.poll() is None:
        proc.kill()
    proc.communicate()
assert BIN.read_bytes()[:4] == b"\x7fELF"
verified += 1
print(json.dumps({"checks": verified, "requests": 16,
    "binary_bytes": BIN.stat().st_size, "sha256": hashlib.sha256(BIN.read_bytes()).hexdigest(),
    "median_ms": sorted(latencies)[len(latencies)//2],
    "max_ms": max(latencies), "profile": "sequential loopback; startup retry included"}, indent=2))
