import os
import secrets

from flask import request, session, abort, redirect, url_for
from app import app
from app.auth import current_user

if os.getenv("DATABASE_BACKEND") != "d1":
    app.secret_key = (
        os.environ.get("EVALORA_SECRET")
        or secrets.token_hex(32)
    )

app.config.update(
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SECURE=bool(os.getenv("RENDER"))
)

TEACHER_ENDPOINTS = {
    "reuse_question_file",
    "saved_question_bank",
    "create",
    "teacher_dashboard",
    "view_results",
    "attempt_detail",
    "bulk_import",
    "question_template",
    "allocation_codes"
}

@app.template_global()
def csrf_token():
    return session.setdefault(
        "_csrf", secrets.token_urlsafe(32)
    )

@app.before_request
def secure_requests():

    if request.method == "POST":
        token = request.form.get("_csrf", "")
        expected = session.get("_csrf", "")

        if not token or not secrets.compare_digest(
            token.encode(), expected.encode()
        ):
            abort(403)

    if request.endpoint in TEACHER_ENDPOINTS:
        user = current_user()

        if not user:
            return redirect(url_for("login"))

        if user["role"] != "teacher":
            abort(403)

@app.after_request
def private_pages(response):

    if request.endpoint != "static":
        response.headers["Cache-Control"] = "no-store"

    return response
