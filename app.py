from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    fruits = ["apple", "banana", "mango"]
    return render_template("index.html", name="Robel", fruits=fruits)

app.run(debug=True)