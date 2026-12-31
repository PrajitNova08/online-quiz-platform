import json
import secrets
from uuid import uuid4

from app.d1_database import connect_d1


def publish_atomic(title, questions, mode, count, students,
                   uploaded_file=None, user_id=None):
    rng = secrets.SystemRandom()
    pool = list(range(len(questions)))
    allocations = []

    if mode == "unique":
        rng.shuffle(pool)

    if mode != "standard":
        for index in range(students):
            selected = (
                pool[index * count:(index + 1) * count]
                if mode == "unique"
                else rng.sample(pool, count)
            )
            allocations.append({
                "code": secrets.token_urlsafe(16),
                "questions": selected
            })

    payload = json.dumps({
        "title": title,
        "questions": questions,
        "mode": mode,
        "count": count,
        "allocations": allocations
    }, ensure_ascii=False, separators=(",", ":"))

    request_id = uuid4().hex

    operations = [
        (
            "INSERT INTO quiz_publish_requests (id, payload) VALUES (?, ?)",
            (request_id, payload)
        )
    ]

    if uploaded_file is not None:
        filename, content = uploaded_file
        operations.append((
            """
            INSERT INTO uploaded_files
            (filename, file_content, file_size,
             question_count, uploaded_by)
            VALUES (?, ?, ?, ?, ?)
            """,
            (filename, content, len(content), len(questions), user_id)
        ))

    operations.append((
        "SELECT quiz_id FROM quiz_publish_requests WHERE id = ?",
        (request_id,)
    ))

    operations.append((
        "DELETE FROM quiz_publish_requests WHERE id = ?",
        (request_id,)
    ))

    db = connect_d1()
    results = db.batch(operations)
    return results[-2].fetchone()["quiz_id"]
