import math
import statistics
import os
import sys
import time
import shutil
import sqlite3
import tempfile
import threading
import requests

from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from werkzeug.serving import make_server

ROOT = Path(__file__).resolve().parent.parent

# Create an isolated temporary testing environment
test_directory = tempfile.TemporaryDirectory()
TEST_ROOT = Path(test_directory.name)

shutil.copytree(
    ROOT / "app",
    TEST_ROOT / "app",
    ignore=shutil.ignore_patterns("__pycache__", "*.db")
)

sys.path.insert(0, str(TEST_ROOT))

from app import app, project

app.config["TESTING"] = True

# Verify database isolation
assert Path(project.DATABASE).resolve() == TEST_ROOT / "quiz.db"

print("=" * 50)
print("LESSYOUKNOW PERFORMANCE TESTING")
print("=" * 50)
print("Testing environment initialized")
print("Database isolation verified")
print("Original database protected")
print("=" * 50)

# Start isolated local testing server
server = make_server(
    "127.0.0.1",
    0,
    app,
    threaded=True
)

PORT = server.server_port
BASE_URL = f"http://127.0.0.1:{PORT}"

server_thread = threading.Thread(
    target=server.serve_forever,
    daemon=True
)

server_thread.start()

print("Local testing server started")
print(f"Testing URL: {BASE_URL}")
print("=" * 50)

# Verify server accessibility
response = requests.get(
    BASE_URL,
    timeout=10,
    allow_redirects=False
)

print(f"Homepage status: {response.status_code}")

if response.status_code == 200:
    print("Server connectivity verified")
else:
    server.shutdown()
    server.server_close()
    raise RuntimeError("Server connectivity failed")

# Create sample assessment in isolated database
connection = sqlite3.connect(project.DATABASE)
cursor = connection.cursor()

cursor.execute("""
    INSERT INTO quizzes
    (title, question, option_a, option_b,
     option_c, option_d, correct_answer)
    VALUES (?, ?, ?, ?, ?, ?, ?)
""", (
    "Performance Test Quiz",
    "What is 2 + 2?",
    "4", "5", "6", "7", "A"
))

QUIZ_ID = cursor.lastrowid

cursor.execute("""
    INSERT INTO questions
    (quiz_id, question, option_a, option_b,
     option_c, option_d, correct_answer, question_type)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", (
    QUIZ_ID,
    "What is 2 + 2?",
    "4", "5", "6", "7", "A", "mcq"
))

MCQ_ID = cursor.lastrowid

cursor.execute("""
    INSERT INTO questions
    (quiz_id, question, option_a, option_b,
     option_c, option_d, correct_answer,
     question_type, expected_answer, keywords)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", (
    QUIZ_ID,
    "What is Python?",
    "", "", "", "", "",
    "theory",
    "Python is an interpreted programming language.",
    "python, interpreted, programming language"
))

THEORY_ID = cursor.lastrowid

connection.commit()
connection.close()

print("Sample quiz created successfully")
print(f"Quiz ID: {QUIZ_ID}")
print(f"MCQ ID: {MCQ_ID}")
print(f"Theory ID: {THEORY_ID}")
print("=" * 50)

# Simulate individual student submissions
def simulate_student(student_id, barrier):
    student_name = f"TestStudent_{student_id}"

    data = {
        "student_name": student_name,
        f"answer_{MCQ_ID}": "A",
        f"answer_{THEORY_ID}":
            "Python is an interpreted programming language."
    }

    try:
        # Synchronize simultaneous submissions
        barrier.wait(timeout=30)

        start_time = time.perf_counter()

        response = requests.post(
            f"{BASE_URL}/submit-created/{QUIZ_ID}",
            data=data,
            timeout=30,
            allow_redirects=False
        )

        elapsed = time.perf_counter() - start_time

        return {
            "student": student_name,
            "success": response.status_code == 200,
            "status": response.status_code,
            "time": elapsed,
            "error": None
        }

    except (requests.RequestException,
            threading.BrokenBarrierError) as error:
        return {
            "student": student_name,
            "success": False,
            "status": None,
            "time": None,
            "error": str(error)
        }

    import math
import statistics


def run_load_test(user_count):
    print("=" * 50)
    print(f"LOAD TEST: {user_count} SIMULTANEOUS USERS")
    print("=" * 50)

    barrier = threading.Barrier(user_count)
    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=user_count) as executor:
        futures = [
            executor.submit(
                simulate_student,
                f"{user_count}_{i}",
                barrier
            )
            for i in range(1, user_count + 1)
        ]

        results = [future.result() for future in futures]

    duration = time.perf_counter() - start

    successful = [r for r in results if r["success"]]
    failed = [r for r in results if not r["success"]]

    times = sorted(r["time"] for r in successful)

    success_rate = len(successful) / user_count * 100

    print(f"Total users: {user_count}")
    print(f"Successful requests: {len(successful)}")
    print(f"Failed requests: {len(failed)}")
    print(f"Success rate: {success_rate:.2f}%")
    print(f"Total duration: {duration:.3f} seconds")

    if times:
        p95 = times[math.ceil(len(times) * 0.95) - 1]

        print(f"Minimum response: {min(times):.3f}s")
        print(f"Maximum response: {max(times):.3f}s")
        print(f"Average response: {statistics.mean(times):.3f}s")
        print(f"Median response: {statistics.median(times):.3f}s")
        print(f"P95 response: {p95:.3f}s")
        print(f"Throughput: {len(successful)/duration:.2f} req/s")

    for failure in failed:
        print("Failure:", failure)

    print("=" * 50)

    return results

def verify_database(results):
    connection = sqlite3.connect(project.DATABASE)
    cursor = connection.cursor()

    verified = 0
    errors = []

    for result in results:
        student = result["student"]

        cursor.execute("""
            SELECT id, score FROM attempts
            WHERE student_name = ? AND quiz_id = ?
        """, (student, QUIZ_ID))

        attempts = cursor.fetchall()

        if len(attempts) != 1:
            errors.append(f"{student}: Missing or duplicate attempt")
            continue

        attempt_id, score = attempts[0]

        if score != 2:
            errors.append(f"{student}: Incorrect score")
            continue

        cursor.execute("""
            SELECT question_id, selected_answer, is_correct
            FROM attempt_answers
            WHERE attempt_id = ?
        """, (attempt_id,))

        answers = cursor.fetchall()

        expected = [
            (MCQ_ID, "A", 1),
            (THEORY_ID,
             "Python is an interpreted programming language.", 1)
        ]

        if sorted(answers) != sorted(expected):
            errors.append(f"{student}: Incorrect stored answers")
            continue

        verified += 1

    cursor.execute("PRAGMA integrity_check")
    integrity = cursor.fetchall()

    cursor.execute("PRAGMA foreign_key_check")
    violations = cursor.fetchall()

    connection.close()

    print("DATABASE VERIFICATION")
    print(f"Expected submissions: {len(results)}")
    print(f"Verified submissions: {verified}")
    print(f"Record errors: {len(errors)}")
    print(f"Database integrity: {integrity}")
    print(f"Foreign key violations: {len(violations)}")

    for error in errors:
        print(error)

    if not errors and integrity == [("ok",)] and not violations:
        print("DATABASE VERIFICATION: PASS")
    else:
        print("DATABASE VERIFICATION: FAIL")

    print("=" * 50)
if __name__ == "__main__":
    try:
        for users in [10, 25, 50]:
            results = run_load_test(users)
            verify_database(results)
            time.sleep(3)

        print("=" * 50)
        print("ALL LOAD TESTS FINISHED")
        print("=" * 50)

    finally:
        server.shutdown()
        server_thread.join()
        server.server_close()
        test_directory.cleanup()

        print("Testing server stopped")
        print("Temporary database removed")  