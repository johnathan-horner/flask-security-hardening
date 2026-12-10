import re
import sqlite3
import subprocess

import yaml
from flask import Flask, abort, jsonify, request

app = Flask(__name__)

HOST_PATTERN = re.compile(r"^[A-Za-z0-9.-]{1,253}$")


@app.route("/user")
def get_user():
    name = request.args.get("name", "")
    conn = sqlite3.connect("app.db")
    rows = conn.execute("SELECT * FROM users WHERE name = ?", (name,)).fetchall()
    conn.close()
    return jsonify(rows)


@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    if not HOST_PATTERN.match(host):
        abort(400, "Invalid host")
    result = subprocess.run(["ping", "-c", "1", host], capture_output=True, text=True, timeout=5)
    return jsonify({"output": result.stdout})


@app.route("/config", methods=["POST"])
def config():
    data = yaml.safe_load(request.data)
    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=False)
