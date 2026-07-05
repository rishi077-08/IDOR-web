from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "rishi_secret"

# Fake users (No Database)
users = {
    1: {
        "username": "alice",
        "email": "alice@example.com",
        "balance": "$5,000"
    },
    2: {
        "username": "bob",
        "email": "bob@example.com",
        "balance": "$12,500"
    },
    3: {
        "username": "charlie",
        "email": "charlie@example.com",
        "balance": "$30,000"
    }
}

@app.route("/")
def home():
    if "user_id" in session:
        return redirect("/dashboard")
    return redirect("/login")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]

        for uid, user in users.items():
            if user["username"] == username:
                session["user_id"] = uid
                session["username"] = username
                return redirect("/dashboard")

        return "User not found"

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect("/login")

    return render_template("dashboard.html")


# -------------------------
# Intentional IDOR Bug
# -------------------------
@app.route("/profile/<int:user_id>")
def profile(user_id):

    # ❌ No authorization check
    user = users.get(user_id)

    if not user:
        return "User Not Found"

    return render_template("profile.html", user=user, id=user_id)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)