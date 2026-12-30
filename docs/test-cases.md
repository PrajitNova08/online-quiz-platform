# lessyouknow — Test Case Documentation

## 1. Document Control

| Field | Details |
|---|---|
| Document ID | EVALORA-TCD-001 |
| Project Name | lessyouknow — Online Quiz Platform |
| Document Type | Test Case Documentation |
| Version | 1.1 |
| Author | Prajit D. Sukumar |
| Created Date | 23 December 2026 |
| Status | Draft — Pending Review |
| Testing Framework | Python unittest |
| Backend Framework | Flask |
| Database | SQLite |
| Original baseline | d94bab6 |
| Review reference | aac7493 (24 December 2026); evidence spans multiple builds |

## 2. Purpose

This document defines the test cases, expected outcomes,
execution results and validation requirements for the
lessyouknow Online Quiz Platform.

## 3. Testing Objectives

- Verify functional correctness.
- Validate quiz creation and participation.
- Verify automated MCQ evaluation.
- Verify theoretical answer evaluation.
- Validate score calculations.
- Verify response storage and retrieval.
- Validate dashboard analytics.
- Verify input validation and error handling.
- Identify defects and technical limitations.
- Assess application reliability and performance.

## 4. Test Execution Status Definitions

| Status | Description |
|---|---|
| PASS | Executed successfully with expected results |
| PARTIAL | Limited evidence or unresolved conflicting results |
| FAIL | Executed with unexpected results |
| NOT EXECUTED | Test execution is pending |
| BLOCKED | Execution prevented by a dependency or issue |
| NOT APPLICABLE | Outside the applicable testing scope |

## 5. Testing Environment

| Component | Specification |
|---|---|
| Operating System | Windows 11 Home Single Language |
| Python | 3.11.9 |
| Flask | 3.1.3 |
| SQLite | 3.45.1 |
| IDE | Visual Studio Code |
| Testing Framework | unittest |
| Version Control | Git |
| CI Platform | GitHub Actions |
| Deployment Platform | Render |
| Processor | Intel Core i3-1005G1 |
| RAM | 8 GB |

## 6. Testing Methodology

The testing approach includes:

- Automated functional testing
- Integration testing
- Manual interface testing
- Positive testing
- Negative testing
- Boundary value testing
- Database integrity testing
- Regression testing
- Performance testing
- Concurrent user testing

Only tests supported by actual execution evidence
will be recorded as PASS or FAIL.

Unexecuted tests will remain marked as NOT EXECUTED.

---

## 7. Automated Test Cases

### 7.1 Test Execution Command

```powershell
python -m unittest discover -s app/tests -v
```

### 7.2 Test Case Inventory

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| TC-001 | Load homepage | Homepage loads successfully | PASS |
| TC-002 | Create valid quiz | Quiz is created successfully | PASS |
| TC-003 | Submit valid MCQ quiz | Correct score is calculated and recorded | PASS |
| TC-004 | Submit correct theoretical answer | Answer meets keyword threshold | PASS |
| TC-005 | Load dashboard | Dashboard loads successfully | PASS |
| TC-006 | Load quiz library | Quiz library loads successfully | PASS |
| TC-007 | Load results page | Results page loads successfully | PASS |
| TC-008 | Submit empty quiz title | Request is rejected | PASS |
| TC-009 | Create quiz without questions | Request is rejected | PASS |
| TC-010 | Enter duplicate MCQ options | Request is rejected | PASS |
| TC-011 | Submit missing MCQ option | Request is rejected | PASS |
| TC-012 | Submit theory question without keywords | Request is rejected | PASS |
| TC-013 | Submit empty student name | Request is rejected | PASS |
| TC-014 | Submit whitespace-only student name | Request is rejected | PASS |
| TC-015 | Access invalid quiz ID | HTTP 404 is returned | PASS |
| TC-016 | Access invalid attempt ID | HTTP 404 is returned | PASS |
| TC-017 | Enter quiz title exceeding 120 characters | Request is rejected | PASS |
| TC-018 | Submit incorrect theoretical answer | Answer fails keyword threshold | PASS |
| TC-019 | Access unknown URL | HTTP 404 is returned | PASS |

### 7.3 Original automated run (19 tests)

| Metric | Result |
|---|---|
| Total Automated Tests | 19 |
| Tests Executed | 19 |
| Tests Passed | 19 |
| Tests Failed | 0 |
| Execution Errors | 0 |
| Pass Percentage | 100% |
| Execution Duration | 1.011 seconds |
| Execution Environment | Local Development |
| Execution Result | SUCCESS |

### 7.4 Test Implementation

| Component | Details |
|---|---|
| Test File | app/tests/test_app.py |
| Test Class | OnlineQuizPlatformTests |
| Test Framework | Python unittest |
| HTTP Testing | Flask Test Client |
| Test Database | Temporary SQLite Database |
| Database Isolation | Temporary Directory and Database Path Patching |

### 7.5 Execution Limitations

- Results are based on the previously recorded local test run.
- A 100% test pass rate does not imply 100% code coverage.
- Production performance has not been established.
- Concurrent user capacity has not been established.
- Comprehensive security testing remains pending.
- Browser results are scoped to the devices tested; see section 15.
- Application initialization occurs before test database
  patching and may access the default local database.

---

## 8. Additional Functional Test Cases

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| TC-020 | Create quiz with one question | Quiz saved successfully | PASS |
| TC-021 | Create quiz with five questions | All five questions saved | PASS |
| TC-022 | Submit six question slots directly | Sixth question is not stored | PASS |
| TC-023 | Create mixed-question quiz | Both question types saved | PASS |
| TC-024 | Submit all correct answers | Full marks awarded | PASS |
| TC-025 | Submit all incorrect answers | Zero marks awarded | PASS |
| TC-026 | Submit partially correct quiz | Correct total calculated | PASS |
| TC-027 | Submit unanswered question | Submission rejected | PASS |
| TC-028 | Verify stored student responses | Responses match submitted answers | PASS |
| TC-029 | Verify individual report | Correct evaluation details displayed | PASS |
| TC-030 | Verify dashboard quiz count | Matches database records | PASS |
| TC-031 | Verify dashboard attempt count | Matches database records | PASS |
| TC-032 | Verify average percentage | Correct average displayed | PASS |
| TC-033 | Verify highest percentage | Correct maximum displayed | PASS |
| TC-034 | Verify lowest percentage | Correct minimum displayed | PASS |
| TC-035 | Verify submission timestamp | Correct IST displayed | PASS |
| TC-036 | Enable dark mode | Dark theme applied | PASS |
| TC-037 | Enable light mode | Light theme applied | PASS |
| TC-038 | Reload after theme selection | Theme preference retained when storage is available | PASS |
| TC-039 | Open empty quiz library | Empty state displayed | PASS |
| TC-040 | Open empty dashboard | No application crash | PASS |

## 9. Boundary Value Test Cases

| Test ID | Input Condition | Expected Result | Status |
|---|---|---|---|
| TC-041 | Quiz title with 120 characters | Accepted | PASS |
| TC-042 | Quiz title with 121 characters | Rejected | PASS |
| TC-043 | Student name with 100 characters | Accepted | PASS |
| TC-044 | Student name with 101 characters | Rejected | PASS |
| TC-045 | Question with 1000 characters | Accepted | PASS |
| TC-046 | Question with 1001 characters | Rejected | PASS |
| TC-047 | MCQ option with 300 characters | Accepted | PASS |
| TC-048 | MCQ option with 301 characters | Rejected | PASS |
| TC-049 | Expected answer with 5000 characters | Accepted | PASS |
| TC-050 | Expected answer with 5001 characters | Rejected | PASS |
| TC-051 | Keywords with 500 characters | Accepted | PASS |
| TC-052 | Keywords with 501 characters | Rejected | PASS |
| TC-053 | Student theory answer with 5000 characters | Accepted | PASS |
| TC-054 | Student theory answer with 5001 characters | Rejected | PASS |
| TC-055 | Request larger than 1 MiB with form data | HTTP 413 returned | PASS |

## 10. Theoretical Evaluation Test Cases

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| TC-056 | Match 5 of 5 keywords | One mark | PASS |
| TC-057 | Match 4 of 5 keywords | One mark | PASS |
| TC-058 | Match 3 of 5 keywords | One mark | PASS |
| TC-059 | Match 2 of 5 keywords | Zero marks | PASS |
| TC-060 | Match 1 of 5 keywords | Zero marks | PASS |
| TC-061 | Match no keywords in non-empty answer | Zero marks | PASS |
| TC-062 | Match keywords using uppercase letters | Case-insensitive matching | PASS |
| TC-063 | Repeat the same keyword multiple times | Keyword counted once | PASS |
| TC-064 | Match keyword inside a larger word | No whole-word match | PASS |
| TC-065 | Enter duplicate keywords during quiz creation | Duplicate keywords removed | PASS |
| TC-066 | Submit empty theoretical answer | Submission rejected | PASS |
| TC-067 | Submit whitespace-only theoretical answer | Submission rejected | PASS |
| TC-068 | Match a multi-word keyword exactly | Keyword recognized | PASS |
| TC-069 | Submit synonymous words without required keywords | Zero marks | PASS |
| TC-070 | Match exactly 60 percent of keywords | One mark | PASS |

### 10.1 Execution Notes

- TC-042 references the existing automated test TC-017.
- TC-058 and TC-070 cover the same threshold boundary.
- TC-022 documents current implementation behaviour;
  explicit rejection of excess questions remains a requirement gap.
- NOT EXECUTED indicates that formal execution evidence
  has not yet been recorded for the specified scenario.
- Valid boundary tests assume all other fields are valid.

---

## 11. Security Test Cases

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| TC-071 | SQL injection input | Database remains unaffected by injected commands | PASS |
| TC-072 | Cross-site scripting input | Scripts are not executed | PASS |
| TC-073 | Duplicate POST fields | Request rejected | PASS |
| TC-074 | Invalid question type | Request rejected | PASS |
| TC-075 | Invalid MCQ answer value | Request rejected | PASS |
| TC-076 | Negative quiz ID | HTTP 404 returned | PASS |
| TC-077 | Excessively large numeric ID | HTTP 404 returned | PASS |
| TC-078 | Unauthorized results access | Access restricted | PASS |
| TC-079 | Cross-site request forgery | Unauthorized request rejected | PASS |
| TC-080 | Inspect assessment page source | Correct answers are not exposed | PARTIAL |

## 12. Compatibility Test Cases

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| TC-081 | Google Chrome | All core workflows function | PARTIAL |
| TC-082 | Microsoft Edge | All core workflows function | PASS |
| TC-083 | Mozilla Firefox | All core workflows function | PASS |
| TC-084 | Apple Safari | All core workflows function | PASS |
| TC-085 | Android mobile browser | Responsive layout and usable forms | PASS |
| TC-086 | iOS mobile browser | Responsive layout and usable forms | PASS |
| TC-087 | Tablet screen | Content aligned correctly | PASS |
| TC-088 | Desktop screen | Content aligned correctly | PASS |
| TC-089 | Browser zoom at 200 percent | Core functionality remains accessible | PASS |
| TC-090 | Keyboard-only navigation | Interactive elements remain accessible | PASS |

## 13. Performance and Load Test Cases

| Test ID | Test Scenario | Proposed Expected Result | Status |
|---|---|---|---|
| TC-091 | Single-user homepage request | Successful response | PASS (Local) |
| TC-092 | 10 concurrent participants | At least 99% successful submissions | PASS (Local) |
| TC-093 | 25 concurrent participants | At least 99% successful submissions | PASS (Local) |
| TC-094 | 50 concurrent participants | At least 99% successful submissions | PASS (Local) |
| TC-095 | Simultaneous quiz submissions | No lost or corrupted accepted responses | PASS (Local) |
| TC-096 | Dashboard with 1000 attempts | Correct analytics displayed | PASS (Local) |
| TC-097 | Results page with 1000 attempts | Records displayed correctly | PASS (Local) |
| TC-098 | Quiz submission response time | P95 within 2 seconds | PASS (Local) |
| TC-099 | Warm page response time | P95 within 3 seconds | PASS (Local) |
| TC-100 | Database integrity after load | No integrity violations | PASS (Local) |

## 14. Test Case Summary

### 14.1 Test Case Distribution

| Category | Total Test Case Entries |
|---|---:|
| Automated Testing | 19 |
| Additional Functional Testing | 21 |
| Boundary Value Testing | 15 |
| Theoretical Evaluation Testing | 15 |
| Security Testing | 10 |
| Compatibility Testing | 10 |
| Performance and Load Testing | 10 |
| **Total** | **100** |

### 14.2 Test Execution Summary

| Metric | Result |
|---|---:|
| Total Documented Test Cases | 100 |
| PASS (including 10 historical local performance cases) | 98 |
| PARTIAL | 2 |
| FAIL (current case classifications) | 0 |
| NOT EXECUTED | 0 |

These provisional classifications combine developer reports and earlier runs, not a rerun on one build. The latest local unit suite passed 22/22, including three security and student-flow checks. These are not three additional inventory entries.

### 14.3 Performance Testing Summary

| Metric | Result |
|---|---|
| Maximum Concurrent Users Tested | 50 |
| Concurrent Submission Requests | 85 |
| Successful Submission Requests | 85 |
| Submission Success Rate | 100% |
| Warm Page Requests Measured | 150 |
| Successful Warm Page Requests | 150 |
| Student Records Verified | 1,000 |
| Answer Records Generated | 5,000 |
| Missing Student Records | 0 |
| Accuracy Validation Errors | 0 |
| Performance Test Cases Passed | 10/10 |
| Testing Environment | Local |

### 14.4 Supporting Evidence

- [Performance Testing Report](performance-testing.md)
- [Automated Unit Tests](../app/tests/test_app.py)
- [Concurrent Load Testing](../performance/load_test.py)
- [Volume Testing](../performance/volume_test.py)
- [Data Accuracy Testing](../performance/accuracy_test.py)

- [Extended security retest](../performance/security_retest.py)

## 15. Evidence and limitations

| Cases | Observations and scope |
|---|---|
| TC-020–080 except TC-042 | Extended run reported 53 passes, 4 partial and 13 manual cases across the wider validation set. Individual statuses incorporate developer follow-up. Confirm against the original JSON before approval. |
| TC-029, 035–038 | Manual checks confirmed report details, IST timestamps, both themes and reload persistence. |
| TC-072 | The stored script title appeared as text; no script ran in the tested flow. |
| TC-078–079 | Anonymous results access and a forged submission initially succeeded. Both checks passed after teacher authentication and CSRF protection were added. |
| TC-080 | The inspected theory page did not reveal the expected answer. MCQ source still needs verification. |
| TC-081 | Local Chrome checks passed, but the live desktop login prompt disappeared. Retest teacher access in a fresh Chrome session. |
| TC-082–090 | Manual checks covered Edge, Firefox, iPhone Safari, Android Chrome, tablet, desktop, zoom and keyboard use. Safari evidence is iOS only. |
| TC-091–100 | Local, before security changes. Submission P95 was 0.243, 0.591 and 1.197 seconds at 10, 25 and 50 participants. The 1,000-attempt dataset was not a concurrency test. |

### Deployment incidents outside the inventory

The live service returned HTTP 502 and 429 before becoming accessible again. Previously visible quizzes and submissions were then missing. The cause and recoverability are unconfirmed. SQLite on temporary hosting storage cannot guarantee retention. Local integrity checks do not establish live durability. Use sample data only for demonstrations.

## 16. Review and Approval

| Activity | Responsible Party | Status |
|---|---|---|
| Test Case Preparation | Prajit D. Sukumar | Draft Completed |
| Automated Test Execution | Prajit D. Sukumar | 22 Tests Passed |
| Additional Test Execution | Project Developer | Reported; evidence review pending |
| Performance Validation | Project Developer | Completed (Local) |
| Data Accuracy Validation | Project Developer | Completed (Local) |
| TC-080 and TC-081 follow-up | Project Developer | Pending |
| Technical Review | Assigned Reviewer | Pending |
| Final Approval | Authorized Reviewer | Pending |

---

**End of Test Case Documentation**

## Feature extension — Bulk import and question allocation

The [feature test matrix](bulk-import-allocation.md#5-validation-and-traceability) adds 17 automated cases to the previous baseline. The original 100 entries are preserved; no historical test results are overwritten.
