# Evalora — Online Quiz Platform

**Create. Assess. Improve.**

Evalora is a Flask application for creating quizzes, collecting student responses and publishing scores immediately after submission. It stores quizzes, attempts and individual answers in SQLite.

## Run locally on Windows

Use Python 3.11 and Git. If you already have the project open in VS Code, skip the clone commands and start in the folder containing `run.py`.

```powershell
git clone https://github.com/PrajitNova08/online-quiz-platform.git
cd online-quiz-platform
```

Install the dependencies in an isolated environment and start the development server:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run.py
```

Open http://127.0.0.1:5000 in a browser. Press Ctrl+C in the terminal to stop the server. Keep `.venv/` and `quiz.db` out of version control.

## Try a quiz

1. Select **Create Quiz**, enter a title and add one to five questions. You can mix multiple-choice and written questions.
2. For multiple-choice questions, enter four distinct options and select the correct one. For written questions, provide a reference answer and comma-separated keywords.
3. Open **Quizzes**, select the quiz, enter a sample name and submit your answers. The score appears immediately.
4. Open **Results** to review individual responses and submission times in IST. Use **Dashboard** to compare attempt counts and score percentages across quizzes.

## How scoring works

Each question is worth one mark. Multiple-choice answers must match the selected answer key. Written answers earn one mark when at least 60% of the configured keywords match as whole words. There is no partial credit.

For example, with `input, processing, output`, matching two of the three keywords earns one mark. The reference answer supports review; the grader does not evaluate meaning. It may miss synonyms or accept incorrect statements that contain the keywords. Review written answers manually before using scores for consequential decisions.

## Tests and continuous integration

From the project root, run the test suite in the virtual environment:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s app/tests -v
```

The suite covers page loading, input validation, quiz creation, submission, written-answer grading and invalid URLs. GitHub Actions runs automated checks on pushes and pull requests targeting `main`. See [workflow runs](https://github.com/PrajitNova08/online-quiz-platform/actions).

## Project structure

| Path | Responsibility |
| --- | --- |
| `run.py` | Local development entry point |
| `app/__init__.py` | Flask application setup |
| `app/project.py` | Routes, scoring and SQLite operations |
| `app/templates/` | Jinja page templates and shared layout |
| `app/static/` | Styles, theme controls and browser interactions |
| `app/tests/test_app.py` | Automated tests |
| `.github/workflows/ci.yml` | Continuous integration workflow |
| `requirements.txt` | Python dependencies |

## Privacy and deployment

This internship prototype has no login or role-based access controls. Anyone who can reach the app can access results. Use fictional student data only. Before public deployment, restrict access to teacher functions and results, disable debug mode, use a production server and configure persistent database storage.
