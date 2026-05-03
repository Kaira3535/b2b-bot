from flask import Flask, render_template, request
import sqlite3
from bot import run_bot

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        sms_code = request.form.get("sms")
        result = run_bot(sms_code)
        return render_template("index.html", result=result)
    return render_template("index.html", result=None)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
