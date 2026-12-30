from contextlib import closing

from flask import (
    render_template, request, session,
    redirect, url_for
)

from werkzeug.security import check_password_hash

from app import app
from app.project import get_connection


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if current_user():
        return redirect(url_for("teacher_dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        with closing(get_connection()) as db:
            user = db.execute("""
                SELECT * FROM users
                WHERE email = ? AND role = 'teacher'
            """, (email,)).fetchone()

        if (
            user
            and len(password) <= 128
            and check_password_hash(
                user["password_hash"], password
            )
        ):
            session.clear()
            session["user_id"] = user["id"]

            return redirect(url_for("teacher_dashboard"))

        error = "Invalid teacher email or password."

    return render_template("login.html", error=error)


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("home"))


def current_user():
    user_id = session.get("user_id")

    if not user_id:
        return None

    with closing(get_connection()) as db:
        return db.execute("""
            SELECT id, full_name, email, role
            FROM users
            WHERE id = ? AND role = 'teacher'
        """, (user_id,)).fetchone()


@app.context_processor
def inject_user():
    return {"current_user": current_user()}


@app.route("/register", methods=["GET", "POST"])
def register():
    return redirect(url_for("home"))


@app.route("/student-dashboard")
def student_dashboard():
    return redirect(url_for("quiz_list"))
