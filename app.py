from flask import Flask, render_template, request, session, redirect

app = Flask(__name__)
app.secret_key = "secret123"

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        session["user"] = request.form["user"]
        return redirect("/home")

    return render_template("login.html")

@app.route("/home")
def home():
    if "user" in session:
        return f"Welcome {session['user']} 😎"
    return redirect("/")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
