
import sqlite3
import os
import re
import csv
import io
from contextlib import closing
from app.question_bank import (COLUMNS, import_questions, allocation_settings,
                               create_assignments)
from flask import render_template, request, session, redirect, url_for, Response
from app import app

from flask import render_template_string, abort

app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024


def problem(message, status=400):
    return render_template_string("""
    <!doctype html><html lang="en"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>lessyouknow | {{ status }}</title>
    <link rel="icon" type="image/png" href="{{ url_for('static', filename='img/lessyouknow-mark.png') }}">
    <main style="max-width:36rem;margin:10vh auto;padding:2rem;font:18px system-ui">
    <h1>{{ heading }}</h1><p>{{ message }}</p>
    <p>Use your browser’s Back button to return to the previous page.</p>
    <a href="/">Home</a> · <a href="/quizzes">View quizzes</a></main></html>
    """, status=status, message=message,
        heading={400: "Check your answers or form entries",
                 404: "Page not found", 403: "Access denied", 409: "Quiz already submitted",
                 413: "Submission too large"}[status]), status


@app.errorhandler(404)
def missing_page(error):
    return problem("This page does not exist.", 404)


@app.errorhandler(413)
def oversized(error):
    return problem("Please shorten your submission and try again.", 413)


@app.before_request
def validate_fields():
    for value in (request.view_args or {}).values():
        if isinstance(value, int) and not 1 <= value <= 2**63 - 1:
            abort(404)
    if request.method != "POST":
        return
    limits = {"title": 120, "student_name": 100, "question": 1000,
              "option": 300, "expected": 5000, "keywords": 500, "answer": 5000}
    for key in request.form:
        if len(request.form.getlist(key)) != 1:
            return problem("A field was submitted twice. Please retry.")
        field = key if key in limits else key.split("_")[0]
        limit = limits.get(field)
        if limit and len(request.form[key]) > limit:
            return problem(f"Please limit the {field.replace('_', ' ')} field to {limit} characters.")


DATABASE = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "quiz.db")
)


def get_connection():
    if os.getenv("DATABASE_BACKEND") == "d1":
        from app.d1_database import connect_d1
        return connect_d1()

    backend = os.getenv("DATABASE_BACKEND", "sqlite").lower()

    if backend == "turso":
        from app.cloud_database import connect_cloud
        import tempfile

        replica_path = os.path.join(
            tempfile.gettempdir(),
            f"lessyouknow-{os.getpid()}.db"
        )

        connection = connect_cloud(replica_path)
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    if backend != "sqlite":
        raise RuntimeError("Unsupported database backend")

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db():
    connection = get_connection()
    connection.execute("BEGIN IMMEDIATE")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS uploaded_files (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            file_content BLOB NOT NULL,
            file_size INTEGER NOT NULL,
            question_count INTEGER NOT NULL,
            uploaded_by INTEGER NOT NULL,
            uploaded_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (uploaded_by) REFERENCES users(id)
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL CHECK (
                role IN ('teacher', 'student')
            ),
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS quizzes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            question TEXT NOT NULL,
            option_a TEXT NOT NULL,
            option_b TEXT NOT NULL,
            option_c TEXT NOT NULL,
            option_d TEXT NOT NULL,
            correct_answer TEXT NOT NULL
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quiz_id INTEGER NOT NULL,
            question TEXT NOT NULL,
            option_a TEXT NOT NULL,
            option_b TEXT NOT NULL,
            option_c TEXT NOT NULL,
            option_d TEXT NOT NULL,
            correct_answer TEXT NOT NULL,
            question_type TEXT NOT NULL DEFAULT 'mcq',
            expected_answer TEXT DEFAULT '',
            keywords TEXT DEFAULT '',
            FOREIGN KEY (quiz_id) REFERENCES quizzes(id)
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quiz_id INTEGER NOT NULL,
            student_name TEXT NOT NULL,
            selected_answer TEXT NOT NULL,
            score INTEGER NOT NULL,
            submitted_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (quiz_id) REFERENCES quizzes(id)
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS attempt_answers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            attempt_id INTEGER NOT NULL,
            question_id INTEGER NOT NULL,
            selected_answer TEXT NOT NULL,
            is_correct INTEGER NOT NULL,
            FOREIGN KEY (attempt_id) REFERENCES attempts(id),
            FOREIGN KEY (question_id) REFERENCES questions(id)
        )
    """)

    columns = [
        row["name"]
        for row in connection.execute(
            "PRAGMA table_info(questions)"
        ).fetchall()
    ]

    if "question_type" not in columns:
        connection.execute("""
            ALTER TABLE questions
            ADD COLUMN question_type TEXT NOT NULL DEFAULT 'mcq'
        """)

    if "expected_answer" not in columns:
        connection.execute("""
            ALTER TABLE questions
            ADD COLUMN expected_answer TEXT DEFAULT ''
        """)

    if "keywords" not in columns:
        connection.execute("""
            ALTER TABLE questions
            ADD COLUMN keywords TEXT DEFAULT ''
        """)

    connection.execute("""
        INSERT INTO questions
        (quiz_id, question, option_a, option_b, option_c,
         option_d, correct_answer)
        SELECT
            q.id, q.question, q.option_a, q.option_b,
            q.option_c, q.option_d, q.correct_answer
        FROM quizzes q
        WHERE NOT EXISTS (
            SELECT 1 FROM questions
            WHERE questions.quiz_id = q.id
        )
    """)

    quiz_columns = {row["name"] for row in connection.execute("PRAGMA table_info(quizzes)")}
    if "allocation_mode" not in quiz_columns:
        connection.execute("ALTER TABLE quizzes ADD COLUMN allocation_mode TEXT NOT NULL DEFAULT 'standard'")
    if "questions_per_student" not in quiz_columns:
        connection.execute("ALTER TABLE quizzes ADD COLUMN questions_per_student INTEGER")
    connection.execute("""
        CREATE TABLE IF NOT EXISTS quiz_allocations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quiz_id INTEGER NOT NULL REFERENCES quizzes(id),
            access_code TEXT NOT NULL UNIQUE,
            attempt_id INTEGER UNIQUE REFERENCES attempts(id)
        )
    """)

    for table in ("quiz_allocations", "attempts"):
        columns = {
            row["name"]
            for row in connection.execute(
                f"PRAGMA table_info({table})"
            )
        }

        if "student_id" not in columns:
            connection.execute(
                f"ALTER TABLE {table} ADD COLUMN student_id TEXT"
            )

        connection.execute(f"""
            CREATE UNIQUE INDEX IF NOT EXISTS
            idx_{table}_unique_student
            ON {table}(quiz_id, student_id)
            WHERE student_id IS NOT NULL
        """)

    allocation_columns = {
        row["name"]
        for row in connection.execute(
            "PRAGMA table_info(quiz_allocations)"
        )
    }

    if "student_name" not in allocation_columns:
        connection.execute("""
            ALTER TABLE quiz_allocations
            ADD COLUMN student_name TEXT
        """)

    if "claimed_at" not in allocation_columns:
        connection.execute("""
            ALTER TABLE quiz_allocations
            ADD COLUMN claimed_at TEXT
        """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS allocated_questions (
            allocation_id INTEGER NOT NULL REFERENCES quiz_allocations(id),
            question_id INTEGER NOT NULL REFERENCES questions(id),
            position INTEGER NOT NULL,
            PRIMARY KEY (allocation_id, question_id),
            UNIQUE (allocation_id, position)
        )
    """)
    connection.execute("CREATE INDEX IF NOT EXISTS idx_allocations_quiz ON quiz_allocations(quiz_id)")
    connection.execute("CREATE INDEX IF NOT EXISTS idx_attempt_answers_attempt ON attempt_answers(attempt_id)")

    connection.commit()
    connection.close()


if os.getenv("DATABASE_BACKEND") != "d1":
    init_db()

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/quiz")
def quiz():
    return render_template("quiz.html")


@app.route("/submit", methods=["POST"])
def submit():
    score = 0

    if request.form.get("q1") == "A":
        score += 1

    if request.form.get("q2") == "B":
        score += 1

    return render_template("result.html", score=score, total=2)


@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":

        title = request.form.get("title", "").strip()
        questions_data = []

        for number in range(1, 6):
            question = request.form.get(
                f"question_{number}", ""
            ).strip()

            if not question:
                fields = ("option_a", "option_b", "option_c", "option_d",
                          "expected_answer", "keywords")
                if any(request.form.get(f"{key}_{number}", "").strip() for key in fields):
                    return problem(f"Enter the text for question {number}.")
                continue

            question_type = request.form.get(
                f"question_type_{number}", "mcq"
            )

            if question_type not in ["mcq", "theory"]:
                return problem("Invalid question type.", 400)

            if question_type == "mcq":
                options = [
                    request.form.get(
                        f"option_{letter}_{number}", ""
                    ).strip()
                    for letter in ["a", "b", "c", "d"]
                ]

                correct_answer = request.form.get(
                    f"correct_answer_{number}", ""
                )

                if not all(options) or correct_answer not in [
                    "A", "B", "C", "D"
                ]:
                    return problem(
                        f"Complete all options and the correct answer "
                        f"for question {number}.", 400
                    )

                if len({option.casefold() for option in options}) != 4:
                    return problem(f"Use four distinct options for question {number}.")
                expected_answer = ""
                keywords = ""

            else:
                options = ["", "", "", ""]
                correct_answer = ""

                expected_answer = request.form.get(
                    f"expected_answer_{number}", ""
                ).strip()

                keywords = request.form.get(
                    f"keywords_{number}", ""
                ).strip()

                terms = [term.strip() for term in keywords.split(",") if term.strip()]
                keywords = ", ".join(dict.fromkeys(term.lower() for term in terms))
                if not expected_answer or not keywords:
                    return problem(
                        f"Enter the expected answer and grading "
                        f"keywords for question {number}.", 400
                    )

            questions_data.append((
                question,
                options[0],
                options[1],
                options[2],
                options[3],
                correct_answer,
                question_type,
                expected_answer,
                keywords
            ))

        if not title or not questions_data:
            return problem("Enter a quiz title and at least one question.", 400)

        return publish_quiz(title, questions_data)

    return render_template("create.html")


def publish_quiz(title, questions_data, uploaded_file=None):
    try:
        mode, count, students = allocation_settings(request.form, len(questions_data))
    except ValueError as error:
        return problem(str(error))
    if os.getenv("DATABASE_BACKEND") == "d1":
        from app.d1_publish import publish_atomic

        quiz_id = publish_atomic(
            title, questions_data, mode, count, students,
            uploaded_file, session.get("user_id")
        )

        if mode != "standard":
            return redirect(url_for("allocation_codes", quiz_id=quiz_id))

        return render_template("quiz_created.html", quiz_id=quiz_id)

    with closing(get_connection()) as connection, connection:
        first = questions_data[0]
        quiz_id = connection.execute("""
            INSERT INTO quizzes
            (title, question, option_a, option_b, option_c, option_d, correct_answer,
             allocation_mode, questions_per_student)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (title, *first[:6], mode, count)).lastrowid
        ids = []
        for data in questions_data:
            ids.append(connection.execute("""
                INSERT INTO questions
                (quiz_id, question, option_a, option_b, option_c, option_d,
                 correct_answer, question_type, expected_answer, keywords)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (quiz_id, *data)).lastrowid)
        create_assignments(connection, quiz_id, ids, mode, count, students)

        if uploaded_file is not None:
            filename, content = uploaded_file

            connection.execute("""
                INSERT INTO uploaded_files
                (filename, file_content, file_size,
                 question_count, uploaded_by)
                VALUES (?, ?, ?, ?, ?)
            """, (
                filename,
                content,
                len(content),
                len(questions_data),
                session["user_id"]
            ))

    if mode != "standard":
        return redirect(url_for("allocation_codes", quiz_id=quiz_id))
    return render_template("quiz_created.html", quiz_id=quiz_id)


@app.route("/import-questions", methods=["POST"])
def bulk_import():
    title = request.form.get("title", "").strip()
    if not title:
        return problem("Enter a quiz title.")
    if len(request.files.getlist("questions_file")) != 1:
        return problem("Choose exactly one question file.")
    file = request.files["questions_file"]

    try:
        data = import_questions(file)

        file.stream.seek(0)
        content = file.stream.read(1024 * 1024 + 1)

        if len(content) > 1024 * 1024:
            return problem("File exceeds the storage limit.")

        filename = file.filename.replace(chr(92), "/").split("/")[-1]

        if not filename or len(filename) > 255:
            return problem("Invalid filename.")

    except ValueError as error:
        return problem(str(error))

    return publish_quiz(
        title,
        data,
        uploaded_file=(filename, content)
    )


@app.route("/question-template.csv")
def question_template():
    content = io.StringIO(newline="")
    writer = csv.writer(content)
    writer.writerow(COLUMNS)
    writer.writerow(["mcq", "What is 2 + 2?", "4", "3", "5", "6", "A", "", ""])
    writer.writerow(["theory", "What does a CPU do?", "", "", "", "", "",
                     "Processes instructions", "processes, instructions"])
    return Response(content.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=lessyouknow-questions.csv"})


@app.route("/quiz/<int:quiz_id>/codes")
def allocation_codes(quiz_id):
    with closing(get_connection()) as db:
        quiz = db.execute("SELECT * FROM quizzes WHERE id = ?", (quiz_id,)).fetchone()
        if not quiz or quiz["allocation_mode"] == "standard":
            return problem("Allocated quiz not found.", 404)
        codes = db.execute("""
            SELECT id, access_code, attempt_id FROM quiz_allocations
            WHERE quiz_id = ? ORDER BY id
        """, (quiz_id,)).fetchall()
    return render_template("allocation_codes.html", quiz=quiz, codes=codes)


@app.route("/quizzes")
def quiz_list():
    connection = get_connection()

    quizzes = connection.execute("""
        SELECT quizzes.*, COUNT(questions.id) AS question_count
        FROM quizzes
        LEFT JOIN questions ON quizzes.id = questions.quiz_id
        GROUP BY quizzes.id
        ORDER BY quizzes.id DESC
    """).fetchall()

    connection.close()

    return render_template("quiz_list.html", quizzes=quizzes)


def assigned_questions(db, quiz_id, allocation_id):
    return db.execute("""
        SELECT q.* FROM allocated_questions aq
        JOIN questions q ON q.id = aq.question_id
        WHERE aq.allocation_id = ? AND q.quiz_id = ?
        ORDER BY aq.position
    """, (allocation_id, quiz_id)).fetchall()


def current_allocation(db, quiz_id):
    active = session.get("quiz_allocations", {})
    return db.execute("""
        SELECT * FROM quiz_allocations WHERE quiz_id = ? AND id = ?
    """, (quiz_id, active.get(str(quiz_id)))).fetchone()



@app.route("/start/<int:quiz_id>", methods=["POST"])
def start_allocated_quiz(quiz_id):
    student_name = request.form.get("student_name", "").strip()
    student_id = request.form.get("student_id", "").strip().upper()

    if not student_name or len(student_name) > 100:
        return problem("Please enter a valid student name.")

    if not re.fullmatch(r"[A-Z0-9_-]{1,50}", student_id):
        return problem("Please enter a valid student ID.")

    from contextlib import nullcontext

    is_d1 = os.getenv("DATABASE_BACKEND") == "d1"

    with closing(get_connection()) as db, (nullcontext() if is_d1 else db):
        if not is_d1:
            db.execute("BEGIN IMMEDIATE")

        quiz = db.execute(
            "SELECT * FROM quizzes WHERE id = ?", (quiz_id,)
        ).fetchone()

        if not quiz or quiz["allocation_mode"] == "standard":
            return problem("Allocated quiz not found.", 404)

        existing = db.execute("""
            SELECT * FROM quiz_allocations
            WHERE quiz_id = ? AND student_id = ?
        """, (quiz_id, student_id)).fetchone()

        allocation = current_allocation(db, quiz_id)

        if existing:
            if existing["attempt_id"] is not None:
                return problem("This student ID has already submitted.", 409)

            if not allocation or allocation["id"] != existing["id"]:
                return problem("This student ID is already in use.", 409)

            if existing["student_name"] != student_name:
                return problem("Student name does not match.", 409)

            allocation = existing

        else:
            if allocation and allocation["claimed_at"]:
                return problem("A quiz is already active in this browser.", 409)

            allocation = db.execute("""
                SELECT * FROM quiz_allocations
                WHERE quiz_id = ?
                  AND attempt_id IS NULL
                  AND claimed_at IS NULL
                ORDER BY id LIMIT 1
            """, (quiz_id,)).fetchone()

            if not allocation:
                return problem("All student slots are reserved.", 409)

            if is_d1:
                from app.d1_students import claim_allocation

                allocation = claim_allocation(
                    db, quiz_id, student_name, student_id
                )

                if not allocation:
                    return problem(
                        "Student ID already in use or no slots available.", 409
                    )
            else:
                db.execute("""
                    UPDATE quiz_allocations
                    SET student_name = ?, student_id = ?,
                        claimed_at = CURRENT_TIMESTAMP
                    WHERE id = ?
                """, (student_name, student_id, allocation["id"]))

        allocation_id = allocation["id"]

    active = dict(session.get("quiz_allocations", {}))
    active.pop(str(quiz_id), None)
    active[str(quiz_id)] = allocation_id
    session["quiz_allocations"] = dict(list(active.items())[-8:])

    return redirect(url_for("take_quiz", quiz_id=quiz_id))


@app.route("/join/<int:quiz_id>/<token>")
def open_student_link(quiz_id, token):
    if len(token) > 128:
        return problem("Invalid quiz link.", 404)

    with closing(get_connection()) as db:
        allocation = db.execute("""
            SELECT id FROM quiz_allocations
            WHERE quiz_id = ? AND access_code = ?
        """, (quiz_id, token)).fetchone()

        if not allocation:
            return problem("Invalid quiz link.", 404)

    return redirect(url_for("take_quiz", quiz_id=quiz_id))


@app.route("/take/<int:quiz_id>")
def take_quiz(quiz_id):
    with closing(get_connection()) as db:
        quiz = db.execute("SELECT * FROM quizzes WHERE id = ?", (quiz_id,)).fetchone()
        if quiz is None:
            return problem("Quiz not found!", 404)
        allocation = None
        if quiz["allocation_mode"] != "standard":
            allocation = current_allocation(db, quiz_id)
            if allocation and allocation["attempt_id"] is not None:
                return problem("You have already submitted this quiz.", 409)

            if not allocation or not allocation["claimed_at"]:
                return render_template("start_allocated.html", quiz=quiz)
            questions = assigned_questions(db, quiz_id, allocation["id"])
        else:
            questions = db.execute(
                "SELECT * FROM questions WHERE quiz_id = ? ORDER BY id", (quiz_id,)
            ).fetchall()
    if not questions:
        return problem("Quiz not found!", 404)
    return render_template("take_quiz.html", quiz=quiz, questions=questions,
                           allocation=allocation)


def grade_theory(student_answer, keywords):
    required_keywords = [
        word.strip().lower()
        for word in keywords.split(",")
        if word.strip()
    ]

    answer = student_answer.lower()

    if not required_keywords:
        return 0

    matched = sum(
        1 for word in required_keywords
        if re.search(
            r"\b" + re.escape(word) + r"\b",
            answer
        )
    )

    return int(matched / len(required_keywords) >= 0.6)


@app.route("/submit-created/<int:quiz_id>", methods=["POST"])
def submit_created_quiz(quiz_id):
    student_name = request.form.get("student_name", "").strip()
    if not student_name:
        return problem("Please enter your name.")
    from contextlib import nullcontext

    is_d1 = os.getenv("DATABASE_BACKEND") == "d1"

    with closing(get_connection()) as db, (nullcontext() if is_d1 else db):
        if not is_d1:
            db.execute("BEGIN IMMEDIATE")
        quiz = db.execute("SELECT * FROM quizzes WHERE id = ?", (quiz_id,)).fetchone()
        if quiz is None:
            return problem("Quiz not found!", 404)
        student_id = request.form.get("student_id", "").strip().upper()
        allocation = None
        if quiz["allocation_mode"] != "standard":
            allocation = current_allocation(db, quiz_id)
            if not allocation or request.form.get("allocation_id") != str(allocation["id"]):
                return problem("Please start the quiz before submitting.", 403)
            if allocation["attempt_id"] is not None:
                return problem("This assigned quiz has already been submitted.", 409)
            if allocation["student_name"]:
                student_name = allocation["student_name"]

            student_id = allocation["student_id"] or ""

            questions = assigned_questions(db, quiz_id, allocation["id"])
            if len(questions) != quiz["questions_per_student"]:
                return problem("The assigned question set is unavailable. Contact your teacher.")
        else:
            questions = db.execute(
                "SELECT * FROM questions WHERE quiz_id = ? ORDER BY id", (quiz_id,)
            ).fetchall()
        if not questions:
            return problem("Quiz not found!", 404)

        if not re.fullmatch(r"[A-Z0-9_-]{1,50}", student_id):
            return problem("Please enter a valid student ID.")

        existing = db.execute("""
            SELECT id FROM attempts
            WHERE quiz_id = ? AND student_id = ?
        """, (quiz_id, student_id)).fetchone()

        if existing:
            return problem("This student ID has already submitted.", 409)

        expected_fields = {f"answer_{question['id']}" for question in questions}
        submitted_fields = {key for key in request.form if key.startswith("answer_")}
        if submitted_fields != expected_fields:
            return problem("Submit answers to exactly the questions assigned to you.")
        answers = []
        for question in questions:
            selected = request.form.get(f"answer_{question['id']}", "").strip()
            if question["question_type"] == "theory":
                if not selected:
                    return problem("Please answer every question.")
                correct = grade_theory(selected, question["keywords"])
            else:
                if selected not in ["A", "B", "C", "D"]:
                    return problem("Please answer every question.")
                correct = int(selected == question["correct_answer"])
            answers.append((question["id"], selected, correct))

        score = sum(answer[2] for answer in answers)
        answer_summary = " | ".join(answer[1] for answer in answers)
        if is_d1:
            from app.d1_students import save_submission

            try:
                save_submission(
                    db, quiz_id, student_name, student_id,
                    score, answer_summary, answers,
                    allocation["id"] if allocation is not None else None
                )
            except Exception:
                existing = db.execute("""
                    SELECT id FROM attempts
                    WHERE quiz_id = ? AND student_id = ?
                """, (quiz_id, student_id)).fetchone()

                if existing:
                    return problem(
                        "This student ID has already submitted.", 409
                    )
                raise
        else:
            attempt_id = db.execute("""
                INSERT INTO attempts (quiz_id, student_name, selected_answer, score, student_id)
                VALUES (?, ?, ?, ?, ?)
            """, (quiz_id, student_name, answer_summary, score, student_id)).lastrowid
            db.executemany("""
                INSERT INTO attempt_answers (attempt_id, question_id, selected_answer, is_correct)
                VALUES (?, ?, ?, ?)
            """, [(attempt_id, *answer) for answer in answers])
            if allocation is not None:
                db.execute("UPDATE quiz_allocations SET attempt_id = ? WHERE id = ?",
                           (attempt_id, allocation["id"]))
    return render_template("result.html", score=score, total=len(questions),
                           student_name=student_name, quiz_id=quiz_id,
                           allocated=allocation is not None)


@app.route("/results")
def view_results():
    connection = get_connection()

    attempts = connection.execute("""
        SELECT
            attempts.id AS attempt_id,
            attempts.student_name,
            attempts.student_id,
            quizzes.title,
            attempts.selected_answer,
            CASE WHEN counts.n > 0 THEN
                printf('%d/%d (%s%%)', attempts.score, counts.n,
                       printf('%g', ROUND(100.0 * attempts.score / counts.n, 1)))
                ELSE CAST(attempts.score AS TEXT) END AS score,
            COALESCE(strftime('%d/%m/%Y %H:%M IST', attempts.submitted_at,
                              '+330 minutes'), attempts.submitted_at) AS submitted_at
        FROM attempts
        JOIN quizzes ON attempts.quiz_id = quizzes.id
        LEFT JOIN (
            SELECT attempt_id, COUNT(*) AS n
            FROM attempt_answers GROUP BY attempt_id
        ) AS counts ON counts.attempt_id = attempts.id
        ORDER BY attempts.id DESC
    """).fetchall()

    connection.close()

    return render_template(
        "results.html",
        attempts=attempts
    )


@app.route("/attempt/<int:attempt_id>")
def attempt_detail(attempt_id):
    connection = get_connection()

    attempt = connection.execute("""
        SELECT
            attempts.id,
            attempts.student_name,
            attempts.student_id,
            attempts.score,
            COALESCE(strftime('%d/%m/%Y %H:%M IST', attempts.submitted_at,
                              '+330 minutes'), attempts.submitted_at) AS submitted_at,
            quizzes.title
        FROM attempts
        JOIN quizzes ON attempts.quiz_id = quizzes.id
        WHERE attempts.id = ?
    """, (attempt_id,)).fetchone()

    if attempt is None:
        connection.close()
        return problem("Attempt not found!", 404)

    answers = connection.execute("""
        SELECT
            questions.question,
            questions.question_type,
            questions.correct_answer,
            questions.option_a,
            questions.option_b,
            questions.option_c,
            questions.option_d,
            questions.expected_answer,
            questions.keywords,
            attempt_answers.selected_answer,
            attempt_answers.is_correct
        FROM attempt_answers
        JOIN questions
            ON attempt_answers.question_id = questions.id
        WHERE attempt_answers.attempt_id = ?
        ORDER BY attempt_answers.id
    """, (attempt_id,)).fetchall()

    connection.close()

    return render_template(
        "attempt_detail.html",
        attempt=attempt,
        answers=answers
    )

@app.route("/dashboard")
def teacher_dashboard():
    connection = get_connection()

    # Overall platform statistics
    stats = connection.execute("""
        SELECT
            COUNT(*) AS total_attempts,
            ROUND(AVG(
                attempts.score * 100.0 / COALESCE(answer_counts.n, quiz_counts.question_count)
            ), 1) AS average_percentage,
            ROUND(MAX(
                attempts.score * 100.0 / COALESCE(answer_counts.n, quiz_counts.question_count)
            ), 1) AS highest_percentage,
            ROUND(MIN(
                attempts.score * 100.0 / COALESCE(answer_counts.n, quiz_counts.question_count)
            ), 1) AS lowest_percentage
        FROM attempts
        JOIN (
            SELECT quiz_id, COUNT(*) AS question_count
            FROM questions
            GROUP BY quiz_id
        ) AS quiz_counts
        ON attempts.quiz_id = quiz_counts.quiz_id
        LEFT JOIN (
            SELECT attempt_id, COUNT(*) AS n FROM attempt_answers GROUP BY attempt_id
        ) AS answer_counts ON answer_counts.attempt_id = attempts.id
    """).fetchone()

    total_quizzes = connection.execute("""
        SELECT COUNT(*) AS total
        FROM quizzes
    """).fetchone()["total"]

    # Individual quiz performance
    quiz_stats = connection.execute("""
        SELECT
            quizzes.id,
            quizzes.title,
            quizzes.allocation_mode,
            quizzes.questions_per_student,
            COUNT(attempts.id) AS total_attempts,
            quiz_counts.question_count,
            ROUND(AVG(
                attempts.score * 100.0 / COALESCE(answer_counts.n, quiz_counts.question_count)
            ), 1) AS average_percentage,
            ROUND(MAX(
                attempts.score * 100.0 / COALESCE(answer_counts.n, quiz_counts.question_count)
            ), 1) AS highest_percentage,
            ROUND(MIN(
                attempts.score * 100.0 / COALESCE(answer_counts.n, quiz_counts.question_count)
            ), 1) AS lowest_percentage
        FROM quizzes
        LEFT JOIN attempts
            ON quizzes.id = attempts.quiz_id
        LEFT JOIN (
            SELECT quiz_id, COUNT(*) AS question_count
            FROM questions
            GROUP BY quiz_id
        ) AS quiz_counts
            ON quizzes.id = quiz_counts.quiz_id
        LEFT JOIN (
            SELECT attempt_id, COUNT(*) AS n FROM attempt_answers GROUP BY attempt_id
        ) AS answer_counts ON answer_counts.attempt_id = attempts.id
        GROUP BY quizzes.id
        ORDER BY quizzes.id DESC
    """).fetchall()

    connection.close()

    return render_template(
        "dashboard.html",
        stats=stats,
        total_quizzes=total_quizzes,
        quiz_stats=quiz_stats
    )


@app.route("/question-bank")
def saved_question_bank():
    with closing(get_connection()) as db:
        files = db.execute("""
            SELECT id, filename, file_size,
                   question_count, uploaded_at
            FROM uploaded_files
            WHERE uploaded_by = ?
            ORDER BY id DESC
        """, (session["user_id"],)).fetchall()

    return render_template(
        "question_bank.html",
        files=files
    )


@app.route("/question-bank/<int:file_id>/reuse", methods=["GET", "POST"])
def reuse_question_file(file_id):
    from werkzeug.datastructures import FileStorage

    with closing(get_connection()) as db:
        file = db.execute("""
            SELECT * FROM uploaded_files
            WHERE id = ? AND uploaded_by = ?
        """, (file_id, session["user_id"])).fetchone()

    if not file:
        return problem("Saved question file not found.", 404)

    if request.method == "POST":
        title = request.form.get("title", "").strip()

        if not title or len(title) > 120:
            return problem("Enter a valid quiz title.")

        stored_file = FileStorage(
            stream=io.BytesIO(bytes(file["file_content"])),
            filename=file["filename"]
        )

        try:
            data = import_questions(stored_file)
        except ValueError as error:
            return problem(str(error))

        return publish_quiz(title, data)

    return render_template(
        "reuse_question_file.html",
        file=file
    )
