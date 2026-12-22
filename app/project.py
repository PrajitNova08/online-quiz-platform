
import sqlite3
import os
import re
from flask import render_template, request
from app import app

from flask import render_template_string, abort

app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024


def problem(message, status=400):
    return render_template_string("""
    <!doctype html><html lang="en"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Online Quiz Platform | {{ status }}</title>
    <main style="max-width:36rem;margin:10vh auto;padding:2rem;font:18px system-ui">
    <h1>{{ heading }}</h1><p>{{ message }}</p>
    <p>Use your browser’s Back button to return to the previous page.</p>
    <a href="/">Home</a> · <a href="/quizzes">View quizzes</a></main></html>
    """, status=status, message=message,
        heading={400: "Check your answers or form entries",
                 404: "Page not found", 413: "Submission too large"}[status]), status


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
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    connection = get_connection()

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

    connection.commit()
    connection.close()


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

        connection = get_connection()
        first = questions_data[0]

        cursor = connection.execute("""
            INSERT INTO quizzes
            (title, question, option_a, option_b, option_c,
             option_d, correct_answer)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (title, *first[:6]))

        quiz_id = cursor.lastrowid

        for data in questions_data:
            connection.execute("""
                INSERT INTO questions
                (quiz_id, question, option_a, option_b, option_c,
                 option_d, correct_answer, question_type,
                 expected_answer, keywords)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (quiz_id, *data))

        connection.commit()
        connection.close()

        return "Quiz created successfully! <a href='/quizzes'>View quizzes</a>"

    return render_template("create.html")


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


@app.route("/take/<int:quiz_id>")
def take_quiz(quiz_id):
    connection = get_connection()

    quiz = connection.execute(
        "SELECT * FROM quizzes WHERE id = ?",
        (quiz_id,)
    ).fetchone()

    questions = connection.execute(
        "SELECT * FROM questions WHERE quiz_id = ? ORDER BY id",
        (quiz_id,)
    ).fetchall()

    connection.close()

    if quiz is None or not questions:
        return problem("Quiz not found!", 404)

    return render_template(
        "take_quiz.html",
        quiz=quiz,
        questions=questions
    )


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
    student_name = request.form.get(
        "student_name", ""
    ).strip()

    if not student_name:
        return problem("Please enter your name.", 400)

    connection = get_connection()

    quiz = connection.execute(
        "SELECT * FROM quizzes WHERE id = ?",
        (quiz_id,)
    ).fetchone()

    questions = connection.execute(
        "SELECT * FROM questions WHERE quiz_id = ? ORDER BY id",
        (quiz_id,)
    ).fetchall()

    if quiz is None or not questions:
        connection.close()
        return problem("Quiz not found!", 404)

    answers = []

    for question in questions:

        if question["question_type"] == "theory":
            selected_answer = request.form.get(
                f"answer_{question['id']}", ""
            ).strip()

            if not selected_answer:
                connection.close()
                return problem("Please answer every question.", 400)

            is_correct = grade_theory(
                selected_answer,
                question["keywords"]
            )

        else:
            selected_answer = request.form.get(
                f"answer_{question['id']}", ""
            )

            if selected_answer not in ["A", "B", "C", "D"]:
                connection.close()
                return problem("Please answer every question.", 400)

            is_correct = int(
                selected_answer == question["correct_answer"]
            )

        answers.append((
            question["id"],
            selected_answer,
            is_correct
        ))

    score = sum(answer[2] for answer in answers)

    answer_summary = " | ".join(
        answer[1] for answer in answers
    )

    cursor = connection.execute("""
        INSERT INTO attempts
        (quiz_id, student_name, selected_answer, score)
        VALUES (?, ?, ?, ?)
    """, (quiz_id, student_name, answer_summary, score))

    attempt_id = cursor.lastrowid

    for question_id, selected_answer, is_correct in answers:
        connection.execute("""
            INSERT INTO attempt_answers
            (attempt_id, question_id, selected_answer, is_correct)
            VALUES (?, ?, ?, ?)
        """, (
            attempt_id,
            question_id,
            selected_answer,
            is_correct
        ))

    connection.commit()
    connection.close()

    return render_template(
        "result.html",
        score=score,
        total=len(questions),
        student_name=student_name,
        quiz_id=quiz_id
    )


@app.route("/results")
def view_results():
    connection = get_connection()

    attempts = connection.execute("""
        SELECT
            attempts.id AS attempt_id,
            attempts.student_name,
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
        ORDER BY questions.id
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
                attempts.score * 100.0 / quiz_counts.question_count
            ), 1) AS average_percentage,
            ROUND(MAX(
                attempts.score * 100.0 / quiz_counts.question_count
            ), 1) AS highest_percentage,
            ROUND(MIN(
                attempts.score * 100.0 / quiz_counts.question_count
            ), 1) AS lowest_percentage
        FROM attempts
        JOIN (
            SELECT quiz_id, COUNT(*) AS question_count
            FROM questions
            GROUP BY quiz_id
        ) AS quiz_counts
        ON attempts.quiz_id = quiz_counts.quiz_id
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
            COUNT(attempts.id) AS total_attempts,
            quiz_counts.question_count,
            ROUND(AVG(
                attempts.score * 100.0 / quiz_counts.question_count
            ), 1) AS average_percentage,
            ROUND(MAX(
                attempts.score * 100.0 / quiz_counts.question_count
            ), 1) AS highest_percentage,
            ROUND(MIN(
                attempts.score * 100.0 / quiz_counts.question_count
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
