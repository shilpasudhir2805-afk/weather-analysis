import os
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["POST", "GET"])
def login():
    return render_template("index.html")


@app.route("/signup", methods=["POST", "GET"])
def signup():
    return render_template("signup.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
