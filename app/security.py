
import os
import secrets
from flask import request, session, abort, Response
from app import app

app.secret_key = os.environ.get("EVALORA_SECRET") or secrets.token_hex(32)
app.config.update(SESSION_COOKIE_SAMESITE="Lax", SESSION_COOKIE_HTTPONLY=True,
                  SESSION_COOKIE_SECURE=bool(os.getenv("RENDER")),
                  TEACHER_PASSWORD=os.getenv("EVALORA_PASSWORD", ""))

@app.template_global()
def csrf_token():
    return session.setdefault("_csrf", secrets.token_urlsafe(32))

@app.before_request
def secure_requests():
    if request.method == "POST":
        token = request.form.get("_csrf", "")
        if not token or not secrets.compare_digest(token.encode(), session.get("_csrf", "").encode()):
            abort(403)
    if request.endpoint in {"create", "teacher_dashboard", "view_results", "attempt_detail", "bulk_import", "question_template", "allocation_codes"}:
        auth = request.authorization
        password = app.config["TEACHER_PASSWORD"]
        if not (password and auth and auth.type == "basic" and auth.username == "teacher"
                and secrets.compare_digest((auth.password or "").encode(), password.encode())):
            return Response("Teacher credentials required", 401,
                            {"WWW-Authenticate": 'Basic realm="Evalora"'})

@app.after_request
def private_pages(response):
    if request.endpoint != "static":
        response.headers["Cache-Control"] = "no-store"
    return response
