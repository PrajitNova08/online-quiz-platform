import sys
import shutil
import sqlite3
import tempfile
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent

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

if Path(project.DATABASE).resolve() != (TEST_ROOT / "quiz.db").resolve():
    raise RuntimeError("Database isolation failed")

client = app.test_client()

print("=" * 55)
print("LESSYOUKNOW DATA ACCURACY TESTING")
print("=" * 55)
print("Testing environment initialized")
print("Database isolation verified")
print("Flask test client initialized")
print("=" * 55)
def generate_test_data():
    connection = sqlite3.connect(project.DATABASE)
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO quizzes
            (title, question, option_a, option_b,
             option_c, option_d, correct_answer)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            "Accuracy Test Quiz",
            "What is 1 + 1?",
            "2", "3", "4", "5", "A"
        ))

        quiz_id = cursor.lastrowid
        question_ids = []

        for i in range(1, 6):
            cursor.execute("""
                INSERT INTO questions
                (quiz_id, question, option_a, option_b,
                 option_c, option_d, correct_answer,
                 question_type)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                quiz_id,
                f"What is {i} + {i}?",
                str(i * 2),
                str(i * 2 + 1),
                str(i * 2 + 2),
                str(i * 2 + 3),
                "A",
                "mcq"
            ))

            question_ids.append(cursor.lastrowid)

        expected_records = {}

        for i in range(1, 1001):
            student_name = f"AccuracyStudent_{i}"
            score = i % 6

            answers = [
                "A" if j < score else "B"
                for j in range(5)
            ]

            answer_text = " | ".join(answers)

            cursor.execute("""
                INSERT INTO attempts
                (quiz_id, student_name, selected_answer, score)
                VALUES (?, ?, ?, ?)
            """, (
                quiz_id,
                student_name,
                answer_text,
                score
            ))

            attempt_id = cursor.lastrowid

            expected_records[student_name] = {
                "score": score,
                "answers": answer_text,
                "attempt_id": attempt_id
            }

            for j, question_id in enumerate(question_ids):
                cursor.execute("""
                    INSERT INTO attempt_answers
                    (attempt_id, question_id,
                     selected_answer, is_correct)
                    VALUES (?, ?, ?, ?)
                """, (
                    attempt_id,
                    question_id,
                    answers[j],
                    int(answers[j] == "A")
                ))

        connection.commit()

        print("Sample quiz created successfully")
        print("Questions generated:", len(question_ids))
        print("Attempts generated:", len(expected_records))

        cursor.execute("SELECT COUNT(*) FROM attempt_answers")
        print("Answer records generated:", cursor.fetchone()[0])

        print("=" * 55)

        return expected_records

    finally:
        connection.close()

def verify_dashboard(expected_records):
    print("TC-096: DASHBOARD ACCURACY VERIFICATION")
    print("=" * 55)

    response = client.get("/dashboard")

    if response.status_code != 200:
        print("Dashboard request: FAIL")
        return False

    soup = BeautifulSoup(response.data, "html.parser")

    scores = [
        record["score"]
        for record in expected_records.values()
    ]

    expected_average = round(
        sum(scores) / len(scores) * 100 / 5, 1
    )

    expected_highest = max(scores) * 100 / 5
    expected_lowest = min(scores) * 100 / 5

    expected_metrics = {
        "Total Quizzes": "1",
        "Student Attempts": "1000",
        "Average Score": f"{expected_average:.1f}%",
        "Highest Score": f"{expected_highest:.1f}%",
        "Lowest Score": f"{expected_lowest:.1f}%"
    }

    actual_metrics = {}

    for article in soup.select(".metrics article"):
        label = article.find("p").get_text(strip=True)
        value = article.find("strong").get_text(strip=True)
        actual_metrics[label] = value

    passed = True

    for label, expected in expected_metrics.items():
        actual = actual_metrics.get(label, "MISSING")
        status = "PASS" if actual == expected else "FAIL"

        print(f"{label}: {status}")
        print(f"Expected: {expected} | Actual: {actual}")

        if actual != expected:
            passed = False

    rows = soup.select("tr.quiz-data")

    expected_row = [
        "Accuracy Test Quiz",
        "5",
        "1000",
        f"{expected_average:.1f}%",
        f"{expected_highest:.1f}%",
        f"{expected_lowest:.1f}%"
    ]

    if len(rows) == 1:
        actual_row = [
            cell.get_text(strip=True)
            for cell in rows[0].find_all("td")
        ]

        if actual_row == expected_row:
            print("Individual quiz analytics: PASS")
        else:
            print("Individual quiz analytics: FAIL")
            print("Expected:", expected_row)
            print("Actual:", actual_row)
            passed = False
    else:
        print("Quiz row count: FAIL")
        passed = False

    print("=" * 55)
    print("TC-096 STATUS:", "PASS" if passed else "FAIL")
    print("=" * 55)

    return passed
def verify_results(expected_records):
    print("TC-097: STUDENT RESPONSE ACCURACY")
    print("=" * 55)

    response = client.get("/results")

    if response.status_code != 200:
        print("Results request: FAIL")
        return False

    soup = BeautifulSoup(response.data, "html.parser")

    rows = soup.select(".responses tbody tr")

    print("Expected records:", len(expected_records))
    print("Displayed records:", len(rows))

    errors = []
    seen_students = set()
    verified = 0

    for index, row in enumerate(rows, start=1):
        try:
            student = row.select_one(".name").get_text(strip=True)
            quiz = row.select_one(".quizTitle").get_text(strip=True)
            answers = row.select_one(".answer").get_text(strip=True)
            score = row.select_one(".mark").get_text(strip=True)
            link = row.select_one(".link")["href"]
            timestamp = row.find("time").get_text(strip=True)

            if student not in expected_records:
                errors.append(f"Unexpected student: {student}")
                continue

            if student in seen_students:
                errors.append(f"Duplicate student: {student}")
                continue

            seen_students.add(student)

            expected = expected_records[student]

            marks = expected["score"]
            percentage = marks * 20
            expected_score = f"{marks}/5 ({percentage}%)"
            expected_link = f"/attempt/{expected['attempt_id']}"

            checks = {
                "Quiz title": quiz == "Accuracy Test Quiz",
                "Answers": answers == expected["answers"],
                "Score": score == expected_score,
                "Details link": link == expected_link,
                "Timestamp present": bool(timestamp)
            }

            if all(checks.values()):
                verified += 1
            else:
                for field, valid in checks.items():
                    if not valid:
                        errors.append(
                            f"{student}: {field} mismatch"
                        )

                if score != expected_score:
                    errors.append(
                        f"Expected {expected_score}, got {score}"
                    )

        except (AttributeError, KeyError, TypeError) as error:
            errors.append(f"Row {index}: {error}")

    missing = set(expected_records) - seen_students

    print("Unique students:", len(seen_students))
    print("Verified records:", verified)
    print("Missing records:", len(missing))
    print("Validation errors:", len(errors))

    for error in errors[:10]:
        print("ERROR:", error)

    passed = (
        len(rows) == len(expected_records)
        and verified == len(expected_records)
        and not missing
        and not errors
    )

    print("=" * 55)
    print("TC-097 STATUS:", "PASS" if passed else "FAIL")
    print("=" * 55)

    return passed
if __name__ == "__main__":
    try:
        expected_records = generate_test_data()

        dashboard_passed = verify_dashboard(expected_records)
        results_passed = verify_results(expected_records)

        print("=" * 55)
        print("FINAL DATA ACCURACY TEST SUMMARY")
        print("=" * 55)

        print(
            "TC-096 Dashboard Accuracy:",
            "PASS" if dashboard_passed else "FAIL"
        )

        print(
            "TC-097 Results Accuracy:",
            "PASS" if results_passed else "FAIL"
        )

        total_passed = sum([
            dashboard_passed,
            results_passed
        ])

        print("Total tests: 2")
        print("Passed:", total_passed)
        print("Failed:", 2 - total_passed)
        print("Pass rate:", f"{total_passed / 2 * 100:.2f}%")

        print("=" * 55)

        if dashboard_passed and results_passed:
            print("OVERALL STATUS: PASS")
        else:
            print("OVERALL STATUS: FAIL")
            raise SystemExit(1)

    finally:
        test_directory.cleanup()
        print("Temporary database removed")
        print("Testing environment cleaned successfully")
