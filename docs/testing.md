# lessyouknow testing guide and evidence summary

Version 1.1 | 24 December 2026 | Application reference: `aac7493`

This guide combines the original report with subsequent project-reported results. No tests were run for this revision. Results from different suites overlap; do not add their counts.

## 1. Local regression tests

Use Python 3.11 in a disposable checkout with fictional data. From the repository root, run:

```powershell
git rev-parse --short HEAD
python -m pip install -r requirements.txt
python -m unittest discover -s app/tests -v
```

Record the commit, test count, duration and final status. Investigate failures, errors or unexpected skips; zero discovered tests is not a pass.

| Evidence | Outcome |
| --- | --- |
| 22 December local run | 19 passed, 0 failed in 1.341 seconds |
| Later local run after security changes | 22 passed, 0 failed in 1.758 seconds |
| GitHub Actions | Green reported for `51837ca` and subsequently for PR #2. Neither verifies the next pull request. |

The original suite covered home, dashboard, quiz list and results; empty or oversized titles, missing questions, duplicate or missing options, missing keywords and blank or whitespace-only names; creation, submission and correct or incorrect written answers; invalid quiz and attempt IDs and unknown URLs.

## 2. Functional acceptance

Use [the case register](test-cases.md) for the 100 individual cases and [the traceability matrix](RTM.md) for requirement links. The provisional split is 88 passes, 10 historical local performance passes and two partial cases. This is not a fresh 100-case run.

Repeat this mixed-quiz check on the release candidate:

1. As teacher, create a quiz with one four-choice question and one written question. Set the written keywords to `red, blue, green, yellow, orange`.
2. In a separate student session, select the wrong choice and submit `red blue green`. Expect 1/2: three of five keywords meet the 60% threshold.
3. As teacher, check the new attempt, both responses, correctness flags and 50% result. Confirm the quiz attempt count increased by one.
4. Repeat with the same wrong choice and only `red blue`. Expect 0/2. This checks keyword scoring, not semantic correctness.

## 3. Security regression

Run `python performance/security_retest.py` from the repository root in an isolated local environment. The harness uses a temporary copy and test credentials. Keep generated evidence free of credentials and student data.

The reported run classified 53 checks as passed, 4 as partial, 13 as manual and 0 as failed. Manual and partial checks are not passes. These are harness classifications, not the final case register.

Verify unauthenticated teacher pages return 401. With valid teacher credentials but a missing CSRF token, expect a rejected creation POST (403) and no new quiz. This tests token enforcement, not independent origin filtering. Confirm valid student forms still submit. See [security notes](security.md).

## 4. Performance and analytics

The following measurements are from 23 December, before authentication and CSRF changes. They do not establish performance for `aac7493` or Render.

| Local exercise | Reported result |
| --- | --- |
| Load | 85 successful submissions across bursts of 10, 25 and 50. P95 latency: 0.243, 0.591 and 1.197 seconds respectively. |
| Volume | 1,000 stored attempts and 5,000 answer rows; 150 measured page requests succeeded. Stored attempts are not concurrent users. |
| Accuracy | Seeded dashboard: 1 quiz, 1,000 attempts, 50% average, 100% highest and 0% lowest. Results contained 1,000 unique entries. |

Before rerunning `load_test.py`, `volume_test.py` or `accuracy_test.py` in `performance/`, check teacher authentication, session cookies and CSRF handling. Use an isolated database, verify response content and stored rows, and record failures separately from latency. Do not load-test the public demo. See [performance evidence](performance-testing.md).

## 5. Browser, device and accessibility checks

Reported observations include Edge InPrivate report access with teacher credentials, Android Chrome submission in mobile testing, tablet theme checks, iPhone Safari workflows and local Firefox creation and dashboard checks. Keyboard navigation and 200% zoom were also reported. Exact versions and viewport sizes were not recorded consistently. These checks do not establish accessibility conformance or desktop Safari support.

| Open check | Evidence needed |
| --- | --- |
| TC-080 | Inspect student-facing source for MCQ answer disclosure as well as written-answer markers. Keep partial until both are covered. |
| TC-081 | Reproduce the disappearing Chrome Incognito authentication prompt. Record browser version, HTTP status and whether valid credentials open the report. |
| Interface | Repeat search, narrow-screen layout, portrait and landscape, light and dark themes, and keyboard focus through submission. Record each outcome separately. |

## 6. Hosted demonstration and release checks

Hosted records were reported missing after service interruptions. The cause was not established. Render's ephemeral SQLite storage cannot guarantee retention. A local backup does not verify hosted recovery.

- [ ] Confirm the deployed revision and HTTPS. In a clean session, verify reports reject anonymous access; then verify authorized review.
- [ ] Use fictional records only. Do not restart a shared demo just to test persistence. If an isolated restart is authorized, compare records before and after and document any loss.
- [ ] Repeat the mixed-quiz check, local tests and security regression on the candidate. Record unresolved items rather than marking them passed.
- [ ] Check GitHub Actions for the exact pull-request commit. Record the run link and failing job, if any.

For each defect, record the case ID, commit, environment, reproduction steps, expected and actual outcomes, impact and sanitized evidence. Link the fix and retest result before closing it. See [deployment](deployment.md) and [known limitations](limitations-and-future-enhancements.md).

## Feature extension — Bulk import and question allocation

The [bulk import and allocation test report](bulk-import-allocation.md#5-validation-and-traceability) records the new suite and regression results. Historical performance evidence should not be interpreted as current-build measurements.
