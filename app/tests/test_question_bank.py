import uuid
"""Regression tests for bulk import and persisted question allocation."""
import csv
import io
import os
import re
import sqlite3
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from unittest.mock import patch

from openpyxl import Workbook
from app import app, project

from werkzeug.security import generate_password_hash

def login_teacher(client):
    db = project.get_connection()
    try:
        db.execute(
            "INSERT INTO users (full_name, email, password_hash, role) VALUES (?, ?, ?, ?)",
            ("Test Teacher", "teacher@test.local",
             generate_password_hash("TestPassword123"), "teacher")
        )
        db.commit()
    finally:
        db.close()

    client.get("/login")
    with client.session_transaction() as state:
        token = state["_csrf"]

    response = client.post("/login", data={
        "email": "teacher@test.local",
        "password": "TestPassword123",
        "_csrf": token
    })
    assert response.status_code == 302

    client.get("/create")

from app.question_bank import COLUMNS


def mcq(i):
    return ["mcq", f"Question {i:03d}: what is {i} + 1?", str(i + 1), str(i + 2),
            str(i + 3), str(i + 4), "A", "", ""]


def csv_file(rows, header=COLUMNS):
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow(header)
    writer.writerows(rows)
    return io.BytesIO(out.getvalue().encode("utf-8-sig"))


def xlsx_file(rows):
    workbook = Workbook()
    sheet = workbook.active
    sheet.append(COLUMNS)
    for row in rows:
        sheet.append(row)
    out = io.BytesIO()
    workbook.save(out)
    workbook.close()
    out.seek(0)
    return out


class BulkAllocationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        db = patch.object(project, "DATABASE", os.path.join(temp.name, "quiz.db"))
        db.start()
        self.addCleanup(db.stop)
        project.init_db()
        config = patch.dict(app.config, TESTING=True, TEACHER_PASSWORD="test-only",
                            SESSION_COOKIE_SECURE=False)
        config.start()
        self.addCleanup(config.stop)
        self.teacher = app.test_client()
        self.auth = None
        login_teacher(self.teacher)
        self.token = self.csrf(self.teacher)

    @staticmethod
    def csrf(client):
        with client.session_transaction() as state:
            return state["_csrf"]

    def rows(self, query, args=()):
        with closing(project.get_connection()) as db:
            return [tuple(row) for row in db.execute(query, args)]

    def publish(self, rows=None, mode="standard", count=100, students=2, file=None,
                filename="bank.csv", **fields):
        if file is None:
            file = csv_file(rows if rows is not None else [mcq(i) for i in range(1, 201)])
        data = dict(title="Bank examination", allocation_mode=mode,
                    questions_per_student=str(count), student_count=str(students),
                    questions_file=(file, filename), _csrf=self.token, **fields)
        return self.teacher.post("/import-questions", data=data, auth=self.auth)

    def codes(self, quiz_id=1):
        return self.rows("SELECT id, access_code FROM quiz_allocations WHERE quiz_id=? ORDER BY id",
                         (quiz_id,))

    def student(self, code, quiz_id=1):
        client = app.test_client()
        self.assertEqual(client.get(f"/take/{quiz_id}").status_code, 200)
        token = self.csrf(client)
        response = client.post(f"/start/{quiz_id}", data={"student_name": "Student", "student_id": uuid.uuid4().hex, "_csrf": token},
                               follow_redirects=True)
        self.assertEqual(response.status_code, 200, response.data[:300])
        return client, token, response

    @staticmethod
    def ids(response):
        return list(dict.fromkeys(map(int, re.findall(rb'name="answer_(\d+)"', response.data))))

    @staticmethod
    def submission(token, allocation, ids, name="Student"):
        return {"_csrf": token, "allocation_id": str(allocation), "student_name": name,
                **{f"answer_{i}": "A" for i in ids}}

    def test_csv_standard_200(self):
        response = self.publish()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.rows("SELECT COUNT(*) FROM questions"), [(200,)])
        page = self.teacher.get("/take/1")
        self.assertEqual(len(self.ids(page)), 200)
        self.assertEqual(self.codes(), [])
        data = {"student_name": "Sample", "student_id": uuid.uuid4().hex, "_csrf": self.token,
                **{f"answer_{i}": "A" for i in self.ids(page)}}
        response = self.teacher.post("/submit-created/1", data=data)
        self.assertIn(b"200/200", response.data)

    def test_xlsx_mixed(self):
        rows = [mcq(1), ["theory", "Define CPU", "", "", "", "", "",
                         "Processes instructions", "processing, instructions"]]
        response = self.publish(file=xlsx_file(rows), filename="bank.xlsx")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.rows("SELECT question_type, keywords FROM questions ORDER BY id"),
                         [("mcq", ""), ("theory", "processing, instructions")])
        answer = self.teacher.post("/submit-created/1", data={"student_name":"Sample", "student_id": uuid.uuid4().hex,
            "_csrf":self.token, "answer_1":"A", "answer_2":"processing instructions"})
        self.assertIn(b"2/2", answer.data)

    def test_unique_200_two_students_100_each(self):
        response = self.publish(mode="unique")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(self.codes()), 2)
        self.assertIn(b"Share Quiz", self.teacher.get(response.location, auth=self.auth).data)
        (a, ac), (b, bc) = self.codes()
        one, t1, p1 = self.student(ac)
        two, t2, p2 = self.student(bc)
        ids1, ids2 = self.ids(p1), self.ids(p2)
        self.assertEqual(len(ids1), 100)
        self.assertEqual(len(ids2), 100)
        self.assertFalse(set(ids1) & set(ids2))
        self.assertEqual(set(ids1 + ids2), set(range(1, 201)))
        self.assertEqual(self.ids(one.get("/take/1")), ids1)
        # A separate browser can resume the same assigned set.
        self.assertEqual(self.ids(one.get("/take/1")), ids1)
        # Actual two simultaneous submissions.
        barrier = threading.Barrier(2)
        def submit(client, data):
            barrier.wait(timeout=5)
            return client.post("/submit-created/1", data=data)
        with ThreadPoolExecutor(max_workers=2) as pool:
            f1 = pool.submit(submit, one, self.submission(t1,a,ids1,"Student One"))
            f2 = pool.submit(submit, two, self.submission(t2,b,ids2,"Student Two"))
            for result in (f1.result(timeout=10), f2.result(timeout=10)):
                self.assertEqual(result.status_code, 200)
                self.assertIn(b"100/100", result.data)
                self.assertNotIn(b"Retry Quiz", result.data)
        self.assertEqual(self.rows("SELECT score FROM attempts"), [(100,), (100,)])
        self.assertEqual(self.rows("SELECT COUNT(*) FROM attempt_answers"), [(200,)])
        self.assertEqual(self.rows("SELECT COUNT(DISTINCT question_id) FROM attempt_answers"), [(200,)])
        self.assertEqual(self.rows("PRAGMA foreign_key_check"), [])
        self.assertIn(b"100/100 (100%)", self.teacher.get("/results", auth=self.auth).data)
        dashboard = self.teacher.get("/dashboard", auth=self.auth).data
        self.assertIn(b'data-score="100.0"', dashboard)
        self.assertIn(b"Share Quiz Link", dashboard)
        self.assertEqual(one.post("/submit-created/1", data=self.submission(t1,a,ids1)).status_code, 409)
        self.assertEqual(self.rows("SELECT COUNT(*) FROM attempts"), [(2,)])

    def test_random_sets_can_overlap(self):
        self.assertEqual(self.publish([mcq(1), mcq(2)], mode="random", count=2,
                                      students=3).status_code, 302)
        self.assertEqual(len(self.codes()),3)
        for allocation, code in self.codes():
            _, _, page = self.student(code)
            self.assertEqual(set(self.ids(page)), {1,2})

    def test_insufficient_questions_atomic(self):
        response = self.publish([mcq(1), mcq(2), mcq(3)], mode="unique", count=2, students=2)
        self.assertEqual(response.status_code, 400)
        for table in ("quizzes", "questions", "quiz_allocations", "allocated_questions"):
            self.assertEqual(self.rows(f"SELECT COUNT(*) FROM {table}"), [(0,)])

    def test_invalid_csv_atomic(self):
        invalid = mcq(2)
        invalid[6] = "Z"
        response = self.publish([mcq(1), invalid])
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Row 3", response.data)
        self.assertEqual(self.rows("SELECT COUNT(*) FROM quizzes"), [(0,)])

    def test_duplicate_question_rejected(self):
        self.assertEqual(self.publish([mcq(1), mcq(1)]).status_code, 400)
        self.assertEqual(self.rows("SELECT COUNT(*) FROM questions"), [(0,)])

    def test_unsupported_and_invalid_files(self):
        for filename in ("bank.pdf", "bank.xlsx", "bank.csv"):
            self.assertEqual(self.publish(file=io.BytesIO(b"not a workbook"),
                                          filename=filename).status_code, 400)
        self.assertEqual(self.rows("SELECT COUNT(*) FROM quizzes"), [(0,)])

    def test_xlsx_formula_rejected(self):
        row = mcq(1)
        row[2] = "=1+1"
        response = self.publish(file=xlsx_file([row]), filename="bank.xlsx")
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"formulas", response.data)

    def test_max_question_limit(self):
        self.assertEqual(self.publish([mcq(i) for i in range(501)]).status_code, 400)
        self.assertEqual(self.rows("SELECT COUNT(*) FROM quizzes"), [(0,)])
        self.assertEqual(self.publish([mcq(i) for i in range(500)]).status_code, 200)
        self.assertEqual(self.rows("SELECT COUNT(*) FROM questions"), [(500,)])

    def test_teacher_only_import_and_codes(self):
        anonymous = app.test_client()
        anonymous.get("/quiz")
        token = self.csrf(anonymous)
        self.assertEqual(anonymous.post("/import-questions", data={
            "_csrf":token,"title":"Unauthorized","questions_file":(csv_file([mcq(1)]),"bank.csv")
        }).status_code, 302)
        self.assertEqual(anonymous.get("/question-template.csv").status_code, 302)
        self.assertEqual(self.publish(mode="unique").status_code,302)
        self.assertEqual(anonymous.get("/quiz/1/codes").status_code, 302)
        self.assertEqual(self.teacher.post("/import-questions", data={}, auth=self.auth).status_code,403)
        self.assertEqual(self.teacher.get("/question-template.csv", auth=self.auth).status_code,200)

    def test_name_required_and_codes_not_exposed(self):
        self.assertEqual(self.publish(mode="unique").status_code, 302)
        code = self.codes()[0][1]
        student = app.test_client()
        page = student.get("/take/1")
        self.assertEqual(self.ids(page), [])
        self.assertNotIn(code.encode(), page.data)
        self.assertNotIn(code.encode(), student.get("/quizzes").data)
        token = self.csrf(student)
        self.assertEqual(student.post("/start/1", data={"_csrf":token,"access_code":"wrong"}).status_code,400)
        self.assertEqual(student.post("/submit-created/1", data={"_csrf":token,
            "student_name":"Unknown","allocation_id":"1","answer_1":"A"}).status_code,403)
        self.assertEqual(self.rows("SELECT COUNT(*) FROM attempts"),[(0,)])

    def test_access_code_alone_cannot_start_quiz(self):
        self.publish(mode="unique")
        code = self.codes()[0][1]
        self.publish(mode="unique")
        student = app.test_client()
        student.get("/take/2")
        self.assertEqual(student.post("/start/2",data={"_csrf":self.csrf(student),
                            "access_code":code}).status_code,400)

    def test_unassigned_question_rejected(self):
        self.publish(mode="unique")
        (a, ac), (b, _) = self.codes()
        student, token, page = self.student(ac)
        ids = self.ids(page)
        foreign_id = self.rows("SELECT question_id FROM allocated_questions WHERE allocation_id=? LIMIT 1",
                               (b,))[0][0]
        data = self.submission(token,a,ids)
        data[f"answer_{foreign_id}"] = "A"
        self.assertEqual(student.post("/submit-created/1",data=data).status_code,400)
        self.assertEqual(student.post("/submit-created/1",data=self.submission(token,b,ids)).status_code,403)
        self.assertEqual(student.post("/submit-created/1",data=self.submission(token,a,ids[:-1])).status_code,400)
        self.assertEqual(self.rows("SELECT COUNT(*) FROM attempts"),[(0,)])
        self.assertEqual(student.post("/submit-created/1",data=self.submission(token,a,ids)).status_code,200)

    def test_concurrent_same_allocation_one_submission(self):
        self.publish([mcq(1), mcq(2)],mode="unique",count=1,students=2)
        allocation, code = self.codes()[0]
        one, t1, p1 = self.student(code)
        two = app.test_client()
        with one.session_transaction() as state:
            saved_session = dict(state)
        with two.session_transaction() as state:
            state.update(saved_session)
        t2 = t1
        p2 = two.get("/take/1")
        barrier = threading.Barrier(2)
        def submit(client, token, page):
            barrier.wait(timeout=5)
            return client.post("/submit-created/1",data=self.submission(token,allocation,self.ids(page))).status_code
        with ThreadPoolExecutor(max_workers=2) as pool:
            f1 = pool.submit(submit,one,t1,p1)
            f2 = pool.submit(submit,two,t2,p2)
            self.assertEqual(sorted([f1.result(timeout=10),f2.result(timeout=10)]),[200,409])
        self.assertEqual(self.rows("SELECT COUNT(*) FROM attempts"),[(1,)])
        self.assertEqual(self.rows("SELECT COUNT(*) FROM attempt_answers"),[(1,)])

    def test_legacy_db_migration(self):
        # Construct the pre-update schema and a historical attempt, then migrate twice.
        with closing(sqlite3.connect(project.DATABASE)) as db, db:
            db.executescript("""
              DROP TABLE allocated_questions; DROP TABLE quiz_allocations;
              DROP TABLE attempt_answers; DROP TABLE attempts; DROP TABLE questions; DROP TABLE quizzes;
              CREATE TABLE quizzes (id INTEGER PRIMARY KEY, title TEXT NOT NULL,
                question TEXT NOT NULL, option_a TEXT NOT NULL, option_b TEXT NOT NULL,
                option_c TEXT NOT NULL, option_d TEXT NOT NULL, correct_answer TEXT NOT NULL);
              CREATE TABLE questions (id INTEGER PRIMARY KEY, quiz_id INTEGER NOT NULL,
                question TEXT NOT NULL, option_a TEXT NOT NULL, option_b TEXT NOT NULL,
                option_c TEXT NOT NULL, option_d TEXT NOT NULL, correct_answer TEXT NOT NULL,
                question_type TEXT NOT NULL DEFAULT 'mcq', expected_answer TEXT DEFAULT '',
                keywords TEXT DEFAULT '', FOREIGN KEY(quiz_id) REFERENCES quizzes(id));
              CREATE TABLE attempts (id INTEGER PRIMARY KEY, quiz_id INTEGER NOT NULL,
                student_name TEXT NOT NULL, selected_answer TEXT NOT NULL, score INTEGER NOT NULL,
                submitted_at TEXT DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY(quiz_id) REFERENCES quizzes(id));
              CREATE TABLE attempt_answers(id INTEGER PRIMARY KEY, attempt_id INTEGER NOT NULL,
                question_id INTEGER NOT NULL, selected_answer TEXT NOT NULL, is_correct INTEGER NOT NULL,
                FOREIGN KEY(attempt_id) REFERENCES attempts(id), FOREIGN KEY(question_id) REFERENCES questions(id));
              INSERT INTO quizzes VALUES(1,'Legacy quiz','Legacy?','1','2','3','4','A');
              INSERT INTO questions VALUES(1,1,'Legacy?','1','2','3','4','A','mcq','','');
              INSERT INTO attempts(quiz_id,student_name,selected_answer,score) VALUES(1,'Legacy student','A',1);
              INSERT INTO attempt_answers VALUES(1,1,1,'A',1);
            """)
        project.init_db()
        project.init_db()
        self.assertEqual(self.rows("SELECT title,allocation_mode FROM quizzes"),[("Legacy quiz","standard")])
        self.assertEqual(self.rows("SELECT student_name,score FROM attempts"),[("Legacy student",1)])
        self.assertEqual(self.rows("PRAGMA foreign_key_check"),[])
        self.assertIn(b"Legacy?",self.teacher.get("/take/1").data)
        self.assertIn(b"1/1 (100%)",self.teacher.get("/results",auth=self.auth).data)

    def test_manual_allocated_quiz(self):
        response = self.teacher.post("/create",auth=self.auth,data={
            "_csrf":self.token,"title":"Manual", "allocation_mode":"unique",
            "questions_per_student":"1","student_count":"1","question_1":"Manual question",
            "question_type_1":"mcq","option_a_1":"A1","option_b_1":"B1","option_c_1":"C1",
            "option_d_1":"D1","correct_answer_1":"A"})
        self.assertEqual(response.status_code,302)
        self.assertEqual(len(self.codes()),1)


if __name__ == "__main__":
    unittest.main()
