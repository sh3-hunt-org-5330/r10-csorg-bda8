import sqlite3
from flask import Flask, request
app = Flask(__name__)

@app.route("/u")
def u():
    name = request.args.get("name")
    conn = sqlite3.connect("x.db")
    return str(conn.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchall())
