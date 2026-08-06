from flask import Flask, render_template, request, redirect, send_from_directory, session
from cryptography.fernet import Fernet
import os

app = Flask(__name__)
app.secret_key = "codsoft_secret"

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Generate encryption key
key = Fernet.generate_key()
cipher = Fernet(key)

# Simple login credentials
USERNAME = "admin"
PASSWORD = "admin123"


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == USERNAME and password == PASSWORD:
            session["user"] = username
            return redirect("/dashboard")
        else:
            return "Invalid Username or Password"

    return render_template("login.html")


@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():

    if "user" not in session:
        return redirect("/")

    if request.method == "POST":

        file = request.files["file"]

        if file:

            data = file.read()

            encrypted = cipher.encrypt(data)

            filename = file.filename + ".enc"

            with open(os.path.join(UPLOAD_FOLDER, filename), "wb") as f:
                f.write(encrypted)

            return f"File uploaded and encrypted successfully!<br><a href='/download/{filename}'>Download Encrypted File</a>"

    return render_template("dashboard.html")


@app.route("/download/<filename>")
def download(filename):

    return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)


@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)