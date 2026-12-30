# lessyouknow — Change request: bulk import and per-student question allocation

**Revision:** Feature implementation following the initial project closure.
**Baseline:** `1d3c12d` (existing SDLC documents and historical test evidence remain valid for their stated builds).
**Status:** Implemented and validated on the pre-rebrand release (merge `e07eeda`); user reported successful Windows, browser, CI and hosted checks.

## 1. Business change and requirements

The mentor requested a way to upload a large existing question bank instead of entering each question manually, and to provide distinct shuffled sets from one bank to different students. The original project remains available without changes to the assessment workflow for existing quizzes.

| ID | New requirement | Acceptance criteria |
|---|---|---|
| CR-001 / FR-106 | Bulk import | Teachers upload CSV or XLSX with up to 500 MCQ/theory questions; all valid rows are stored atomically. |
| FR-107 | Import template and validation | Download a nine-column template; missing fields, duplicate questions, invalid files and incomplete answer keys are rejected without partial writes. |
| CR-002 / FR-108 | Configurable question count and allocation | Standard mode presents all questions; random mode samples without repetition within each set; unique mode guarantees no overlapping question IDs between allocated sets. |
| FR-109 | Per-student access codes | One private code per requested student slot; only a teacher can retrieve codes; code opens its assigned quiz and set. |
| FR-110 | Persisted allocation and capacity | Reopening or refreshing a valid code yields exactly the same questions and order; unique mode rejects insufficient banks before saving. |
| FR-111 | Correct scoring and reporting | Only assigned questions are accepted, graded and recorded; percentages use the student's actual recorded question count. |
| FR-112 | Single-submission allocation | Concurrent or repeated submissions of the same access code cannot create duplicate attempts. |
| NFR-076 | Compatibility and data migration | Existing standard quizzes and historical attempts remain available; migration is additive and repeatable. |
| NFR-077 | Access control and input protection | Uploads, template downloads and access-code management require teacher credentials; POST requests require CSRF validation. |

These are additive requirements. The original 198-item requirement inventory and original 100-case test inventory are historical baseline artifacts; the traceability and execution results for this feature are recorded separately here. Existing 1–5 question limits apply to manual creation, not spreadsheet import.

## 2. Teacher workflow

1. Sign in as `teacher`, open **Create Quiz**, and select **Import question bank**.
2. Download the template; open it in Excel or a spreadsheet editor, remove the example rows and fill in one question per row. Save as UTF-8 CSV or XLSX.
3. Enter a quiz title and select the file. Choose the question delivery mode:
   - **Standard**: every student gets all questions; no code required.
   - **Randomized**: each access code receives its configured number of randomly selected questions; different sets may overlap.
   - **Unique**: shuffle the entire bank once and assign disjoint slices of the selected size. The bank must have at least `questions per student × number of students` questions. Excess questions are left unused. Each code receives one set.
4. For the requested demonstration, upload `examples/demo-question-bank.csv` (200 questions), choose **Unique**, set questions per student to 100 and number of students to 2, and publish.
5. The teacher sees two private codes and the common student-entry URL. Share the URL and a different code privately with each participant.
6. Each student opens the link, enters the code and completes 100 questions. The assigned questions and their order do not change on reload. The same unsubmitted code can resume the question set in another browser; answers themselves are not saved until submission.
7. Review scores in **Results** or **Dashboard**. Use **Manage access codes** under the relevant quiz on the dashboard to retrieve codes and check submission status.

## 3. File format and constraints

| Column | MCQ | Theory |
|---|---|---|
| question_type | mcq | theory |
| question | Required (1–1000 chars) | Required (1–1000 chars) |
| option_a, option_b, option_c, option_d | Four distinct options (1–300 chars each) | Leave blank |
| correct_answer | A, B, C or D | Leave blank |
| expected_answer | Leave blank | Required, max 5000 chars |
| keywords | Leave blank | Required, comma-separated, max 500 chars |

All nine column headers must exist; their order may vary. CSV accepts UTF-8 with or without BOM and standard CSV quoting. For XLSX only the first sheet is imported; use literal values, not formulas. One file per quiz, up to 500 questions, 200 access codes. Whole HTTP request limit remains 1 MiB (multipart overhead counts); XLSX expansion is capped at 16 MiB. Duplicate normalized question text is rejected in bulk imports. Question difficulty and topic balance are not inferred.

## 4. Technical design

- `app/question_bank.py`: spreadsheet parser, question validation, allocation capacity checks and randomized set generation.
- `app/project.py`: reusable quiz publishing transaction, new teacher endpoints, student code entry, server-authoritative grading, dashboard score denominators.
- `app/security.py`: teacher-only import, code management and template download.
- SQLite additions are backward compatible: `quizzes.allocation_mode` defaults to standard and `quizzes.questions_per_student` is nullable for old records. New tables store `quiz_allocations` (quiz, random bearer code, optional submitted attempt) and `allocated_questions` (allocation, question, position). Foreign keys are enabled on app connections.
- All quiz rows and assigned sets are written in one transaction. A unique mode allocation uses a single shuffle, then slices; the sets are stored when the quiz is published, rather than chosen again during submission.
- A signed session binds the active allocation to a quiz. The submit route verifies the allocation, exact submitted answer IDs and unconsumed code inside a SQLite write transaction before storing attempt details. The submitted attempt and consumed code commit atomically.

```mermaid
erDiagram
    QUIZZES ||--o{ QUESTIONS : contains
    QUIZZES ||--o{ QUIZ_ALLOCATIONS : provides
    QUIZ_ALLOCATIONS ||--o{ ALLOCATED_QUESTIONS : assigns
    QUESTIONS ||--o{ ALLOCATED_QUESTIONS : selected
    QUIZZES ||--o{ ATTEMPTS : records
    QUIZ_ALLOCATIONS o|--o| ATTEMPTS : consumes
    ATTEMPTS ||--o{ ATTEMPT_ANSWERS : includes
    QUESTIONS ||--o{ ATTEMPT_ANSWERS : grades
```

## 5. Validation and traceability

Executed using Flask 3.1.3 and Python 3.12 in an isolated Linux workspace, with temporary SQLite files. The existing Python 3.11 CI configuration remains in place and now installs all declared dependencies. No live deployment or real student data was used.

| Test | Requirement | Verification | Result |
|---|---|---|---|
| BI-01 | FR-106 | 200-question CSV import and full standard submission | PASS |
| BI-02 | FR-106, FR-111 | XLSX mixed MCQ and theory, grade both | PASS |
| BI-03 | FR-108–112 | 200 questions, two sets of 100; zero overlap/all IDs covered, stable order; concurrent submissions, report 100/100 | PASS |
| BI-04 | FR-108 | Randomized sets can overlap, no repeats within a set | PASS |
| BI-05 | FR-110 | Insufficient bank rejected; no partial inserts | PASS |
| BI-06 | FR-107 | Invalid CSV answer key with row feedback; transaction not created | PASS |
| BI-07 | FR-107 | Duplicate question text rejected | PASS |
| BI-08 | FR-107 | Unsupported and invalid file formats rejected | PASS |
| BI-09 | FR-107 | XLSX formula rejected | PASS |
| BI-10 | FR-106 | 500-question cap accepted; 501 rejected | PASS |
| BI-11 | FR-109, NFR-077 | Anonymous import/code access denied, token checks, download | PASS |
| BI-12 | FR-109 | Invalid code and unassigned submission rejected; no code exposed publicly | PASS |
| BI-13 | FR-109 | Code cannot open another quiz | PASS |
| BI-14 | FR-111 | Extra/missing answer IDs and mismatched allocation rejected; valid answers accepted | PASS |
| BI-15 | FR-112 | Concurrent reuse of one code results in exactly one submission | PASS |
| BI-16 | NFR-076 | Old database and attempt migrated twice without data loss | PASS |
| BI-17 | FR-108 | Existing manual builder can also create an allocated quiz | PASS |

Original unit suite: 22 passed. New feature suite: 17 passed. Total: **39 passed, 0 failed**. The existing extended security retest also reproduced 53 PASS, 4 PARTIAL, 13 MANUAL and no failures; these overlap the test inventory and are not added to the unit-test total. These are executable tests, not extra entries in the historical test inventory. Browser/device checks, current-build load benchmarking and hosted deployment verification are separate outstanding activities.

## 6. Limitations and release checklist

- Access codes are bearer credentials, not verified student identities; the teacher must assign and keep them private. They do not prevent students from sharing a code or photographing a quiz. The first successful submission consumes the code.
- No student account, autosaved answers, password recovery, editing of published banks or difficulty balancing is added in this feature.
- SQLite remains the storage engine. On an ephemeral host, a restart/redeployment can erase all data and codes. The existing demonstration-only deployment limitations remain in effect.
- Back up the local SQLite database before deployment/migration. Run all unit tests; manually test both forms, two browser sessions and dashboard; review the Git diff and merge only after CI passes. Verify the hosted feature with fictional data after deployment.

Windows verification: All 39 automated tests passed. Browser checks confirmed 100-question allocations for two students and correct scoring for both student submissions.
