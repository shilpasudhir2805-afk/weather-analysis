import psycopg2
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

DATABASE_URL = "postgresql://db1_795b_user:YOUR_PASSWORD@YOUR_HOST.render.com/db1_795b"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        con = psycopg2.connect(DATABASE_URL)
        cur = con.cursor()
        cur.execute(
            "SELECT * FROM users WHERE username = %s AND password = %s",
            (username, password),
        )
        row = cur.fetchone()
        cur.close()
        con.close()

        if row:
            return render_template("dashboard.html")
        return redirect(url_for("home"))

    return render_template("index.html")


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        con = psycopg2.connect(DATABASE_URL)
        cur = con.cursor()
        cur.execute(
            "INSERT INTO users (username, password) VALUES (%s, %s)",
            (username, password),
        )
        con.commit()
        cur.close()
        con.close()

        return redirect(url_for("login"))

    return render_template("signup.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)