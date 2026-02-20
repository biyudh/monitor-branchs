import json
import os
from datetime import datetime

HISTORY_FILE = "monitor_history.json"

def load_history():
    if not os.path.exists(HISTORY_FILE):
        return {}
    try:
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return {}

def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

def update_history(ip, status):
    history = load_history()

    if ip not in history:
        history[ip] = {
            "last_down": None,
            "last_status": None
        }

    if status == "DOWN":
        history[ip]["last_down"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    history[ip]["last_status"] = status
    save_history(history)

def get_last_down(ip):
    history = load_history()
    return history.get(ip, {}).get("last_down", None)
