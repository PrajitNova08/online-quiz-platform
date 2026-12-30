# lessyouknow — Limitations and future enhancements

Version 1.0 · 24 December 2026 · Draft for review
Scope: internship demonstration. Use fictional records only. Keep SQLite for the demo; do not rely on hosted records for official grades.

## 1. Evidence and decision

This review compares `app/project.py`, `app/security.py` and `app/__init__.py` with [requirements](requirements.md), [architecture](architecture.md) and [deployment](deployment.md). It distinguishes code inspection from previously reported tests. No new execution or deployed revision check was performed.

The main barrier to real classroom use is record durability and accountability. A successful submission confirms neither that the student is who they claim to be nor that the result will survive a hosting restart.

## 2. Implemented behaviour and verification limits

| Area | What works | Evidence boundary |
|---|---|---|
| Created quizzes | One to five question slots; four distinct MCQ choices or a written answer. Each correct response earns one mark. | Creation reads slots 1–5. Extra slots are not processed. |
| Submission | A nonblank name and answers are required. The application stores the score and individual answers before displaying the result. | A name is not a verified identity. Duplicate form fields are rejected, but a second valid request can create another attempt. |
| Reporting | Teachers can inspect answers, scores and aggregate percentages. Results display IST. | Previously reported local checks cover selected data, not every browser or historical record. |
| Access | Shared HTTP Basic credentials protect creation, dashboard, results and attempt details. POST forms require a session CSRF token. | No individual teacher ownership or student login. A valid teacher credential gives access across quizzes. |
| Validation | The application sets a 1 MiB request ceiling and field limits, including 100 characters for names and 5,000 for written answers. | Size checks do not establish answer quality or prevent repeated requests. |

The separate `/quiz` and `/submit` sample flow scores two fixed questions without saving an attempt. Use the created-quiz workflow when demonstrating teacher reports.

## 3. Grading limitations

`grade_theory` compares lowercased text with comma-separated terms using regular-expression word boundaries. Creation removes duplicate terms after lowercasing. The stored expected answer supports review; the scoring function does not compare its meaning with the response.

For five terms, three matches earn the full mark and two earn zero. A correct paraphrase can miss the threshold, while a sentence denying a claim can still contain all the required terms. Punctuation and spacing can affect phrase matches. No partial credit is awarded. Teachers should review disputed answers rather than treating a keyword score as proof of understanding.

## 4. Operational risks and proposed checks

Priorities below are recommendations, not approved release commitments.

| ID | Limitation and consequence | Proposed action and evidence of completion |
|---|---|---|
| L01 | Hosted SQLite storage is ephemeral. Records reportedly disappeared after a service interruption; the precise cause is unknown. | Keep demo data disposable. Before real use, verify persistent storage across restart and redeploy, then restore a backup into a separate instance and compare attempts and answers. A local backup is not a hosted backup. |
| L02 | A shared teacher password cannot identify individual reviewers. Basic authentication requires HTTPS outside local testing. | Configure a stable secret and teacher password outside source control. Check anonymous denial and authorized access. For multiple teachers, test that one cannot view another’s reports. |
| L03 | A repeated submission can inflate attempt counts. | Define retake rules. Replay the same submission identifier twice and confirm only one record is saved while a permitted retake still works. |
| L04 | The connection helper does not explicitly enable foreign key enforcement. A clean diagnostic scan only describes existing rows. | Enable enforcement per connection after checking legacy records. Test orphan rejection and rollback after an interrupted answer insert in a disposable database. |
| L05 | Results and quiz summaries fetch all rows. Larger histories can increase query time, response size and browser work. | Add stable pagination, verify no missing or repeated IDs across pages and measure query time and payload size. |
| L06 | Selected browser checks do not establish accessibility compliance. | Test keyboard navigation, focus after errors, labels, screen-reader announcements, contrast and zoom across the full workflow. Record browser versions and unresolved issues. |
| L07 | Names and written answers are retained without a retention schedule evident in the reviewed routes. | Establish access, retention and deletion rules before collecting real data. Verify removal of associated answers and define backup expiry. |

## 5. Performance boundary

The [performance report](performance-testing.md) records one local burst each at 10, 25 and 50 participants. All 85 submissions and 170 answer rows were verified. At 50 participants, submission P95 was 1.197 seconds. Fifty is the highest tested burst, not a maximum or a sustained capacity estimate.

The separate volume exercise used 1,000 stored attempts and 5,000 answers, not 1,000 simultaneous users. Dashboard and results P95 were 34.1 ms and 43.7 ms respectively. The creation page measurement was a GET, not a save operation.

These results predate the security changes. They do not benchmark `aac7493` or Render. Before rerunning locally, inspect the scripts for isolated database paths, teacher credentials on protected reads and a separate session and matching form token for each simulated student. Preserve authentication and CSRF checks. Verify response content and stored records so fast error pages cannot count as successful work.

## 6. Technical debt and documentation corrections

- **Schema:** `quizzes` duplicates first-question fields while `questions` holds the complete set. Replace startup schema alterations with versioned migrations before removing legacy fields. Compare historical scores and question counts before and after migration.
- **Reporting:** Results use stored answer counts; dashboard percentages use current quiz question counts. Before adding quiz editing, freeze the original assessment version or denominator and test that old percentages do not change.
- **Deployment guide:** The checklist still says “not yet verified.” Separate the reported hosted demonstration from unverified persistence. Add environment-variable names, never their values, and distinguish local from hosted backups.
- **Requirements and architecture:** Replace the blanket statement that permissions are unenforced with the four protected endpoints and remaining ownership gaps. Document the request hooks and distinguish writable storage from durable storage.

## 7. Proposed roadmap

| Horizon | Work | Exit check |
|---|---|---|
| Short term: demo closure | Reconcile the guides, inspect the benchmark clients, retest secured workflows and label sample quizzes. | A reviewer can reproduce the demo with fictional records and distinguish historical evidence from new results. |
| Medium term: classroom pilot | Verify durability and recovery, introduce individual accounts and ownership, define retakes, paginate results and review accessibility. | Demonstrate restore, cross-account denial, safe retries and stable reports on a representative dataset. |
| Long term: scale and assessment research | Profile sustained mixed workloads. Evaluate PostgreSQL only if durability, write contention or hosting requirements justify migration. Explore assisted grading separately. | Compare measured performance, operational cost and recovery against the SQLite baseline before choosing a database. |

## 8. Optional semantic grading study

Semantic grading is not implemented. Start with fictional or appropriately de-identified responses independently scored by teachers. Include paraphrases, negation, keyword stuffing and borderline answers. Compare the keyword rule and candidate model against the same held-out rubric, reporting false awards and false rejections separately. Agree on thresholds before evaluation. Keep disputed decisions with a teacher and record overrides. Do not send identifiable submissions to an external provider without an approved privacy process.

## 9. Release decision

Use the current build for a supervised demonstration with fictional data. Institutional use should wait for verified recovery, individual access controls, privacy review, grading oversight and representative secured-build tests. These are proposed readiness conditions, not a claim of formal approval.
