from psycopg import rows
import psycopg2
import psycopg
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        a=request.form["username"]
        b=request.form["password"]
        conn = psycopg.connect("postgresql://db1_795b_user:gPFJengQO7U7liVdfDQl3sh23bYt2Afd@dpg-dcd4v7kipgvc73a9ud20-a.virginia-postgres.render.com/db1_795b")
        cur = conn.cursor()

        cur.execute("SELECT * FROM users where username = %s and password =%s  ",(a,b))

        rows = cur.fetchone()

        if rows:
            return render_template("dashboard.html")
        else:
            return redirect(url_for("home"))

        cur.close()
        conn.close()

    return render_template("index.html")


@app.route("/signup", methods=["POST", "GET"])
def signup():

    if request.method == "POST":
        con= psycopg2.connect("postgresql://db1_795b_user:gPFJengQO7U7liVdfDQl3sh23bYt2Afd@dpg-dcd4v7kipgvc73a9ud20-a/db1_795b")

        cur=con.cursor()
        username = request.form["username"]
        password = request.form["password"]
        cur.execute("""
        INSERT INTO users (username, password)
        VALUES (%s, %s)
        """, (username, password))

        con.commit()


        cur.close()
        con.close()
    

     
        return redirect(url_for("login"))
    return render_template("signup.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
