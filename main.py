# ...existing code...
import os
import time
import logging
from entropy import file_entropy
from intent_engine import calculate_risk
from monitor import count_changes, event_rate
from responder import respond

import argparse

# configure logging to console + rpd.log
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("rpd.log", mode="a", encoding="utf-8"),
    ],
)

parser = argparse.ArgumentParser()
parser.add_argument("--window", type=float, default=0.5, help="Sliding window (s) for event rate")
parser.add_argument("--ema-alpha", type=float, default=0.7, help="EMA alpha for smoothing file rate")
parser.add_argument("--poll", type=float, default=0.1, help="Poll sleep in seconds")
parser.add_argument("--consecutive", type=int, default=1, help="Number of consecutive risk hits required to trigger respond")
parser.add_argument("--risk-threshold", type=int, default=50, help="Risk threshold to trigger respond (0-100)")
args = parser.parse_args()

TEST_DIR = "test_files"
os.makedirs(TEST_DIR, exist_ok=True)

logging.info("🟢 Ransomware PreDetection System Started - main.py:33")
logging.info("👀 Monitoring test_files directory... - main.py:34")

# Initialize baseline dictionary
baseline_entropy = {}

# Initial baseline entropy (only existing files)
for file in os.listdir(TEST_DIR):
    path = os.path.join(TEST_DIR, file)
    if os.path.isfile(path):
        baseline_entropy[path] = file_entropy(path)

# Seed monitor snapshot so we don't treat existing files as new
count_changes(TEST_DIR)

# Configurable parameters
FILE_RATE_EMA_ALPHA = args.ema_alpha
file_rate_ema = 0.0
WINDOW_SECONDS = args.window
POLL_SLEEP = args.poll
CONSECUTIVE_REQUIRED = max(1, args.consecutive)

consec = 0

try:
    while True:
        time.sleep(POLL_SLEEP)  # polling interval

        # use sliding-window event rate (events/sec) and smooth with EMA
        current_rate = event_rate(WINDOW_SECONDS)
        file_rate_ema = FILE_RATE_EMA_ALPHA * current_rate + (1 - FILE_RATE_EMA_ALPHA) * file_rate_ema

        # still call count_changes to update monitor snapshots and event timestamps
        _ = count_changes(TEST_DIR)

        entropy_change = 0
        for file in os.listdir(TEST_DIR):
            path = os.path.join(TEST_DIR, file)
            if os.path.isfile(path):
                new_entropy = file_entropy(path)
                old_entropy = baseline_entropy.get(path, new_entropy)
                entropy_change += abs(new_entropy - old_entropy)

        risk = calculate_risk(file_rate_ema, entropy_change)

        # Debug output (show raw and smoothed rate)
        logging.info(f"rate={current_rate:.2f}/s, rate_ema={file_rate_ema:.2f}/s, entropy_change={entropy_change:.2f}, risk={risk} - main.py:79")

        if risk >= args.risk_threshold:
            consec += 1
        else:
            consec = 0

        if consec >= CONSECUTIVE_REQUIRED:
            if respond(risk):
                logging.warning(f"🚨 RISK SCORE = {risk} - main.py:88")
                break
except KeyboardInterrupt:
    logging.info("🛑 Stopping monitoring (KeyboardInterrupt) - main.py:91")