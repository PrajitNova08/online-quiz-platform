"""Branding smoke tests with isolated quiz storage."""
import os
import tempfile
import unittest
from unittest.mock import patch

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



class BrandingTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        database = patch.object(project, "DATABASE", os.path.join(temp.name, "brand.db"))
        database.start()
        self.addCleanup(database.stop)
        config = patch.dict(app.config, TESTING=True, TEACHER_PASSWORD="brand-test-password",
                            SESSION_COOKIE_SECURE=False)
        config.start()
        self.addCleanup(config.stop)
        project.init_db()
        self.client = app.test_client()

    def test_public_brand_and_favicon(self):
        for path in ("/", "/quizzes", "/quiz"):
            response = self.client.get(path)
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"lessyouknow", response.data)
            self.assertIn(b"img/lessyouknow-mark.png", response.data)
            self.assertNotIn(b"Evalora", response.data)
        self.assertIn(b"find out how much.", self.client.get("/").data)
        with self.client.get("/static/img/lessyouknow-mark.png") as response:
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.mimetype, "image/png")
        self.assertIn(b"lessyouknow", self.client.get("/missing-page").data)

    def test_teacher_brand_and_session_auth(self):
        response = self.client.get("/create")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login", response.location)
        login_teacher(self.client)
        for path in ("/create", "/dashboard", "/results"):
            response = self.client.get(path, auth=None)
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"lessyouknow", response.data)
        response = self.client.get("/question-template.csv", auth=None)
        self.assertEqual(response.status_code, 200)
        self.assertIn("lessyouknow-questions.csv", response.headers["Content-Disposition"])

    def test_sample_quiz_still_scores(self):
        self.client.get("/quiz")
        with self.client.session_transaction() as state:
            token = state["_csrf"]
        response = self.client.post("/submit", data={"_csrf": token, "q1": "A", "q2": "B"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"100%", response.data)
        self.assertIn(b"lessyouknow", response.data)
