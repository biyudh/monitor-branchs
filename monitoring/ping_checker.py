from ping3 import ping

def check_ping(ip):
    try:
        result = ping(ip, timeout=1)
    except Exception:
        result = None

    if result is None:
        return {
            "status": "DOWN",
            "latency": None
        }
    else:
        return {
            "status": "UP",
            "latency": round(result * 1000, 2)
        }
