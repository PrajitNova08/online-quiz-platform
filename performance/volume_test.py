import sys
import time
import math
import shutil
import sqlite3
import tempfile
import threading
import statistics
import requests
import logging

from pathlib import Path
from werkzeug.serving import make_server

ROOT = Path(__file__).resolve().parent.parent

test_directory = tempfile.TemporaryDirectory()
TEST_ROOT = Path(test_directory.name)

shutil.copytree(
    ROOT / "app",
    TEST_ROOT / "app",
    ignore=shutil.ignore_patterns(
        "__pycache__", "*.db"
    )
)

sys.path.insert(0, str(TEST_ROOT))

from app import app, project

app.config["TESTING"] = True

if Path(project.DATABASE).resolve() != TEST_ROOT / "quiz.db":
    raise RuntimeError("Database isolation failed")

logging.getLogger("werkzeug").setLevel(logging.ERROR)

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

print("=" * 55)
print("LESSYOUKNOW VOLUME AND PAGE PERFORMANCE TESTING")
print("=" * 55)
print("Testing environment initialized")
print("Database isolation verified")
print("Local testing server started")
print(f"Testing URL: {BASE_URL}")
print("=" * 55)

def generate_test_data():
    connection = sqlite3.connect(project.DATABASE)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO quizzes (
                title, question, option_a, option_b,
                option_c, option_d, correct_answer
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            "Volume Performance Test",
            "What is 2 + 2?",
            "4", "5", "6", "7", "A"
        ))

        quiz_id = cursor.lastrowid

        questions = [
            ("What is 2 + 2?", "4", "5", "6", "7", "A"),
            ("What is 5 + 5?", "8", "10", "12", "14", "B"),
            ("What is 3 x 3?", "6", "8", "9", "12", "C"),
            ("What is 10 - 5?", "2", "3", "4", "5", "D"),
            ("What is 6 + 6?", "12", "14", "16", "18", "A")
        ]

        question_ids = []

        for question in questions:
            cursor.execute("""
                INSERT INTO questions (
                    quiz_id, question, option_a,
                    option_b, option_c, option_d,
                    correct_answer
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (quiz_id, *question))

            question_ids.append(cursor.lastrowid)

        for i in range(1, 1001):
            student_name = f"VolumeStudent_{i}"
            score = i % 6
            answers = []

            for index, question in enumerate(questions):
                correct = question[-1]

                if index < score:
                    selected = correct
                else:
                    selected = "B" if correct == "A" else "A"

                answers.append(selected)

            cursor.execute("""
                INSERT INTO attempts (
                    quiz_id, student_name,
                    selected_answer, score
                )
                VALUES (?, ?, ?, ?)
            """, (
                quiz_id,
                student_name,
                " | ".join(answers),
                score
            ))

            attempt_id = cursor.lastrowid

            for index, question_id in enumerate(question_ids):
                cursor.execute("""
                    INSERT INTO attempt_answers (
                        attempt_id, question_id,
                        selected_answer, is_correct
                    )
                    VALUES (?, ?, ?, ?)
                """, (
                    attempt_id,
                    question_id,
                    answers[index],
                    int(answers[index] == questions[index][-1])
                ))

        cursor.execute("SELECT COUNT(*) FROM attempts")
        attempts = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM attempt_answers")
        answer_count = cursor.fetchone()[0]

        if attempts != 1000 or answer_count != 5000:
            raise RuntimeError("Test data verification failed")

        connection.commit()

        print("Sample quiz created successfully")
        print("Total questions: 5")
        print(f"Total assessment attempts: {attempts}")
        print(f"Total answer records: {answer_count}")
        print("Score variation: 0 to 5")
        print("Test data generation: PASS")
        print("=" * 55)

    finally:
        connection.close()
def test_page(page_name, endpoint, repetitions=30):
    print("=" * 55)
    print(f"TESTING: {page_name}")
    print("=" * 55)

    response_times = []
    failures = 0

    url = f"{BASE_URL}{endpoint}"

    # Warm-up requests
    for _ in range(3):
        response = requests.get(
            url,
            timeout=30,
            allow_redirects=False
        )

        if response.status_code != 200:
            raise RuntimeError(
                f"{page_name} warm-up failed"
            )

    # Measured requests
    for _ in range(repetitions):
        try:
            start = time.perf_counter()

            response = requests.get(
                url,
                timeout=30,
                allow_redirects=False
            )

            elapsed = time.perf_counter() - start

            if response.status_code == 200:
                response_times.append(elapsed)
            else:
                failures += 1

        except requests.RequestException as error:
            failures += 1
            print(f"Request error: {error}")

    successful = len(response_times)

    print(f"Total requests: {repetitions}")
    print(f"Successful requests: {successful}")
    print(f"Failed requests: {failures}")
    print(f"Success rate: {successful / repetitions * 100:.2f}%")

    if not response_times:
        print("Performance status: FAIL")
        return False

    response_times.sort()

    p95 = response_times[
        math.ceil(len(response_times) * 0.95) - 1
    ]

    print(f"Minimum time: {min(response_times):.4f} s")
    print(f"Maximum time: {max(response_times):.4f} s")
    print(f"Average time: {statistics.mean(response_times):.4f} s")
    print(f"Median time: {statistics.median(response_times):.4f} s")
    print(f"P95 time: {p95:.4f} s")

    passed = p95 <= 3.0 and failures == 0

    print("Acceptance target: P95 <= 3 seconds")
    print(f"Performance status: {'PASS' if passed else 'FAIL'}")
    print("=" * 55)

    return passed

if __name__ == "__main__":
    try:
        generate_test_data()

        pages = [
            ("Homepage", "/"),
            ("Quiz Library", "/quizzes"),
            ("Create Quiz", "/create"),
            ("Dashboard", "/dashboard"),
            ("Results Page", "/results")
        ]

        results = {}

        for page_name, endpoint in pages:
            results[page_name] = test_page(
                page_name, endpoint
            )

        print("=" * 55)
        print("FINAL PERFORMANCE SUMMARY")
        print("=" * 55)

        for page_name, passed in results.items():
            status = "PASS" if passed else "FAIL"
            print(f"{page_name}: {status}")

        print("=" * 55)

        if all(results.values()):
            print("OVERALL PERFORMANCE STATUS: PASS")
        else:
            print("OVERALL PERFORMANCE STATUS: FAIL")

        print("=" * 55)

    finally:
        server.shutdown()
        server_thread.join()
        server.server_close()
        test_directory.cleanup()

        print("Testing server stopped")
        print("Temporary database removed")
        print("Testing environment cleaned successfully")

