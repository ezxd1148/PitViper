from flask import Flask, render_template, request
import ctypes

scanner = ctypes.CDLL("src/lib/libscanner.so")

app = Flask(__name__)


@app.route("/")
def main():
    return render_template("index.html")


@app.route("/target_scan", methods=["POST"])
def scan():
    if request.method == "POST":
        a = ctypes.c_int32(int(request.form["number1"]))
        b = ctypes.c_int32(int(request.form["number2"]))
        sum = scanner.add(a, b)
        return f"<h1>{sum}</h1>"
    else:
        return render_template("index.html")
