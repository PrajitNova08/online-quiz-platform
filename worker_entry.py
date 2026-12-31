import os

os.environ["DATABASE_BACKEND"] = "d1"

from workers import wsgi
from app import app
from app.worker_sessions import WorkerSessionInterface

app.session_interface = WorkerSessionInterface()
app.config["SESSION_COOKIE_SECURE"] = True

Default = wsgi.entrypoint(app)
