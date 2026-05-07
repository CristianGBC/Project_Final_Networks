
from flask import Flask, request, jsonify
import time
import threading
from waitress import serve

app = Flask(__name__)

active_requests = 0
lock = threading.Lock()

@app.route("/test")
def test():
    global active_requests

    with lock:
        active_requests += 1
        current = active_requests
    print(f"Request received | In progress: {current}")

    time.sleep(0.3)

    with lock:
        active_requests -= 1

    return "Server running"

if __name__ == "__main__":
    WORKERS = 500
    print(f"Server running on :5000 (workers={WORKERS})")
    serve(app, host="0.0.0.0", port=5000, threads=WORKERS)