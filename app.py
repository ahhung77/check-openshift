import os
import socket
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return jsonify({
        "status": "ok",
        "pod_name": socket.gethostname(),
        "version": os.getenv("APP_VERSION", "v1.0.0"),
        "message": "Hello from OpenShift Sandbox!"
    })

@app.route("/healthz")
def healthz():
    return "ok", 200

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)
