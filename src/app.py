from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def main():
    return render_template("index.html")


@app.route("/target_scan", methods=["POST"])
def scan():
    if request.method == "POST":
        target = request.form["target"]
        print(target)
        return "<h1> Hello, World! </h1>"
    else:
        return render_template("index.html")
