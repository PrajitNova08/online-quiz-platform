# Architecture

Browser forms → Flask routes in `app/project.py` → SQLite (`quiz.db`) → Jinja templates → browser. `app/__init__.py` initializes Flask; `run.py` starts the local server. Shared layout: `app/templates/base.html`. CSS and JavaScript reside in `app/static`.

## Logical data model

A quiz has multiple questions and can receive many attempts. Each attempt records a student name, score and submission time. The `attempt_answers` table stores per-question responses and grading outcomes. The dashboard aggregates attempts by quiz.

SQLite needs writable, persistent storage. Keep the database outside version control.
