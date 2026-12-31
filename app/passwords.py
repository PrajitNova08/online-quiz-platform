import os
import json
from werkzeug.security import check_password_hash


def verify_password(stored_hash, password):
    if os.getenv("DATABASE_BACKEND") != "d1":
        return check_password_hash(stored_hash, password)

    from flask import request
    from pyodide.ffi import run_sync

    async def verify():
        auth = request.environ["workers.env"].AUTH

        response = await auth.fetch(
            "https://auth.internal/verify",
            method="POST",
            headers={"Content-Type": "application/json"},
            body=json.dumps({
                "stored_hash": stored_hash,
                "password": password
            })
        )

        if not response.ok:
            raise RuntimeError("Authentication service unavailable")

        result = await response.json()
        return bool(result["valid"])

    return run_sync(verify())
