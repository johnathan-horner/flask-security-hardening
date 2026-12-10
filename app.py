from flask import Flask, request
import sqlite3
import subprocess
import yaml

app = Flask(__name__)


@app.route("/user")
def get_user():
    name = request.args.get("name")
    conn = sqlite3.connect("app.db")
    rows = conn.execute("SELECT * FROM users WHERE name = '%s'" % name).fetchall()
    return str(rows)


@app.route("/ping")
def ping():
    host = request.args.get("host")
    return subprocess.check_output("ping -c 1 " + host, shell=True)


@app.route("/config", methods=["POST"])
def config():
    data = yaml.load(request.data, Loader=yaml.Loader)
    return str(data)


if __name__ == "__main__":
    app.run(debug=True)
