# lessyouknow — Application architecture

Version 1.1 · 24 December 2026 · Draft for review

## 1. Request flow

lessyouknow is a server-rendered Flask application. `run.py` starts local development; the hosted demonstration uses Gunicorn. `app/__init__.py` initializes Flask. Templates share `app/templates/base.html`; CSS and JavaScript live in `app/static`.

```mermaid
flowchart LR
    Browser -->|HTTP request| Flask
    Flask --> Checks{Access and input checks}
    Checks -->|Rejected| Error[Error response]
    Checks -->|Accepted| Routes[app/project.py]
    Routes <-->|SQL| DB[(SQLite: quiz.db)]
    Routes --> Views[Jinja templates]
    Views -->|HTML| Browser
    Error --> Browser
```

The diagram summarizes dynamic requests, not the exact order of hooks. Some routes return a response directly without querying SQLite or rendering a template.

## 2. Access and validation

`app/security.py` supplies request protections. A shared HTTP Basic teacher credential protects creation, the dashboard, results and attempt details. Students can take quizzes without an account. A submitted name is not proof of identity. The gate does not separate individual teachers or enforce quiz ownership.

POST requests require a CSRF token tied to the browser session. A valid token does not replace teacher authentication. Use HTTPS for hosted access and keep secrets out of source control. See [Security](security.md).

`app/project.py` limits requests to 1 MiB, rejects repeated form keys and checks field lengths. Route-specific validation checks required values and answer choices. Duplicate field checks do not prevent a second valid submission.

## 3. Routes and responsibilities

| Route | Method | Purpose |
|---|---|---|
| `/` and `/quizzes` | GET | Show the home page and quiz library. |
| `/create` | GET, POST | Display the teacher form or save a quiz with 1–5 questions. |
| `/take/<quiz_id>` | GET | Load the quiz and its questions in ID order. |
| `/submit-created/<quiz_id>` | POST | Validate answers, calculate the score, save the attempt and return the result. |
| `/results` | GET | List submissions, newest first, for the teacher. |
| `/attempt/<attempt_id>` | GET | Show the teacher each response and its grading outcome. |
| `/dashboard` | GET | Aggregate overall and per-quiz performance for the teacher. |
| `/quiz` and `/submit` | GET and POST respectively | Run the two-question sample. It displays a score without saving an attempt. |

## 4. Data model and writes

```mermaid
erDiagram
    quizzes ||--|{ questions : contains
    quizzes ||--o{ attempts : receives
    attempts ||--o{ attempt_answers : records
    questions ||--o{ attempt_answers : references
```

`init_db()` runs when the routes module loads. It creates missing tables, adds missing theory columns and backfills quizzes that have no question rows. These startup checks are not a versioned migration system.

Creation stores the title and legacy first-question fields in `quizzes`, then writes all question rows to `questions`. Submission inserts the name, score and answer summary into `attempts`, then uses the new attempt ID for each `attempt_answers` row. Each workflow commits after its related inserts. The connection helper does not explicitly enable SQLite foreign key enforcement.

## 5. Grading and reporting

Each correct answer earns one mark. MCQs compare the selected letter with the stored key. Creation normalizes and deduplicates comma-separated theory keywords. Grading matches at least 60% of those terms using case-insensitive text normalization and regex word boundaries. The expected answer supports review, not semantic scoring.

Results use saved answer counts as the denominator and fall back to a raw score if none exist. Dashboard percentages use current quiz question counts. These can diverge if historical records are incomplete or question counts change. Results and attempt details display timestamps in IST.

## 6. Deployment boundaries

The database is `quiz.db` at the repository root. Keep it out of Git. The Render demonstration uses ephemeral storage, so records may disappear after redeployment or instance replacement. Use fictional data only. A local backup does not protect hosted records.

Results and dashboard queries are not paginated. Historical local load tests do not establish secured-build or hosted capacity. See [Performance testing](performance-testing.md) and [Limitations and future enhancements](limitations-and-future-enhancements.md).

## Feature extension — Bulk import and question allocation

See the [feature technical design and schema diagram](bulk-import-allocation.md#4-technical-design) for the import and question allocation extension.
