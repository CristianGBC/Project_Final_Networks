
from flask import Flask, request, jsonify
import time
import threading
from waitress import serve

app = Flask(__name__)

active_requests = 0
lock = threading.Lock()

# RATE LIMITING
client_requests = {}
MAX_REQUESTS = 20
TIME_WINDOW = 1

def is_allowed(ip):
    now = time.time()

    if ip not in client_requests:
        client_requests[ip] = []

    # remove old timestamps
    client_requests[ip] = [t for t in client_requests[ip] if now - t < TIME_WINDOW]

    if len(client_requests[ip]) >= MAX_REQUESTS:
        return False

    client_requests[ip].append(now)
    return True

# -----------------------

@app.route("/test")
def test():
    global active_requests

    ip = request.remote_addr

    if not is_allowed(ip):
        return jsonify({"error": "Too Many Requests"}), 429

    with lock:
        active_requests += 1
        current = active_requests

    print(f"IP: {ip} | Active: {current}")

    time.sleep(0.3)

    with lock:
        active_requests -= 1

    return "Server running"

if __name__ == "__main__":
    WORKERS = 500
    print(f"Server running on :5000 (workers={WORKERS}, rate limiting)")
    serve(app, host="0.0.0.0", port=5000, threads=WORKERS)