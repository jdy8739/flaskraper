from flask import Flask, render_template

app = Flask("flaskraper")


@app.route("/")
def home():
    return render_template("home.html")

app.run("localhost", 3333)