import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "dev")


@app.route("/")
def index():
    return jsonify({
        "message": "Flask application is running",
        "version": APP_VERSION,
        "instance": socket.gethostname()
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "version": APP_VERSION,
        "instance": socket.gethostname()
    }), 200
