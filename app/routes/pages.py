"""Server-rendered pages + form/JSON auth (signup, login, home)."""

from flask import (
    Blueprint,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

from ..db import get_db

bp = Blueprint("pages", __name__)


@bp.route("/", methods=["GET"])
def index():
    return render_template("signup.html")


@bp.route("/home", methods=["GET"])
def home():
    return render_template("home.html")


@bp.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            flash("Passwords do not match!", "error")
            return redirect(url_for("pages.signup"))

        db = get_db()
        existing = db.execute(
            "SELECT 1 FROM users WHERE username = ?", (username,)
        ).fetchone()
        if existing:
            flash("Username already exists!", "error")
            return redirect(url_for("pages.signup"))

        db.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, generate_password_hash(password, method="pbkdf2:sha256")),
        )
        db.commit()

        flash("Signup successful!", "success")
        return redirect(url_for("pages.login"))

    return render_template("signup.html")


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.is_json:
            data = request.get_json()
            username = data.get("username")
            password = data.get("password")
        else:
            username = request.form["username"]
            password = request.form["password"]

        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()

        if not user or not check_password_hash(user["password"], password):
            if request.is_json:
                return jsonify({"error": "Invalid username or password"}), 401
            flash("Invalid username or password!", "error")
            return redirect(url_for("pages.login"))

        user_data = {
            "id": user["id"],
            "username": user["username"],
            "email": user["email"],
        }
        if request.is_json:
            return jsonify(user_data), 200

        flash("Login successful!", "success")
        return redirect(url_for("pages.home"))

    return render_template("login.html")
