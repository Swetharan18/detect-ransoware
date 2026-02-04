import http.server
import socketserver
import json
from pathlib import Path

LOG_PATH = Path("rpd.log")
PORT = 5000
TAIL_LINES = 200

class Handler(http.server.BaseHTTPRequestHandler):
    def _set_headers(self, code=200, content_type="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        if self.path != "/logs":
            self._set_headers(404, "text/plain")
            self.wfile.write(b"Not found")
            return
        lines = []
        if LOG_PATH.exists():
            try:
                with LOG_PATH.open("r", encoding="utf-8", errors="ignore") as f:
                    buf = f.readlines()[-TAIL_LINES:]
                    lines = [l.rstrip("\n") for l in buf]
            except Exception:
                lines = ["<error reading log>"]
        payload = json.dumps({"lines": lines})
        self._set_headers(200, "application/json")
        self.wfile.write(payload.encode("utf-8"))

if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
        print(f"Log server running on http://127.0.0.1:{PORT}/logs - log_server.py:44")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            httpd.shutdown()