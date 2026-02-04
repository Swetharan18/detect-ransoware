import http.server
import socketserver
import json
import os
import time
import logging
from pathlib import Path
from entropy import file_entropy
from intent_engine import calculate_risk
from monitor import count_changes, event_rate
from responder import respond
import threading

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("rpd.log", mode="a", encoding="utf-8"),
    ],
)

LOG_PATH = Path("rpd.log")
TEST_DIR = "test_files"
PORT = 8888

# Initialize baseline
baseline_entropy = {}
os.makedirs(TEST_DIR, exist_ok=True)

for file in os.listdir(TEST_DIR):
    path = os.path.join(TEST_DIR, file)
    if os.path.isfile(path):
        baseline_entropy[path] = file_entropy(path)

count_changes(TEST_DIR)

class CombinedHandler(http.server.BaseHTTPRequestHandler):
    def _set_headers(self, code=200, content_type="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()

    def do_GET(self):
        if self.path == "/":
            self._set_headers(200, "text/html")
            with open("dashboard.html", "rb") as f:
                self.wfile.write(f.read())
        elif self.path == "/logs":
            lines = []
            if LOG_PATH.exists():
                try:
                    with LOG_PATH.open("r", encoding="utf-8", errors="ignore") as f:
                        buf = f.readlines()[-200:]
                        lines = [l.rstrip("\n") for l in buf]
                except Exception:
                    lines = ["<error reading log>"]
            payload = json.dumps({"lines": lines})
            self._set_headers(200, "application/json")
            self.wfile.write(payload.encode("utf-8"))
        else:
            self._set_headers(404, "text/plain")
            self.wfile.write(b"Not found")

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def log_message(self, format, *args):
        pass  # Suppress log messages

def detector_loop():
    """Run the detector in background"""
    FILE_RATE_EMA_ALPHA = 0.7
    file_rate_ema = 0.0
    risk_threshold = 50
    consecutive_hits = 0
    
    logging.info("🟢 Ransomware PreDetection Started")
    logging.info("👀 Monitoring test_files directory")
    
    while True:
        try:
            time.sleep(0.1)
            
            # Count changes
            file_count = count_changes(TEST_DIR)
            file_rate_ema = FILE_RATE_EMA_ALPHA * file_count + (1 - FILE_RATE_EMA_ALPHA) * file_rate_ema
            
            # Calculate entropy
            entropy_change = 0
            for file in os.listdir(TEST_DIR):
                path = os.path.join(TEST_DIR, file)
                if os.path.isfile(path) and path in baseline_entropy:
                    current = file_entropy(path)
                    baseline = baseline_entropy[path]
                    entropy_change += abs(current - baseline)
            
            # Calculate risk
            risk = calculate_risk(file_rate_ema, entropy_change)
            
            # Log if activity
            if file_count > 0 or entropy_change > 0:
                logging.info(f"Files: {file_count} | Entropy: {entropy_change:.2f} | Risk: {risk}")
            
            # Check threshold
            if risk >= risk_threshold:
                consecutive_hits += 1
                if consecutive_hits == 1:
                    logging.warning(f"⚠️ Risk threshold exceeded: {risk}")
                if consecutive_hits >= 1:
                    logging.critical(f"🚨 LOCKDOWN TRIGGERED - Risk: {risk}")
                    respond(risk)
                    consecutive_hits = 0
            else:
                consecutive_hits = 0
                
        except Exception as e:
            logging.error(f"Detector error: {e}")

if __name__ == "__main__":
    # Start detector in background
    detector_thread = threading.Thread(target=detector_loop, daemon=True)
    detector_thread.start()
    
    # Start web server
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("0.0.0.0", PORT), CombinedHandler) as httpd:
        print(f"\n{'='*60}")
        print(f"🚀 Ransomware Detector Dashboard")
        print(f"{'='*60}")
        print(f"🌐 Open: http://127.0.0.1:{PORT}")
        print(f"📊 Monitoring: {TEST_DIR}/")
        print(f"📝 Logs: rpd.log")
        print(f"{'='*60}\n")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n✋ Shutting down...")
            httpd.shutdown()
