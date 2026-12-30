# lessyouknow — Functional requirements summary

Version 1.1 | Application baseline: `aac7493` | 24 December 2026

This summary describes the demonstration build. The acceptance checks below specify expected behaviour, not results of a new test run. Use fictional student data only.

## 1. Access and form protection

Students may browse and take quizzes without an account. A submitted name identifies an attempt but does not verify the student's identity.

Quiz creation, the dashboard, results and individual reports require shared teacher credentials via HTTP Basic authentication. Missing or invalid credentials must return 401 on protected GET requests. This gate does not provide individual teacher accounts, ownership checks or full role-based access control.

POST requests require a valid session CSRF token. An authenticated submission with a missing or invalid token must return 403 without writing data. See [Security](security.md).

## 2. Quiz creation

A teacher supplies a nonblank title and one to five questions. The form processes five numbered slots. A quiz may combine both question types.

| Type | Required fields |
| --- | --- |
| Multiple choice | Question text, four nonblank choices distinct ignoring case, and one correct letter A–D |
| Written response | Question text, a reference answer and at least one nonblank comma-separated grading term |

Reject incomplete questions, unsupported types and empty quizzes. Trim grading terms, ignore empty entries and remove duplicates after lowercasing.

## 3. Submission and validation

Students select a created quiz, enter a nonblank name and answer every question. Accept only A–D for multiple choice and nonblank text for written answers. Reject invalid submissions before recording an attempt.

| Field | Maximum characters |
| --- | ---: |
| Quiz title | 120 |
| Student name | 100 |
| Question | 1,000 |
| Each option | 300 |
| Reference answer or written response | 5,000 |
| Keywords field | 500 |

Reject repeated form fields. The request size limit is 1 MiB (413 when exceeded). Invalid form entries normally return 400; a missing quiz or report returns 404 for an otherwise authorised request.

## 4. Automatic grading

Award one mark per correct answer and zero otherwise. Compare an MCQ selection with the stored correct letter. For written responses, lowercase the answer and count matching terms using escaped regular expressions with word boundaries. Award one mark when at least 60% match. Repeating a term does not increase its weight.

For example, three of five terms earn one mark; two earn zero. The reference answer supports teacher review but is not compared semantically. A factually incorrect response can pass by including enough terms, and a correct paraphrase can fail.

## 5. Results and teacher review

After a valid created-quiz submission, save the attempt and its per-question answers, then show the student the score and total. Store the quiz link, student name, answer summary, score, submission time and individual correctness flags. Repeat submissions can create separate attempts.

Teachers can review newest-first results and open individual reports. Display submission times in IST. Results use recorded answer counts for percentages when available; the dashboard uses current question counts. These can diverge for inconsistent historical records.

The dashboard shows quiz and attempt totals and overall and per-quiz average, highest and lowest percentages. The legacy two-question sample displays a score without recording an attempt; exclude it from reporting checks.

## 6. Acceptance checks and storage limits

| Check | Expected outcome |
| --- | --- |
| Open results without credentials | Access denied with 401 |
| Submit an authenticated creation form without a CSRF token | 403; no quiz created |
| Submit duplicate MCQ choices or blank grading terms with valid access and token | 400; no quiz created |
| Leave one created-quiz answer blank with a valid token | 400; no attempt recorded |
| Submit one correct MCQ and match three of five written terms | 2/2 displayed; one attempt and two answer records saved |
| Open that attempt as a teacher | Both answers and their grading outcomes are available |

SQLite retains responses for review while the database file remains available. The current hosted demonstration uses ephemeral storage; records may disappear after a restart or redeployment. Do not rely on it for permanent assessment records.

See [Deployment](deployment.md), [Test cases](test-cases.md) and [Limitations and future enhancements](limitations-and-future-enhancements.md).

## Feature extension — Bulk import and question allocation

The [feature requirements and acceptance criteria](bulk-import-allocation.md#1-business-change-and-requirements) extend this original scope with bulk import and per-student allocation.
