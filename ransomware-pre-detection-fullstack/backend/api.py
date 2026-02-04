from flask import Flask, jsonify, request
import subprocess
import os

app = Flask(__name__)

@app.route('/api/risk', methods=['GET'])
def get_risk():
    try:
        # Call the main.py script to get the current risk score
        result = subprocess.run(['python', 'main.py'], capture_output=True, text=True)
        risk_score = extract_risk_score(result.stdout)
        return jsonify({'risk_score': risk_score}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/status', methods=['GET'])
def get_status():
    # Check if the LOCKDOWN.flag file exists
    lockdown_status = os.path.exists('LOCKDOWN.flag')
    return jsonify({'lockdown': lockdown_status}), 200

def extract_risk_score(output):
    # Extract the risk score from the output of main.py
    for line in output.splitlines():
        if "RISK SCORE =" in line:
            return int(line.split('=')[1].strip())
    return 0

if __name__ == '__main__':
    app.run(debug=True)