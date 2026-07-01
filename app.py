"""
Sample Python Fraud Detection Service
Intentionally contains security vulnerabilities to test PR Security Guard.
DO NOT use this code in production.
"""

import os
import subprocess
import pickle
import yaml
from flask import Flask, request, jsonify

app = Flask(__name__)

# ── CRITICAL: Hardcoded secrets ────────────────────────────────────────────
API_KEY = "sk-live-pQ7rT2vW5xZ9aB3cD6eF1gH4jL8nM0"
SECRET_KEY = "FraudDetection@Prod2024!Secret"
DB_PASSWORD = "Lloyds@FraudDB2024"

DATABASE_URL = "postgresql://admin:SuperSecret456@fraud-db.internal:5432/fraud_detection"


# ── HIGH: SQL injection via string formatting ──────────────────────────────
@app.route('/transaction/<transaction_id>')
def get_transaction(transaction_id):
    query = "SELECT * FROM transactions WHERE id = '%s'" % transaction_id
    cursor.execute(query)
    return jsonify(cursor.fetchone())


# ── HIGH: Command injection via subprocess with shell=True ─────────────────
@app.route('/run-analysis', methods=['POST'])
def run_analysis():
    account_id = request.json.get('account_id')
    result = subprocess.run(
        "analyze_fraud.sh " + account_id,
        shell=True,
        capture_output=True
    )
    return jsonify({"output": result.stdout.decode()})


# ── HIGH: Insecure deserialization with pickle ──────────────────────────────
@app.route('/load-model', methods=['POST'])
def load_model():
    model_data = request.data
    model = pickle.loads(model_data)  # Never unpickle untrusted data!
    return jsonify({"status": "loaded"})


# ── HIGH: eval() with user input ────────────────────────────────────────────
@app.route('/calculate-risk', methods=['POST'])
def calculate_risk():
    formula = request.json.get('formula')
    risk_score = eval(formula)  # Remote code execution risk
    return jsonify({"risk_score": risk_score})


# ── MEDIUM: Sensitive data in logs ──────────────────────────────────────────
@app.route('/verify-card', methods=['POST'])
def verify_card():
    card_number = request.json.get('card_number')
    cvv = request.json.get('cvv')
    print(f"Verifying card: {card_number} CVV: {cvv}")
    return jsonify({"verified": True})


# ── MEDIUM: Unsafe YAML loading ──────────────────────────────────────────────
@app.route('/load-config', methods=['POST'])
def load_config():
    config_data = request.data
    config = yaml.load(config_data, Loader=yaml.Loader)  # Use safe_load instead
    return jsonify(config)


# ── MEDIUM: CORS wildcard ────────────────────────────────────────────────────
@app.after_request
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    return response


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
