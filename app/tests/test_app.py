import os
import tempfile
import unittest
from contextlib import closing
from unittest.mock import patch

from app import app, project


class OnlineQuizPlatformTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.test_database = os.path.join(temp.name, 'test_quiz.db')
        database = patch.object(project, 'DATABASE', self.test_database)
        database.start()
        self.addCleanup(database.stop)
        self.addCleanup(app.config.update, TESTING=app.config['TESTING'])
        app.config['TESTING'] = True
        project.init_db()
        self.client = app.test_client()
        self.mcq = {
            'title': 'Python Basics Test', 'question_1': 'What is Python?',
            'question_type_1': 'mcq', 'option_a_1': 'Programming language',
            'option_b_1': 'Car', 'option_c_1': 'Animal',
            'option_d_1': 'Operating system', 'correct_answer_1': 'A'
        }

    def rows(self, sql):
        with closing(project.get_connection()) as db:
            return [tuple(row) for row in db.execute(sql)]

    def create_mcq_quiz(self):
        response = self.client.post('/create', data=self.mcq)
        self.assertEqual(response.status_code, 200)
        return self.rows('SELECT quiz_id, id FROM questions')[0]

    def test_homepage_loads(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Online Quiz Platform', response.data)

    def test_quiz_creation(self):
        response = self.client.post('/create', data=self.mcq)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Quiz created successfully', response.data)

    def test_student_can_submit_quiz(self):
        quiz_id, question_id = self.create_mcq_quiz()
        response = self.client.post(f'/submit-created/{quiz_id}', data={
            'student_name': 'Test Student', f'answer_{question_id}': 'A'
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Test Student', response.data)
        self.assertIn(b'1', response.data)
        self.assertEqual(self.rows('SELECT quiz_id, student_name, score FROM attempts'),
                         [(quiz_id, 'Test Student', 1)])

    def test_theory_answer_grading(self):
        self.assertEqual(project.grade_theory('Python is a programming language',
                         'Python, programming language, interpreted'), 1)

    def test_dashboard_loads(self):
        response = self.client.get('/dashboard')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Teacher Dashboard', response.data)

    def test_quiz_list_loads(self):
        self.assertEqual(self.client.get('/quizzes').status_code, 200)

    def test_results_page_loads(self):
        self.assertEqual(self.client.get('/results').status_code, 200)

    def assert_quiz_rejected(self, data):
        response = self.client.post('/create', data=data)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(self.rows('SELECT id FROM quizzes'), [])
        self.assertEqual(self.rows('SELECT id FROM questions'), [])

    def test_empty_title(self):
        self.assert_quiz_rejected(dict(self.mcq, title=''))

    def test_no_questions(self):
        self.assert_quiz_rejected({'title': 'Empty quiz'})

    def test_duplicate_options(self):
        self.assert_quiz_rejected(dict(self.mcq, option_c_1='Car'))

    def test_missing_option(self):
        self.assert_quiz_rejected(dict(self.mcq, option_d_1=''))

    def test_missing_keywords(self):
        self.assert_quiz_rejected({
            'title': 'Theory', 'question_1': 'What is Python?',
            'question_type_1': 'theory', 'expected_answer_1': 'A programming language',
            'keywords_1': ''
        })

    def assert_name_rejected(self, name):
        quiz_id, question_id = self.create_mcq_quiz()
        response = self.client.post(f'/submit-created/{quiz_id}', data={
            'student_name': name, f'answer_{question_id}': 'A'
        })
        self.assertEqual(response.status_code, 400)
        self.assertEqual(self.rows('SELECT id FROM attempts'), [])
        self.assertEqual(self.rows('SELECT id FROM attempt_answers'), [])

    def test_empty_name(self):
        self.assert_name_rejected('')

    def test_spaces_only_name(self):
        self.assert_name_rejected('   ')

    def assert_not_found(self, path):
        response = self.client.get(path)
        self.assertEqual(response.status_code, 404)
        self.assertIn(b'Page not found', response.data)

    def test_invalid_quiz_id(self):
        self.assert_not_found('/take/999')

    def test_invalid_attempt_id(self):
        self.assert_not_found('/attempt/999')

    def test_title_too_long(self):
        self.assert_quiz_rejected(dict(self.mcq, title='x' * 121))

    def test_incorrect_theory_answer(self):
        self.assertEqual(project.grade_theory('Python is a snake',
                         'Python, programming language, interpreted'), 0)

    def test_unknown_url(self):
        self.assert_not_found('/missing-page')


if __name__ == '__main__':
    unittest.main()
