
import os
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from app import app, project


class OnlineQuizPlatformTests(unittest.TestCase):

    def setUp(self):
        # Give every test its own temporary database
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_database = os.path.join(
            self.temp_dir.name,
            "test_quiz.db"
        )

        self.database_patch = patch.object(
            project,
            "DATABASE",
            self.test_database
        )
        self.database_patch.start()

        project.init_db()

        app.config["TESTING"] = True
        self.client = app.test_client()

    def tearDown(self):
        self.database_patch.stop()
        self.temp_dir.cleanup()

    def create_mcq_quiz(self):
        response = self.client.post(
            "/create",
            data={
                "title": "Python Basics Test",
                "question_1": "What is Python?",
                "question_type_1": "mcq",
                "option_a_1": "Programming language",
                "option_b_1": "Car",
                "option_c_1": "Animal",
                "option_d_1": "Operating system",
                "correct_answer_1": "A"
            }
        )

        self.assertEqual(response.status_code, 200)

        connection = sqlite3.connect(self.test_database)
        quiz_id = connection.execute(
            "SELECT id FROM quizzes ORDER BY id DESC LIMIT 1"
        ).fetchone()[0]

        question_id = connection.execute(
            "SELECT id FROM questions WHERE quiz_id = ?",
            (quiz_id,)
        ).fetchone()[0]

        connection.close()

        return quiz_id, question_id

    def test_homepage_loads(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            b"Online Quiz Platform",
            response.data
        )

    def test_quiz_creation(self):
        response = self.client.post(
            "/create",
            data={
                "title": "Python Basics Test",
                "question_1": "What is Python?",
                "question_type_1": "mcq",
                "option_a_1": "Programming language",
                "option_b_1": "Car",
                "option_c_1": "Animal",
                "option_d_1": "Operating system",
                "correct_answer_1": "A"
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Quiz created successfully", response.data)

    def test_student_can_submit_quiz(self):
        quiz_id, question_id = self.create_mcq_quiz()

        response = self.client.post(
            f"/submit-created/{quiz_id}",
            data={
                "student_name": "Test Student",
                f"answer_{question_id}": "A"
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Test Student", response.data)
        self.assertIn(b"1", response.data)

    def test_theory_answer_grading(self):
        result = project.grade_theory(
            "Python is a programming language",
            "Python, programming language, interpreted"
        )

        self.assertEqual(result, 1)

    def test_dashboard_loads(self):
        response = self.client.get("/dashboard")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Teacher Dashboard", response.data)

    def test_quiz_list_loads(self):
        response = self.client.get("/quizzes")

        self.assertEqual(response.status_code, 200)

    def test_results_page_loads(self):
        response = self.client.get("/results")

        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
