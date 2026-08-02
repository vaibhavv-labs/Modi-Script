import os
import sys
from io import StringIO
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS

# Add root directory to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from modiscript.api import ModiScript
from modiscript.utils import ErrorHandler

app = Flask(__name__, static_folder=".", template_folder=".")
CORS(app)

ms = ModiScript()


@app.route("/", methods=["GET"])
def index():
    return send_file("index.html")


@app.route("/run", methods=["POST"])
@app.route("/", methods=["POST"])
def run():
    body = request.get_json(silent=True) or {}
    code = body.get("code")
    if not code:
        return jsonify({"error": "No code provided."}), 400

    try:
        out = ms.run_code(code)
        return jsonify({"out": out}), 200
    except ErrorHandler as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

