from flask import Flask, render_template, jsonify
import json
import os

from monitoring.ping_checker import check_ping
from monitoring.history_manager import update_history, get_last_down

app = Flask(__name__)

BANKS_FOLDER = "banks"

def load_bank(bank_id):
    file_path = os.path.join(BANKS_FOLDER, f"{bank_id}.json")
    with open(file_path, "r") as f:
        return json.load(f)

@app.route("/")
def index():
    try:
        banks = [f.split(".")[0] for f in os.listdir(BANKS_FOLDER) if f.endswith('.json')]
    except FileNotFoundError:
        banks = []
    return render_template("index.html", banks=banks)

@app.route("/bank/<bank_id>")
def bank_page(bank_id):
    bank = load_bank(bank_id)
    return render_template("bank.html", bank=bank, bank_id=bank_id)

@app.route("/api/status/<bank_id>")
def api_status(bank_id):
    bank = load_bank(bank_id)
    result = []

    for b in bank.get("branches", []):
        r = check_ping(b["ip"])
        update_history(b["ip"], r["status"])

        result.append({
            "branch": b["name"],
            "ip": b["ip"],
            "status": r["status"],
            "latency": r["latency"],
            "last_down": get_last_down(b["ip"])
        })

    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
