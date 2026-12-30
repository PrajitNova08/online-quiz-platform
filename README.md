# lessyouknow — Online Quiz Platform

**find out how much.**

lessyouknow is a Flask application for creating quizzes, collecting student responses and publishing scores immediately after submission. It stores quizzes, attempts and individual answers in SQLite.

**Formerly Evalora.** This is the same application, with a refreshed brand. The existing repository, demo URL, data model and environment variable names are unchanged. See the [rebranding change record](docs/rebranding.md).

[Open the Render demo](https://online-quiz-platform-im2n.onrender.com/) · [User guide](docs/user-guide.md) · [CI runs](https://github.com/PrajitNova08/online-quiz-platform/actions)

**Demo only:** Use fictional names and answers. The hosted SQLite database can reset after a restart or redeployment. An empty library may mean a teacher needs to create a new quiz.

## What you can do

- **Students** can take a quiz without an account and see their score immediately.
- **Teachers** can create mixed quizzes manually or import up to 500 questions from CSV/Excel, allocate fixed shuffled sets to students, inspect answers and compare quiz performance using a shared teacher login.
- **Individual sets**: choose randomized or non-overlapping allocation, specify questions per student and issue one code per student. See the [feature guide and SDLC change record](docs/bulk-import-allocation.md).

## Architecture

```mermaid
flowchart LR
    B[Browser] -->|HTTPS| G[Gunicorn on Render]
    G --> F[Flask]
    F --> T[Jinja2 templates]
    F <--> D[(SQLite)]
```

Locally, `run.py` starts Flask's development server instead of Gunicorn. Flask validates submissions and calculates scores on the server.

## Run locally on Windows

Use Python 3.11 and Git. If you already have the project open in VS Code, skip the clone commands and start in the folder containing `run.py`.

```powershell
git clone https://github.com/PrajitNova08/online-quiz-platform.git
cd online-quiz-platform
```

Install the dependencies in an isolated environment using PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Set the teacher password and generate a session secret in the same terminal. Choose a new password for local use, not the hosted password.

```powershell
$env:EVALORA_PASSWORD = [System.Net.NetworkCredential]::new("", (Read-Host "Teacher password" -AsSecureString)).Password
$env:EVALORA_SECRET = .\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))"
.\.venv\Scripts\python.exe run.py
```

Open http://127.0.0.1:5000 in a browser. Press Ctrl+C in the terminal to stop the server. Keep `.venv/` and `quiz.db` out of version control.

## Try a quiz

1. Select **Create Quiz**. At the browser prompt, use `teacher` and your configured password. Enter a title and add one to five questions. You can mix multiple-choice and written questions.
2. For multiple-choice questions, enter four distinct options and select the correct one. For written questions, provide a reference answer and comma-separated keywords.
3. Open **Quizzes**, select the quiz, enter a sample name and submit your answers. The score appears immediately.
4. Open **Results** to review individual responses and submission times in IST. Use **Dashboard** to compare attempt counts and score percentages across quizzes.
5. For the 200-question example, upload [demo-question-bank.csv](examples/demo-question-bank.csv), choose **Unique**, enter 100 questions per student and 2 students, and share the generated codes privately.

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
| `app/question_bank.py` | CSV/XLSX parsing, allocation and validation |
| `app/templates/` | Jinja page templates and shared layout |
| `app/static/` | Styles, theme controls and browser interactions |
| `app/tests/test_app.py` | Automated tests |
| `.github/workflows/ci.yml` | Continuous integration workflow |
| `requirements.txt` | Python dependencies |

| `app/security.py` | Teacher authentication and form protection |
| `performance/` | Local performance and security checks |
| `docs/` | Requirements, guides and test evidence |

## Security and privacy

Quiz creation, spreadsheet import, code management, the dashboard, results and attempt details require HTTP Basic authentication. Without a configured `EVALORA_PASSWORD`, teacher access is denied. A shared login does not identify individual teachers or separate their records.

POST forms require a valid CSRF token. If a form is rejected after a restart, reopen it before retrying. Never commit credentials, session secrets or student databases.

## Test evidence and limits

The recorded local unit test run for revision `aac7493` passed 22 tests. This is a historical result, not a live CI status.

| Earlier local benchmark | Observation |
| --- | --- |
| Submission bursts of 10, 25 and 50 concurrent requests | 85 successful submissions across three bursts |
| Seeded reporting dataset | 1,000 attempts and 5,000 individual answers |

These benchmarks predate the authentication and CSRF changes. They do not establish current production capacity. The seeded attempts were stored records, not concurrent users.

## Deployment

GitHub Actions checks changes targeting `main`. Render hosts the demo using Gunicorn. Check the deployment separately from CI: a passing test run does not confirm that the hosted site is running the same revision.

For a hosted instance, set `EVALORA_PASSWORD` and a stable, randomly generated `EVALORA_SECRET` in the hosting environment. Use HTTPS and disable debug mode. See the [deployment guide](docs/deployment.md) for setup and storage caveats.

## Documentation

| Topic | Documents |
| --- | --- |
| Planning | [Business requirements](docs/BRD.md) · [Product requirements](docs/PRD.md) · [Requirements summary](docs/requirements.md) |
| Design | [Technical requirements](docs/TRD.md) · [Architecture](docs/architecture.md) |
| Verification | [Traceability matrix](docs/RTM.md) · [Testing guide](docs/testing.md) · [Test cases](docs/test-cases.md) · [Performance report](docs/performance-testing.md) |
| Operations | [User guide](docs/user-guide.md) · [Security](docs/security.md) · [Deployment](docs/deployment.md) |
| Planning ahead | [Limitations and future enhancements](docs/limitations-and-future-enhancements.md) |

## Future work

Priorities for use beyond a demonstration include persistent storage with tested backups, individual teacher accounts with access controls and pagination for large result sets. These are proposed improvements, not current features.

## Author

[PrajitNova08](https://github.com/PrajitNova08) · Internship project
