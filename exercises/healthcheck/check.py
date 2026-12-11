import subprocess, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/slow": time.sleep(4)
        try:
            self.send_response(500 if self.path == "/bad" else 200); self.end_headers()
        except OSError: pass
    def log_message(self, *a): pass

srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_port}"
target = sys.argv[1] if len(sys.argv) > 1 else str(Path(__file__).parent / "healthcheck.py")
failed = False
for url, want in [(base + "/ok", 0), (base + "/bad", 1), (base + "/slow", 2), ("http://127.0.0.1:1/", 2)]:
    try: got = subprocess.run([sys.executable, target, url], capture_output=True, timeout=8).returncode
    except subprocess.TimeoutExpired: got = "timeout"
    if got != want: failed = True; print(f"falhou: {url} esperava {want}, veio {got}")
print("falhou" if failed else "OK")
sys.exit(int(failed))
