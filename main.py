import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

APPS_SCRIPT_URL = os.environ.get("APPS_SCRIPT_URL", "")

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "ok", "message": "Tracker server activo"})

@app.route("/agregar", methods=["POST"])
def agregar():
    token = request.headers.get("X-Token", "")
    if token != os.environ.get("SECRET_TOKEN", ""):
        return jsonify({"status": "error", "message": "No autorizado"}), 401

    data = request.get_json()
    if not data:
        return jsonify({"status": "error", "message": "No se recibieron datos"}), 400

    try:
        resp = requests.post(APPS_SCRIPT_URL, json=data, timeout=15)
        return jsonify({"status": "ok", "message": "Fila agregada"}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
