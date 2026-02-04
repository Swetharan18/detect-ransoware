import os
import time
from flask import Flask, jsonify
from entropy import file_entropy
from intent_engine import calculate_risk
from monitor import count_changes
from responder import respond

app = Flask(__name__)

TEST_DIR = "test_files"
os.makedirs(TEST_DIR, exist_ok=True)

# Initialize baseline dictionary
baseline_entropy = {}

# Initial baseline entropy (only existing files)
for file in os.listdir(TEST_DIR):
    path = os.path.join(TEST_DIR, file)
    if os.path.isfile(path):
        baseline_entropy[path] = file_entropy(path)

# Seed monitor snapshot so we don't treat existing files as new
count_changes(TEST_DIR)

@app.route('/api/risk', methods=['GET'])
def get_risk():
    current_rate = 0.0
    entropy_change = 0.0

    # Calculate current risk
    _ = count_changes(TEST_DIR)
    for file in os.listdir(TEST_DIR):
        path = os.path.join(TEST_DIR, file)
        if os.path.isfile(path):
            new_entropy = file_entropy(path)
            old_entropy = baseline_entropy.get(path, new_entropy)
            entropy_change += abs(new_entropy - old_entropy)

    risk = calculate_risk(current_rate, entropy_change)
    return jsonify({'risk': risk})

@app.route('/api/status', methods=['GET'])
def get_status():
    # Check if lockdown is triggered
    lockdown_status = os.path.exists("LOCKDOWN.flag")
    return jsonify({'lockdown': lockdown_status})

if __name__ == '__main__':
    print("🟢 Ransomware Pre-Detection Backend Started")
    app.run(host='0.0.0.0', port=5000)