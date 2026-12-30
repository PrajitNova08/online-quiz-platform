# Performance and Concurrent User Testing Report

# lessyouknow — Online Quiz Platform

**find out how much.**

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document ID | EVALORA-PTR-001 |
| Document Name | Performance and Concurrent User Testing Report |
| Project Name | lessyouknow — Online Quiz Platform |
| Version | 1.1 |
| Revision Date | 24 December 2026 |
| Current application reference | `aac7493` — not benchmarked |
| Measured build | Before teacher authentication and CSRF protection; exact commit not recorded in this report |
| Author | Prajit D. Sukumar |
| Created Date | 23 December 2026 |
| Testing Date | 23 December 2026 |
| Document Status | Draft – Pending Review |
| Testing Type | Performance and Concurrent Load Testing |
| Testing Environment | Isolated Local Environment |
| Testing Approach | Automated Testing |
| Document Format | Markdown |

### 1.1 Version History

| Version | Date | Author | Description |
|---|---|---|---|
| 1.0 | 23 December 2026 | Prajit D. Sukumar | Initial performance testing report |
| 1.1 | 24 December 2026 | Editorial revision | Separate historical measurements from secured-build validation and record analytics checks |

### 1.2 Document Purpose

This document presents the performance testing methodology,
execution procedures, measured results, database integrity
verification and observations associated with lessyouknow.

The primary purpose is to evaluate application behaviour
when multiple participants submit assessments simultaneously.

### 1.3 Reference Documents

| Reference ID | Document |
|---|---|
| REF-001 | [Business Requirements Document](BRD.md) |
| REF-002 | [Product Requirements Document](PRD.md) |
| REF-003 | [Technical Requirements Document](TRD.md) |
| REF-004 | [Requirements Traceability Matrix](RTM.md) |
| REF-005 | [Test Cases](test-cases.md) |
| REF-006 | [Load Testing Script](../performance/load_test.py) |

---

## Table of Contents

1. Document Control
2. Executive Summary
3. Testing Objectives
4. Testing Scope
5. Testing Environment
6. Testing Tools and Technologies
7. Testing Methodology
8. Test Data and Configuration
9. Performance Metrics
10. Acceptance Criteria
11. Test Execution
12. Performance Testing Results
13. Database Integrity Verification
14. Comparative Performance Analysis
15. Requirements Traceability
16. Observations and Findings
17. Risks and Limitations
18. Recommendations
19. Future Performance Testing
20. Conclusion
21. Review and Approval

Appendices: A. Volume and warm pages · B. Analytics accuracy · C. Secured-build retest

---

## 2. Executive Summary

**Historical local results only.** All performance PASS entries, including TC-091 through TC-100, refer to the 23 December runs. No performance measurements are available here for `aac7493`.

The two runs recorded 235 successful requests: 85 submissions and 150 sequential page reads. At 50 simultaneous submissions, P95 was 1.197 seconds. With 1,000 stored attempts, the slowest page by P95 was Results at 43.7 ms. These workloads measure different operations and should not share a latency target.

Performance testing was conducted to evaluate the ability
of lessyouknow to process concurrent assessment submissions
while maintaining scoring accuracy and database integrity.

Three concurrent submission scenarios were executed using
10, 25 and 50 simulated participants.

A total of 85 assessment submissions were processed during
the completed test run.

### 2.1 Key Results

| Performance Indicator | Observed Result |
|---|---|
| Maximum Tested Concurrent Users | 50 |
| Total Submissions | 85 |
| Successful Submissions | 85 |
| Failed Submissions | 0 |
| Overall HTTP Success Rate | 100% |
| Verified Database Submissions | 85 |
| Missing Submissions | 0 |
| Duplicate Attempts Detected | 0 |
| Incorrect Scores Detected | 0 |
| Foreign Key Violations | 0 |
| Highest Observed P95 Response Time | 1.197 seconds |
| Highest Observed Response Time | 1.313 seconds |
| Database Integrity | PASS |
| Overall Tested Scenario Status | PASS |

### 2.2 Summary Assessment

The application satisfied the proposed acceptance criteria
for all three executed concurrent submission scenarios.

The results demonstrate successful processing of up to
50 simultaneous assessment submissions under the tested
local environment and workload.

These results do not establish the maximum application
capacity, sustained-load reliability or production hosting
capacity.

All simulated participants submitted identical correct
answers to a two-question assessment containing one MCQ
and one theoretical question.

---

## 3. Testing Objectives

The primary objective of performance testing is to evaluate
the responsiveness, reliability and data integrity of
lessyouknow under concurrent assessment submissions.

### 3.1 Primary Testing Objectives

| Objective ID | Objective |
|---|---|
| PTO-001 | Evaluate concurrent submission handling |
| PTO-002 | Measure application response times |
| PTO-003 | Measure HTTP request success rates |
| PTO-004 | Evaluate submission throughput |
| PTO-005 | Verify database record completeness |
| PTO-006 | Verify automated scoring accuracy for test inputs |
| PTO-007 | Identify missing submissions |
| PTO-008 | Identify duplicate assessment attempts |
| PTO-009 | Verify database integrity |
| PTO-010 | Check foreign key violations |
| PTO-011 | Observe performance changes under increasing load |
| PTO-012 | Establish a local performance baseline |

### 3.2 Business Objectives

Performance testing supports the following business needs:

- Reliable assessment participation.
- Accurate automated evaluation.
- Consistent response recording.
- Timely assessment result delivery.
- Reduced risk of missing assessment records.
- Evidence-based scalability planning.
- Improved confidence in application reliability.

### 3.3 Technical Objectives

- Evaluate Flask request handling under concurrent load.
- Evaluate SQLite concurrent write behaviour.
- Measure end-to-end HTTP response duration.
- Verify assessment submission transactions.
- Validate stored MCQ and theoretical responses.
- Identify potential performance bottlenecks.
- Establish a reproducible performance testing approach.

---

## 4. Testing Scope

### 4.1 In-Scope Testing

| Scope ID | Testing Area | Execution Status |
|---|---|---|
| PTS-001 | Local server connectivity | Completed |
| PTS-002 | Homepage HTTP availability | Completed |
| PTS-003 | Database isolation | Completed |
| PTS-004 | Sample assessment creation through database setup | Completed |
| PTS-005 | 10 concurrent submissions | Completed |
| PTS-006 | 25 concurrent submissions | Completed |
| PTS-007 | 50 concurrent submissions | Completed |
| PTS-008 | HTTP response time measurement | Completed |
| PTS-009 | Submission throughput measurement | Completed |
| PTS-010 | HTTP success rate measurement | Completed |
| PTS-011 | MCQ response verification | Completed |
| PTS-012 | Theoretical response verification | Completed |
| PTS-013 | Score verification | Completed |
| PTS-014 | Missing submission detection | Completed |
| PTS-015 | Duplicate attempt detection | Completed |
| PTS-016 | SQLite integrity verification | Completed |
| PTS-017 | Foreign key consistency verification | Completed |
| PTS-018 | Temporary testing environment cleanup | Completed |

### 4.2 Out-of-Scope Testing

| Scope ID | Testing Area | Status |
|---|---|---|
| POS-001 | Production server load testing | Not Executed |
| POS-002 | Maximum concurrent capacity determination | Not Executed |
| POS-003 | Stress testing beyond 50 concurrent users | Not Executed |
| POS-004 | Long-duration endurance testing | Not Executed |
| POS-005 | Distributed load testing | Not Executed |
| POS-006 | Network latency simulation | Not Executed |
| POS-007 | CPU utilization monitoring | Not Executed |
| POS-008 | Memory utilization monitoring | Not Executed |
| POS-009 | Cloud infrastructure benchmarking | Not Executed |
| POS-010 | Production database benchmarking | Not Executed |
| POS-011 | Concurrent mixed user workflows | Not Executed |
| POS-012 | Browser rendering performance | Not Executed |
| POS-013 | Infrastructure failure recovery | Not Executed |
| POS-014 | Concurrent submissions with varied answers | Not Executed |
| POS-015 | Security penetration testing | Not Executed |

### 4.3 Additional Performance Tests Completed

| Test Case ID | Testing Area | Status |
|---|---|---|
| TC-096 | Dashboard performance with 1,000 attempts | PASS (Local) |
| TC-097 | Results page performance with 1,000 attempts | PASS (Local) |
| TC-099 | Warm page response time evaluation | PASS (Local) |

### 4.4 Testing Boundaries

Testing was conducted within an isolated local environment
using a temporary application copy and temporary SQLite
database.

The testing process was designed to prevent modification
of the original application database and avoid generating
traffic against the publicly deployed application.

The concurrent workload consisted exclusively of assessment
submission requests.

The results represent the behaviour of the application
under the specified testing conditions and must not be
interpreted as guaranteed production performance.

---

## 5. Testing Environment

Performance testing was conducted in a controlled local
environment using the existing development workstation.

### 5.1 Hardware Configuration

| Component | Specification |
|---|---|
| Processor | Intel Core i3-1005G1 |
| Base Processor Frequency | 1.20 GHz |
| Installed RAM | 8 GB |
| System Architecture | 64-bit |
| Testing Infrastructure | Local Development Workstation |
| Load Generator | Same Development Workstation |

### 5.2 Software Configuration

| Component | Version / Configuration |
|---|---|
| Operating System | Windows 11 Home Single Language |
| OS Build | 10.0.26300 |
| Python | 3.11.9 |
| Flask | 3.1.3 |
| Werkzeug | 3.1.9 |
| SQLite | 3.45.1 |
| Requests | 2.34.2 |
| pip | 24.0 |
| Visual Studio Code | 1.151.1 |
| Windows PowerShell | 5.1.26100.9818 |
| Git | 2.56.1.windows.2 |

### 5.3 Server Configuration

| Parameter | Configuration |
|---|---|
| Server Type | Werkzeug Local Testing Server |
| Server Interface | 127.0.0.1 |
| Port Allocation | Dynamic |
| Observed Test Port | 58666 |
| Protocol | HTTP |
| Request Handling | Multithreaded |
| Flask Testing Mode | Enabled |
| Database Engine | SQLite |
| Database Location | Temporary Directory |
| Production Server Access | None |

### 5.4 Database Isolation Strategy

An isolated testing environment was created to prevent
performance testing from affecting existing application
records.

The isolation process consisted of:

1. Creating a temporary directory.
2. Copying the application source directory.
3. Excluding existing database files and Python caches.
4. Importing the isolated application.
5. Initializing a temporary SQLite database.
6. Verifying the temporary database path.
7. Creating sample assessment records.
8. Executing performance testing.
9. Verifying stored assessment records.
10. Shutting down the testing server.
11. Removing the temporary testing directory.

### 5.5 Environment Verification

| Verification ID | Verification Activity | Result |
|---|---|---|
| ENV-001 | Temporary environment initialization | PASS |
| ENV-002 | Database path isolation | PASS |
| ENV-003 | Local server initialization | PASS |
| ENV-004 | Homepage HTTP connectivity | PASS |
| ENV-005 | Sample quiz initialization | PASS |
| ENV-006 | MCQ initialization | PASS |
| ENV-007 | Theoretical question initialization | PASS |
| ENV-008 | Concurrent request execution | PASS |
| ENV-009 | Database integrity verification | PASS |
| ENV-010 | Testing server shutdown | PASS |
| ENV-011 | Temporary environment cleanup | PASS |

### 5.6 Environment Limitations

The application server and load generator operated on the
same physical workstation.

Both processes shared processor, memory and operating
system resources.

The use of the local loopback interface excluded external
network latency, internet connectivity variations and
cloud infrastructure overhead.

The testing server configuration differs from the
production Gunicorn deployment.

---

## 6. Testing Tools and Technologies

### 6.1 Technology Inventory

| Tool ID | Technology | Purpose |
|---|---|---|
| PTT-001 | Python | Performance testing automation |
| PTT-002 | Flask | Application framework |
| PTT-003 | Werkzeug | Local HTTP testing server |
| PTT-004 | SQLite | Assessment data storage |
| PTT-005 | Requests | HTTP request generation |
| PTT-006 | ThreadPoolExecutor | Concurrent worker execution |
| PTT-007 | threading | Thread synchronization |
| PTT-008 | statistics | Statistical calculations |
| PTT-009 | math | Percentile calculations |
| PTT-010 | time | Response duration measurement |
| PTT-011 | tempfile | Temporary environment creation |
| PTT-012 | shutil | Application directory duplication |
| PTT-013 | pathlib | File and directory path handling |
| PTT-014 | sys | Python module import path management |
| PTT-015 | Visual Studio Code | Script development |
| PTT-016 | PowerShell | Test execution |

### 6.2 Performance Testing Script

| Attribute | Details |
|---|---|
| Script Name | load_test.py |
| Script Location | performance/load_test.py |
| Programming Language | Python |
| Testing Approach | Custom Automated Load Testing |
| Execution Method | Command Line |
| External Testing Dependency | Requests |
| Database Verification | Automated |
| Result Reporting | Terminal Output |
| Environment Cleanup | Automated |
| Additional Software Licensing Cost | None |

### 6.3 Major Testing Functions

| Function ID | Function | Responsibility |
|---|---|---|
| PTF-001 | simulate_student() | Simulate assessment submission |
| PTF-002 | run_load_test() | Execute concurrent requests and calculate performance metrics |
| PTF-003 | verify_database() | Verify stored submissions, scores and database integrity |

### 6.4 Concurrency Mechanism

The performance testing script uses Python's
ThreadPoolExecutor to create concurrent worker threads.

Each worker represents a simulated assessment participant.

A threading barrier synchronizes the workers before
submission requests are initiated.

This approach generates a burst of concurrent requests
rather than sequential assessment submissions.

### 6.5 Response Time Measurement

The testing script uses time.perf_counter() to measure
the elapsed duration of each HTTP submission request.

Measurements begin immediately before sending the request
and end after receiving the HTTP response.

The measured duration includes local HTTP communication,
application processing, automated evaluation, database
operations and response generation.

Browser rendering time is excluded.

### 6.6 Database Verification Technology

SQLite queries and built-in database diagnostic commands
were used to verify stored records.

The following verification mechanisms were applied:

- Assessment attempt record retrieval.
- Student name and quiz association verification.
- Duplicate attempt detection.
- Expected score comparison.
- Stored question response comparison.
- Correctness flag verification.
- PRAGMA integrity_check.
- PRAGMA foreign_key_check.

Database verification was performed after each concurrent
submission scenario.

---

## 7. Testing Methodology

### 7.1 Testing Approach

An automated concurrent load testing approach was adopted
to evaluate application performance under increasing
submission workloads.

The testing methodology combines HTTP request simulation,
concurrent execution, response time measurement and
database integrity verification.

### 7.2 Testing Method Classification

| Method | Application |
|---|---|
| Load Testing | Increasing concurrent submission workloads |
| Performance Testing | Response time and throughput measurement |
| Concurrency Testing | Simultaneous assessment submissions |
| Functional Verification | Stored response and score verification |
| Data Integrity Testing | Database consistency verification |
| Black-Box Testing | HTTP request and response evaluation |
| White-Box Verification | Direct database record inspection |

### 7.3 Testing Workflow

The following sequence was followed during testing:

1. Initialize the isolated testing environment.
2. Verify database isolation.
3. Start the local testing server.
4. Verify application connectivity.
5. Create a sample assessment.
6. Initialize simulated participants.
7. Synchronize concurrent worker threads.
8. Submit assessment responses.
9. Measure individual response durations.
10. Collect HTTP response statuses.
11. Calculate performance metrics.
12. Verify stored assessment attempts.
13. Verify individual question responses.
14. Check database consistency.
15. Repeat for increased concurrent workloads.
16. Shut down the testing server.
17. Remove temporary testing resources.

### 7.4 Load Progression Strategy

| Scenario ID | Concurrent Users | Workload Classification |
|---|---:|---|
| LS-001 | 10 | Initial Load |
| LS-002 | 25 | Intermediate Load |
| LS-003 | 50 | Target Load |

A three-second interval was introduced between successive
load testing scenarios.

Each scenario was executed once during the completed
measurement run.

### 7.5 Request Execution Configuration

| Parameter | Configuration |
|---|---|
| Request Method | POST |
| Endpoint | /submit-created/1 |
| Request Format | Form Data |
| Request Timeout | 30 seconds |
| Synchronization Timeout | 30 seconds |
| Automatic Redirects | Disabled |
| Expected HTTP Status | 200 |
| Requests per Participant | 1 |
| Total Submission Requests | 85 |

### 7.6 Testing Assumptions

| ID | Assumption |
|---|---|
| PTA-001 | Each worker represents one simulated participant |
| PTA-002 | Each participant submits one assessment |
| PTA-003 | All participants use the same assessment |
| PTA-004 | All submitted answers are valid |
| PTA-005 | Each participant has a distinct test name |
| PTA-006 | HTTP 200 represents HTTP-level success |
| PTA-007 | Database verification independently checks stored outcomes |
| PTA-008 | Local testing does not establish production capacity |

---

## 8. Test Data and Configuration

### 8.1 Sample Assessment Configuration

| Attribute | Value |
|---|---|
| Assessment Title | Performance Test Quiz |
| Quiz ID | 1 |
| Total Questions | 2 |
| Multiple Choice Questions | 1 |
| Theoretical Questions | 1 |
| Maximum Score | 2 |
| Expected Score | 2 |
| Expected Percentage | 100% |

### 8.2 Multiple Choice Question

| Attribute | Value |
|---|---|
| Question ID | 1 |
| Question Type | MCQ |
| Question | What is 2 + 2? |
| Option A | 4 |
| Option B | 5 |
| Option C | 6 |
| Option D | 7 |
| Correct Answer | A |
| Submitted Answer | A |
| Expected Correctness Flag | 1 |
| Expected Marks | 1 |

### 8.3 Theoretical Question

| Attribute | Value |
|---|---|
| Question ID | 2 |
| Question Type | Theory |
| Question | What is Python? |
| Expected Answer | Python is an interpreted programming language. |
| Submitted Answer | Python is an interpreted programming language. |
| Required Keywords | python, interpreted, programming language |
| Keyword Count | 3 |
| Expected Keyword Matches | 3 |
| Minimum Matching Threshold | 60% |
| Expected Matching Percentage | 100% |
| Expected Correctness Flag | 1 |
| Expected Marks | 1 |

### 8.4 Simulated Participant Configuration

Each simulated participant was assigned a unique name
using the following naming convention:

    TestStudent_<ConcurrentUserCount>_<ParticipantNumber>

Examples:

    TestStudent_10_1
    TestStudent_25_15
    TestStudent_50_50

This naming convention enables identification of individual
participants and their associated testing scenarios.

### 8.5 Expected Database Records

| Scenario | Attempt Records | Answer Records |
|---|---:|---:|
| 10 Users | 10 | 20 |
| 25 Users | 25 | 50 |
| 50 Users | 50 | 100 |
| Total | 85 | 170 |

### 8.6 Test Data Privacy

All participant identities used during testing were
artificially generated.

No real student identities, personal information or
production assessment records were required.

---

## 9. Performance Metrics

### 9.1 Performance Metric Definitions

| Metric ID | Metric | Description |
|---|---|---|
| PM-001 | Concurrent Users | Number of synchronized simulated participants |
| PM-002 | Total Requests | Number of submission requests attempted |
| PM-003 | Successful Requests | Requests returning HTTP 200 |
| PM-004 | Failed Requests | Requests not meeting HTTP success criteria |
| PM-005 | Success Rate | Percentage of successful requests |
| PM-006 | Failure Rate | Percentage of unsuccessful requests |
| PM-007 | Minimum Response Time | Fastest successful response |
| PM-008 | Maximum Response Time | Slowest successful response |
| PM-009 | Average Response Time | Arithmetic mean of successful response durations |
| PM-010 | Median Response Time | Middle successful response duration |
| PM-011 | P95 Response Time | Nearest-rank 95th percentile response duration |
| PM-012 | Throughput | Successful requests processed per second |
| PM-013 | Total Duration | Overall scenario execution duration |
| PM-014 | Verified Submissions | Attempts satisfying database verification |
| PM-015 | Record Errors | Participants failing database verification |
| PM-016 | Database Integrity | SQLite structural consistency result |
| PM-017 | Foreign Key Violations | Detected referential integrity violations |

### 9.2 Success Rate

    Success Rate =
    (Successful Requests / Total Requests) × 100

Example:

    (50 / 50) × 100 = 100%

### 9.3 Failure Rate

    Failure Rate =
    (Failed Requests / Total Requests) × 100

Example:

    (0 / 50) × 100 = 0%

### 9.4 Average Response Time

    Average Response Time =
    Sum of Successful Response Durations /
    Number of Successful Requests

### 9.5 Median Response Time

Response durations are arranged in ascending order.

For an odd number of observations, the middle value
is selected.

For an even number of observations, the arithmetic
mean of the two middle values is calculated.

### 9.6 P95 Response Time

The 95th percentile represents the response duration
at or below which at least 95% of the measured successful
requests were completed.

The nearest-rank method was used.

    Rank = Ceiling(0.95 × N)

Where N represents the number of successful requests.

Example for 50 successful requests:

    Rank = Ceiling(0.95 × 50)
    Rank = 48

The 48th value in the ascending response time sequence
represents the P95 response time.

### 9.7 Throughput

    Throughput =
    Successful Requests / Total Scenario Duration

Throughput is expressed in requests per second.

The measured scenario duration includes worker creation,
thread synchronization and request execution overhead.

### 9.8 Database Verification Rate

    Database Verification Rate =
    (Verified Submissions / Expected Submissions) × 100

Example:

    (85 / 85) × 100 = 100%

### 9.9 Measurement Limitations

- Response time statistics include successful requests only.
- HTTP success does not independently confirm result accuracy.
- Database verification confirms the expected stored outcomes.
- A single execution per scenario limits statistical confidence.
- Identical answer payloads limit detection of response swaps.
- Browser rendering and external network latency are excluded.

---

## 10. Acceptance Criteria

### 10.1 Performance Acceptance Criteria

The following proposed acceptance criteria were used
to evaluate the observed testing results.

| Criteria ID | Acceptance Criterion | Target |
|---|---|---|
| PAC-001 | Concurrent submission handling | 50 participants |
| PAC-002 | HTTP request success rate | At least 99% |
| PAC-003 | HTTP request failure rate | At most 1% |
| PAC-004 | P95 submission response time | At most 2 seconds |
| PAC-005 | Missing expected submissions | 0 |
| PAC-006 | Duplicate attempts per test participant | 0 |
| PAC-007 | Incorrect stored scores | 0 |
| PAC-008 | Incorrect stored question responses | 0 |
| PAC-009 | Database verification rate | 100% |
| PAC-010 | SQLite integrity result | OK |
| PAC-011 | Foreign key violations | 0 |
| PAC-012 | Temporary environment cleanup | Successful |

### 10.2 Acceptance Status Classification

| Status | Definition |
|---|---|
| PASS | Observed results satisfy the acceptance criterion |
| FAIL | Observed results do not satisfy the acceptance criterion |
| PARTIAL | Only part of the criterion has been verified |
| PENDING | Required testing has not been completed |
| BLOCKED | Testing cannot proceed due to an unresolved dependency |
| NOT APPLICABLE | Criterion is outside the applicable testing scope |

### 10.3 Overall Scenario Acceptance Rules

A concurrent submission scenario is considered successful
when all applicable acceptance criteria are satisfied.

The overall target concurrency requirement is considered
locally demonstrated when the 50-participant scenario
satisfies its applicable acceptance criteria.

Successful local acceptance does not establish guaranteed
production capacity or eliminate the requirement for
additional performance testing.

### 10.4 Acceptance Criteria Approval Status

The acceptance criteria represent proposed project-level
performance targets.

Formal stakeholder approval and production-level
performance acceptance remain pending.

---

## 11. Test Execution

### 11.1 Execution Details

| Attribute | Details |
|---|---|
| Execution ID | EVALORA-PERF-001 |
| Execution Date | 23 December 2026 |
| Executed By | Prajit D. Sukumar |
| Testing Environment | Isolated Local Environment |
| Execution Method | Automated |
| Total Concurrent Scenarios | 3 |
| Total Simulated Participants | 85 |
| Maximum Tested Concurrency | 50 |
| Execution Status | Completed |

### 11.2 Historical execution command

Do not use this command unchanged to assess the secured build. See Appendix C.

The performance testing script was executed from the
project root directory using the following command:

    python performance/load_test.py

### 11.3 Execution Sequence

| Execution ID | Activity | Status |
|---|---|---|
| EX-001 | Initialize testing environment | PASS |
| EX-002 | Verify database isolation | PASS |
| EX-003 | Start local testing server | PASS |
| EX-004 | Verify homepage connectivity | PASS |
| EX-005 | Initialize sample assessment | PASS |
| EX-006 | Execute 10-user load test | PASS |
| EX-007 | Verify database after 10-user test | PASS |
| EX-008 | Execute 25-user load test | PASS |
| EX-009 | Verify database after 25-user test | PASS |
| EX-010 | Execute 50-user load test | PASS |
| EX-011 | Verify database after 50-user test | PASS |
| EX-012 | Shut down testing server | PASS |
| EX-013 | Remove temporary database | PASS |

### 11.4 Execution Issues and Resolution

| Issue ID | Issue | Resolution | Status |
|---|---|---|---|
| PI-001 | Requests dependency unavailable | Installed required dependency | Resolved |
| PI-002 | Python indentation error | Corrected main execution block indentation | Resolved |
| PI-003 | Missing math module import | Added required import | Resolved |

The initial incomplete execution was excluded from the
final performance measurements.

Only the successfully completed execution was used
for the following performance analysis.

---

## 12. Performance Testing Results

### 12.1 Scenario LS-001 — 10 Concurrent Users

| Performance Metric | Observed Result |
|---|---:|
| Concurrent Users | 10 |
| Total Requests | 10 |
| Successful Requests | 10 |
| Failed Requests | 0 |
| Success Rate | 100.00% |
| Failure Rate | 0.00% |
| Total Duration | 0.252 seconds |
| Minimum Response Time | 0.066 seconds |
| Maximum Response Time | 0.243 seconds |
| Average Response Time | 0.165 seconds |
| Median Response Time | 0.166 seconds |
| P95 Response Time | 0.243 seconds |
| Throughput | 39.66 req/s |
| Verified Submissions | 10 |
| Record Errors | 0 |
| Database Integrity | PASS |
| Overall Scenario Status | PASS |

#### Observations

All 10 assessment submissions were successfully processed.

The average response time was 165 milliseconds, while
the maximum observed response time was 243 milliseconds.

No missing submissions, duplicate attempts or incorrect
stored scores were detected.

### 12.2 Scenario LS-002 — 25 Concurrent Users

| Performance Metric | Observed Result |
|---|---:|
| Concurrent Users | 25 |
| Total Requests | 25 |
| Successful Requests | 25 |
| Failed Requests | 0 |
| Success Rate | 100.00% |
| Failure Rate | 0.00% |
| Total Duration | 0.646 seconds |
| Minimum Response Time | 0.074 seconds |
| Maximum Response Time | 0.619 seconds |
| Average Response Time | 0.348 seconds |
| Median Response Time | 0.374 seconds |
| P95 Response Time | 0.591 seconds |
| Throughput | 38.67 req/s |
| Verified Submissions | 25 |
| Record Errors | 0 |
| Database Integrity | PASS |
| Overall Scenario Status | PASS |

#### Observations

All 25 assessment submissions were successfully processed.

The average response time increased to 348 milliseconds
under the intermediate workload.

The P95 response time remained below one second.

All expected assessment records were successfully verified.

### 12.3 Scenario LS-003 — 50 Concurrent Users

| Performance Metric | Observed Result |
|---|---:|
| Concurrent Users | 50 |
| Total Requests | 50 |
| Successful Requests | 50 |
| Failed Requests | 0 |
| Success Rate | 100.00% |
| Failure Rate | 0.00% |
| Total Duration | 1.362 seconds |
| Minimum Response Time | 0.124 seconds |
| Maximum Response Time | 1.313 seconds |
| Average Response Time | 0.675 seconds |
| Median Response Time | 0.695 seconds |
| P95 Response Time | 1.197 seconds |
| Throughput | 36.72 req/s |
| Verified Submissions | 50 |
| Record Errors | 0 |
| Database Integrity | PASS |
| Overall Scenario Status | PASS |

#### Observations

All 50 assessment submissions were successfully processed.

The average response time remained below one second.

The P95 response time of 1.197 seconds satisfied the
proposed two-second acceptance threshold.

The maximum recorded response duration was 1.313 seconds.

No submission failures or database verification errors
were detected during this scenario.

### 12.4 Consolidated Performance Results

| Metric | 10 Users | 25 Users | 50 Users |
|---|---:|---:|---:|
| Total Requests | 10 | 25 | 50 |
| Successful Requests | 10 | 25 | 50 |
| Failed Requests | 0 | 0 | 0 |
| Success Rate | 100% | 100% | 100% |
| Failure Rate | 0% | 0% | 0% |
| Total Duration (s) | 0.252 | 0.646 | 1.362 |
| Minimum Response (s) | 0.066 | 0.074 | 0.124 |
| Maximum Response (s) | 0.243 | 0.619 | 1.313 |
| Average Response (s) | 0.165 | 0.348 | 0.675 |
| Median Response (s) | 0.166 | 0.374 | 0.695 |
| P95 Response (s) | 0.243 | 0.591 | 1.197 |
| Throughput (req/s) | 39.66 | 38.67 | 36.72 |
| Verified Submissions | 10 | 25 | 50 |
| Record Errors | 0 | 0 | 0 |
| Overall Status | PASS | PASS | PASS |

### 12.5 Overall Execution Summary

| Metric | Result |
|---|---:|
| Total Scenarios Executed | 3 |
| Successful Scenarios | 3 |
| Failed Scenarios | 0 |
| Total Submission Requests | 85 |
| Total Successful Requests | 85 |
| Total Failed Requests | 0 |
| Overall Success Rate | 100% |
| Overall Failure Rate | 0% |
| Total Verified Attempts | 85 |
| Verified Individual Answer Records | 170 |
| Highest Tested Concurrency | 50 |
| Highest Observed Throughput | 39.66 req/s |
| Lowest Observed Throughput | 36.72 req/s |
| Overall Acceptance Status | PASS |

---

## 13. Database Integrity Verification

### 13.1 Verification Objectives

Database verification was performed to ensure that
successful HTTP requests resulted in correctly stored
assessment records.

The verification process evaluated:

- Assessment attempt completeness.
- Student and quiz association.
- Individual response storage.
- Duplicate attempt detection.
- Automated scoring consistency.
- Question and answer association.
- Database structural integrity.
- Referential integrity.

### 13.2 Database Tables Evaluated

| Table | Verification Purpose |
|---|---|
| quizzes | Reference assessment identification |
| questions | Reference question identification |
| attempts | Submission and score verification |
| attempt_answers | Individual response verification |

### 13.3 Submission Verification Results

| Verification Metric | 10 Users | 25 Users | 50 Users |
|---|---:|---:|---:|
| Expected Attempts | 10 | 25 | 50 |
| Verified Attempts | 10 | 25 | 50 |
| Missing Attempts | 0 | 0 | 0 |
| Duplicate Attempts Detected | 0 | 0 | 0 |
| Expected Answer Records | 20 | 50 | 100 |
| Verified Answer Records | 20 | 50 | 100 |
| Incorrect Stored Scores | 0 | 0 | 0 |
| Incorrect Stored Answers | 0 | 0 | 0 |
| Verification Rate | 100% | 100% | 100% |
| Verification Status | PASS | PASS | PASS |

### 13.4 Database Integrity Check

The following SQLite diagnostic command was executed
after each concurrent submission scenario:

    PRAGMA integrity_check;

Expected result:

    ok

| Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|
| LS-001 | ok | ok | PASS |
| LS-002 | ok | ok | PASS |
| LS-003 | ok | ok | PASS |

### 13.5 Foreign Key Verification

The following SQLite diagnostic command was executed:

    PRAGMA foreign_key_check;

The expected result was an empty result set indicating
that no existing foreign key violations were detected.

| Scenario | Expected Violations | Actual Violations | Status |
|---|---:|---:|---|
| LS-001 | 0 | 0 | PASS |
| LS-002 | 0 | 0 | PASS |
| LS-003 | 0 | 0 | PASS |

The absence of detected violations does not establish
that foreign key enforcement is enabled during normal
application operation.

### 13.6 Scoring Verification

| Attribute | Expected | Observed | Status |
|---|---:|---:|---|
| MCQ Marks per Attempt | 1 | 1 | PASS |
| Theory Marks per Attempt | 1 | 1 | PASS |
| Total Marks per Attempt | 2 | 2 | PASS |
| Correctness Flag for MCQ | 1 | 1 | PASS |
| Correctness Flag for Theory | 1 | 1 | PASS |
| Total Verified Attempts | 85 | 85 | PASS |

### 13.7 Data Loss Assessment

    Expected Assessment Attempts = 85

    Verified Assessment Attempts = 85

    Missing Assessment Attempts = 85 - 85

    Missing Assessment Attempts = 0

    Observed Data Loss Rate = (0 / 85) × 100

    Observed Data Loss Rate = 0%

No missing expected submissions were detected during
the completed concurrent testing scenarios.

### 13.8 Database Verification Limitations

The verification process evaluated the stored records
associated with expected test participants.

It did not independently verify:

- Persistence following server restart.
- Recovery following unexpected server termination.
- Production database durability.
- Concurrent database migration behaviour.
- Response ownership under differing answer payloads.
- Prevention of deliberate repeated submissions.
- Database recovery following infrastructure failure.

---

## 14. Comparative Performance Analysis

### 14.1 Response Time Comparison

| Concurrent Users | Average Response | P95 Response | Maximum Response |
|---|---:|---:|---:|
| 10 | 165 ms | 243 ms | 243 ms |
| 25 | 348 ms | 591 ms | 619 ms |
| 50 | 675 ms | 1,197 ms | 1,313 ms |

Response durations increased as submission concurrency
increased.

All tested scenarios remained within the proposed P95
response time acceptance threshold of two seconds.

### 14.2 Throughput Comparison

| Concurrent Users | Throughput | Success Rate |
|---|---:|---:|
| 10 | 39.66 req/s | 100% |
| 25 | 38.67 req/s | 100% |
| 50 | 36.72 req/s | 100% |

The observed throughput decreased moderately as the
number of concurrent submission requests increased.

The decrease from the 10-user scenario to the 50-user
scenario was approximately 7.41%.

    Throughput Reduction =
    ((39.66 - 36.72) / 39.66) × 100

    Throughput Reduction ≈ 7.41%

### 14.3 Average Response Time Growth

| Load Transition | Response Time Increase |
|---|---:|
| 10 to 25 Users | 183 ms |
| 25 to 50 Users | 327 ms |
| 10 to 50 Users | 510 ms |

The average response time increased from 0.165 seconds
to 0.675 seconds when concurrency increased fivefold.

This represents approximately 4.09 times the initial
average response duration.

### 14.4 P95 Acceptance Threshold Comparison

| Concurrent Users | Target | Observed | Remaining Margin | Status |
|---|---:|---:|---:|---|
| 10 | 2.000s | 0.243s | 1.757s | PASS |
| 25 | 2.000s | 0.591s | 1.409s | PASS |
| 50 | 2.000s | 1.197s | 0.803s | PASS |

At the highest tested concurrency, the observed P95
response time remained 803 milliseconds below the
proposed acceptance threshold.

### 14.5 Reliability Comparison

| Reliability Indicator | 10 Users | 25 Users | 50 Users |
|---|---:|---:|---:|
| HTTP Success Rate | 100% | 100% | 100% |
| Database Verification Rate | 100% | 100% | 100% |
| Observed Data Loss | 0% | 0% | 0% |
| Record Errors | 0 | 0 | 0 |
| Foreign Key Violations | 0 | 0 | 0 |

### 14.6 Acceptance Criteria Evaluation

| Criteria ID | Target | Observed Result | Status |
|---|---|---|---|
| PAC-001 | 50 concurrent participants | 50 participants | PASS |
| PAC-002 | Success rate ≥ 99% | 100% | PASS |
| PAC-003 | Failure rate ≤ 1% | 0% | PASS |
| PAC-004 | P95 ≤ 2 seconds | 1.197 seconds maximum observed P95 | PASS |
| PAC-005 | Zero missing submissions | 0 | PASS |
| PAC-006 | Zero duplicate attempts | 0 detected | PASS |
| PAC-007 | Zero incorrect stored scores | 0 | PASS |
| PAC-008 | Zero incorrect stored answers | 0 | PASS |
| PAC-009 | 100% database verification | 100% | PASS |
| PAC-010 | Database integrity OK | OK | PASS |
| PAC-011 | Zero foreign key violations | 0 | PASS |
| PAC-012 | Successful cleanup | Completed | PASS |

### 14.7 Acceptance Criteria Summary

| Classification | Count |
|---|---:|
| Total Acceptance Criteria | 12 |
| Passed | 12 |
| Failed | 0 |
| Blocked | 0 |
| Acceptance Rate | 100% |

### 14.8 Scalability Assessment

The application demonstrated successful processing of
increasing concurrent submission workloads up to
50 simulated participants.

The observed increase in response duration and decrease
in throughput suggest that additional performance
investigation would be beneficial before supporting
substantially larger workloads.

Potential contributing factors include:

- SQLite write serialization.
- Local CPU resource contention.
- Concurrent thread scheduling.
- Database transaction processing.
- Shared load generator and application resources.
- HTTP connection processing overhead.

These are potential contributing factors rather than
confirmed performance bottlenecks.

Additional profiling and repeated testing are required
to establish their individual impact.

### 14.9 Comparative Analysis Conclusion

All three concurrent submission scenarios satisfied
the applicable proposed acceptance criteria.

The results establish a preliminary local performance
baseline for lessyouknow.

The highest successfully tested concurrent workload
was 50 simulated assessment submissions.

The maximum supported concurrency, sustained throughput
and production environment performance remain unverified.

---

## 15. Requirements Traceability

### 15.1 Business Requirements Mapping

| Requirement ID | Requirement | Verification Evidence | Status |
|---|---|---|---|
| BR-004 | Automated MCQ evaluation | Stored MCQ correctness verification | PARTIAL |
| BR-005 | Automated theoretical evaluation | Stored theoretical response verification | PARTIAL |
| BR-006 | Automated score calculation | 85 verified assessment scores | PARTIAL |
| BR-007 | Immediate result publication | Successful submission HTTP responses | PARTIAL |
| BR-009 | Assessment response recording | 85 verified attempts and 170 answers | PARTIAL |
| BR-016 | Concurrent assessment participation | 10, 25 and 50 concurrent submissions | PASS (Local) |

### 15.2 Non-Functional Requirements Mapping

| Requirement ID | Requirement | Observed Evidence | Status |
|---|---|---|---|
| NFR-001 | Homepage performance | P95: 7.0 ms | PASS (Local) |
| NFR-002 | Quiz library performance | P95: 9.6 ms | PASS (Local) |
| NFR-003 | Quiz creation processing | GET page P95: 6.6 ms; POST processing not measured | PENDING |
| NFR-004 | Submission P95 within 2 seconds | Highest observed P95 of 1.197 seconds | PASS (Local) |
| NFR-005 | Results page performance | P95: 43.7 ms | PASS (Local) |
| NFR-006 | Dashboard performance | P95: 34.1 ms | PASS (Local) |
| NFR-007 | 50 concurrent participants | 50 successful concurrent submissions | PASS (Local) |
| NFR-008 | Submission success rate of at least 99% | 100% observed success rate | PASS (Local) |
| NFR-009 | Progressive concurrent load testing | 10, 25 and 50 participants | PASS (Local) |

### 15.3 Test Case Traceability

| Test Case ID | Test Scenario | Execution Status |
|---|---|---|
| TC-091 | Single-user homepage connectivity | PASS |
| TC-092 | 10 concurrent submissions | PASS |
| TC-093 | 25 concurrent submissions | PASS |
| TC-094 | 50 concurrent submissions | PASS |
| TC-095 | Concurrent submission data integrity | PASS |
| TC-096 | Dashboard with 1,000 attempts | PASS (Local) |
| TC-097 | Results page with 1,000 attempts | PASS (Local) |
| TC-098 | Submission P95 response time | PASS |
| TC-099 | Warm page response time | PASS (Local) |
| TC-100 | Database integrity after load | PASS |

### 15.4 Test Execution Summary

| Classification | Count |
|---|---:|
| Total Performance Test Cases | 10 |
| Executed | 10 |
| Passed | 10 |
| Failed | 0 |
| Pending | 0 |
| Execution Coverage | 100% |
| Executed Test Pass Rate | 100% |

### 15.5 Acceptance Criteria Traceability

| Acceptance Criteria ID | Description | Status |
|---|---|---|
| AC-043 | Concurrent assessment participation | PASS (Local) |
| AC-044 | Assessment submission response time | PASS (Local) |
| AC-045 | Database failure handling | PENDING |

### 15.6 Traceability Limitations

Successful local performance testing provides supporting
evidence for the mapped requirements.

It does not independently establish complete functional
coverage, production readiness or stakeholder acceptance.

---

## 16. Observations and Findings

### 16.1 Positive Findings

| Finding ID | Observation |
|---|---|
| PF-001 | All 85 submission requests returned HTTP 200 |
| PF-002 | All expected assessment attempts were verified |
| PF-003 | All 170 individual answer records were verified |
| PF-004 | No missing expected submissions were detected |
| PF-005 | No duplicate attempts were detected |
| PF-006 | All expected assessment scores were correct |
| PF-007 | Database integrity checks passed |
| PF-008 | No foreign key violations were detected |
| PF-009 | P95 response times remained below two seconds |
| PF-010 | All three concurrency scenarios completed successfully |
| PF-011 | Temporary environment cleanup completed successfully |
| PF-012 | No production server traffic was required |

### 16.2 Performance Observations

| Observation ID | Observation | Classification |
|---|---|---|
| PO-001 | Response time increased with concurrency | Expected Behaviour |
| PO-002 | Throughput decreased as concurrency increased | Monitor |
| PO-003 | HTTP success rate remained consistent | Positive |
| PO-004 | Database verification remained consistent | Positive |
| PO-005 | Maximum tested concurrency was 50 | Testing Boundary |
| PO-006 | Maximum application capacity remains unknown | Further Testing |
| PO-007 | Production performance remains unverified | Further Testing |
| PO-008 | Resource utilization was not measured | Monitoring Gap |

### 16.3 Functional Observations

The application successfully processed the tested
assessment submissions containing both MCQ and
theoretical questions.

The automated evaluation process produced the expected
stored scores for all supplied test answers.

The assessment submission process successfully recorded
the corresponding individual answer details.

Additional testing with incorrect, partially correct
and varied theoretical responses is required to assess
concurrent grading across broader input combinations.

### 16.4 Defect Classification

| Severity | Confirmed Application Defects During Completed Run |
|---|---:|
| Critical | 0 |
| High | 0 |
| Medium | 0 |
| Low | 0 |

No application defects were confirmed within the
completed concurrent submission scenarios.

Testing script configuration issues encountered during
preparation were resolved separately.

The absence of observed defects does not establish
that the application is defect-free.

---

## 17. Risks and Limitations

### 17.1 Performance Risk Register

| Risk ID | Risk Description | Proposed Risk Level |
|---|---|---|
| PR-001 | SQLite concurrent write contention | High |
| PR-002 | Production hosting resource limitations | High |
| PR-003 | Non-persistent production database storage | High |
| PR-004 | Unknown maximum concurrent capacity | High |
| PR-005 | Increasing response time under higher load | Medium |
| PR-006 | Decreasing throughput under higher load | Medium |
| PR-007 | Limited performance monitoring | Medium |
| PR-008 | Unverified sustained workload reliability | High |
| PR-009 | Shared testing workstation resources | Medium |
| PR-010 | Limited assessment data variation | Medium |
| PR-011 | Performance beyond 1,000 attempts remains unverified | Medium |
| PR-012 | Unverified infrastructure recovery | High |
| PR-013 | External network latency | Medium |
| PR-014 | Unverified production cold-start behaviour | Medium |
| PR-015 | Limited statistical sample size | Medium |

Risk classifications are preliminary qualitative
assessments and are subject to technical review.

### 17.2 Risk Mitigation Strategy

| Risk ID | Recommended Mitigation |
|---|---|
| PR-001 | Evaluate a managed relational database |
| PR-002 | Benchmark production-equivalent infrastructure |
| PR-003 | Implement persistent database storage |
| PR-004 | Conduct progressive capacity testing |
| PR-005 | Profile application request processing |
| PR-006 | Investigate transaction and server bottlenecks |
| PR-007 | Introduce application monitoring |
| PR-008 | Conduct endurance testing |
| PR-009 | Separate load generation and application hosting |
| PR-010 | Generate varied assessment workloads |
| PR-011 | Execute large dataset performance testing |
| PR-012 | Introduce backup and recovery validation |
| PR-013 | Conduct authorized network-based testing |
| PR-014 | Measure cold-start and warm-start performance |
| PR-015 | Repeat scenarios and compare distributions |

### 17.3 Technical Limitations

The following technical limitations apply to the current
performance testing results:

- SQLite permits only one active writer at a time.
- Production hosting resources may differ from local resources.
- The local testing server differs from Gunicorn.
- Browser rendering performance was excluded.
- External network conditions were excluded.
- The application and testing script shared hardware.
- CPU and memory utilization were not captured.
- Production database persistence was not verified.
- Only one completed measurement run was analysed.
- All submissions used identical correct answers.

### 17.4 Interpretation Restrictions

The following claims cannot be established from the
current testing evidence:

- Unlimited concurrent user support.
- Guaranteed support for more than 50 participants.
- Guaranteed production response times.
- Guaranteed long-term application availability.
- Guaranteed database durability.
- Guaranteed zero data loss under all conditions.
- Enterprise-scale production readiness.
- Complete security compliance.
- Complete application reliability.

---

## 18. Recommendations

### 18.1 Immediate Recommendations

| Recommendation ID | Recommendation | Priority |
|---|---|---|
| REC-001 | Repeat TC-091–TC-100 with security enabled | High |
| REC-002 | Document measured performance results | High |
| REC-003 | Update test case execution statuses | High |
| REC-004 | Update requirements traceability records | High |
| REC-005 | Document testing dependencies | High |
| REC-006 | Preserve performance testing scripts | High |
| REC-007 | Repeat concurrent testing with varied answers | Medium |
| REC-008 | Retain future machine-readable test results | Medium |

### 18.2 Database Recommendations

| Recommendation ID | Recommendation | Priority |
|---|---|---|
| REC-009 | Enable and validate foreign key enforcement | High |
| REC-010 | Evaluate persistent production storage | High |
| REC-011 | Evaluate PostgreSQL for higher concurrency | High |
| REC-012 | Investigate appropriate database indexes | Medium |
| REC-013 | Improve transaction exception handling | High |
| REC-014 | Implement database backup procedures | High |
| REC-015 | Introduce database migration management | Medium |
| REC-016 | Evaluate pagination for large result datasets | Medium |

### 18.3 Application Recommendations

| Recommendation ID | Recommendation | Priority |
|---|---|---|
| REC-017 | Introduce application performance monitoring | Medium |
| REC-018 | Implement structured application logging | Medium |
| REC-019 | Profile database-intensive routes | Medium |
| REC-020 | Improve server-side duplicate submission handling | High |
| REC-021 | Extend shared teacher access to individual accounts and scoped permissions | High |
| REC-022 | Improve application error recovery | High |
| REC-023 | Evaluate production worker configuration | Medium |
| REC-024 | Introduce automated performance regression testing | Medium |

### 18.4 Production Readiness Recommendations

Before real-world institutional deployment, the following
activities should be completed:

1. Implement persistent database storage.
2. Verify individual authorization and require HTTPS for teacher access.
3. Configure production monitoring.
4. Establish backup and recovery procedures.
5. Conduct authorized production-equivalent load testing.
6. Validate security and privacy controls.
7. Execute additional functional test cases.
8. Conduct user acceptance testing.
9. Resolve critical outstanding defects.
10. Obtain stakeholder approval.

---

## 19. Future Performance Testing

### 19.1 Proposed Testing Roadmap

| Test ID | Proposed Testing Activity | Current Status |
|---|---|---|
| FPT-001 | Dashboard with 1,000 assessment attempts | Completed (Local) |
| FPT-002 | Results page with 1,000 assessment attempts | Completed (Local) |
| FPT-003 | Warm page response time testing | Completed (Local) |
| FPT-004 | Repeated 50-user concurrent testing | Planned |
| FPT-005 | 75 concurrent submissions | Planned |
| FPT-006 | 100 concurrent submissions | Planned |
| FPT-007 | 150 concurrent submissions | Planned |
| FPT-008 | 200 concurrent submissions | Planned |
| FPT-009 | Mixed correct and incorrect assessments | Planned |
| FPT-010 | Concurrent mixed user workflows | Planned |
| FPT-011 | Long-duration endurance testing | Planned |
| FPT-012 | Sudden traffic spike testing | Planned |
| FPT-013 | Database recovery testing | Planned |
| FPT-014 | Performance regression testing | Planned |
| FPT-015 | Production-equivalent benchmarking | Planned |

### 19.2 Proposed Advanced Testing Types

| Testing Type | Purpose |
|---|---|
| Stress Testing | Identify application failure boundaries |
| Spike Testing | Evaluate sudden increases in traffic |
| Endurance Testing | Evaluate sustained application reliability |
| Volume Testing | Evaluate increasing database record volumes |
| Scalability Testing | Evaluate behaviour under increasing workloads |
| Recovery Testing | Evaluate application recovery after failure |
| Regression Testing | Identify performance degradation after changes |
| Distributed Testing | Evaluate geographically distributed workloads |
| Resource Testing | Measure CPU, memory and storage utilization |

### 19.3 Proposed Future Testing Tools

| Tool | Proposed Purpose |
|---|---|
| Apache JMeter | Advanced HTTP load testing |
| Locust | Python-based user behaviour simulation |
| Grafana k6 | Automated performance testing |
| Prometheus | Application metrics collection |
| Grafana | Monitoring and metric visualization |
| Python psutil | Local system resource monitoring |

These tools have not been used to produce the current
performance testing results.

### 19.4 Future Testing Conditions

Future testing activities should:

- Use authorized testing environments.
- Establish predefined workload limits.
- Protect production application data.
- Establish termination conditions.
- Monitor resource utilization.
- Maintain reproducible test configurations.
- Capture machine-readable execution evidence.
- Compare repeated measurement runs.
- Document failures and corrective actions.

Higher concurrency targets are proposed testing scenarios
and do not represent demonstrated application capacity.

---

## 20. Conclusion

### 20.1 Executive Conclusion

The completed performance testing demonstrates that
lessyouknow successfully processed up to 50 simultaneous
assessment submissions under controlled local testing
conditions.

A total of 85 assessment submissions were successfully
processed across three concurrent workload scenarios.

Database verification confirmed the expected assessment
attempts, individual responses and stored assessment
scores.

The application achieved a 100% observed HTTP success
rate and a 100% database verification rate during the
completed measurement run.

The highest observed P95 response time was 1.197 seconds,
which remained within the proposed two-second acceptance
threshold.

### 20.2 Final Performance Scorecard

| Performance Indicator | Result | Status |
|---|---|---|
| Concurrent Submission Target | 50 | PASS |
| Total Successful Submissions | 85 | PASS |
| HTTP Success Rate | 100% | PASS |
| HTTP Failure Rate | 0% | PASS |
| Verified Answer Records | 170 | PASS |
| Database Verification Rate | 100% | PASS |
| Missing Expected Submissions | 0 | PASS |
| Incorrect Stored Scores | 0 | PASS |
| Foreign Key Violations | 0 | PASS |
| Database Integrity | OK | PASS |
| Highest Observed P95 | 1.197 seconds | PASS |
| Local Concurrent Testing | Completed | PASS |
| Large Dataset Testing | Completed | PASS (Local) |
| Warm Page Performance Testing | Completed | PASS (Local) |
| Maximum Capacity Determination | Not Established | PENDING |
| Production Performance Validation | Not Executed | PENDING |

### 20.3 Capacity Statement

lessyouknow demonstrated successful processing of 50
concurrent assessment submissions in an isolated
local testing environment with 100% observed HTTP
success and no detected loss of expected submissions.

The result represents the highest successfully tested
concurrent workload and does not establish the maximum
supported application capacity.

### 20.4 Final Assessment

| Assessment Area | Status |
|---|---|
| Local Concurrent Submission Testing | PASS |
| Tested Scoring Outcomes | PASS |
| Tested Database Integrity | PASS |
| Proposed Local Concurrency Acceptance | PASS |
| Planned Local Performance Test Coverage | 100% |
| Production Readiness | NOT ESTABLISHED |
| Stakeholder Acceptance | PENDING |

---

## 21. Review and Approval

### 21.1 Document Review Checklist

| Review ID | Review Activity | Status |
|---|---|---|
| PREV-001 | Document control preparation | Completed |
| PREV-002 | Testing objective documentation | Completed |
| PREV-003 | Testing scope documentation | Completed |
| PREV-004 | Testing environment documentation | Completed |
| PREV-005 | Testing methodology documentation | Completed |
| PREV-006 | Test data documentation | Completed |
| PREV-007 | Performance metric documentation | Completed |
| PREV-008 | Acceptance criteria documentation | Completed |
| PREV-009 | Concurrent test execution documentation | Completed |
| PREV-010 | Database verification documentation | Completed |
| PREV-011 | Comparative performance analysis | Completed |
| PREV-012 | Requirements traceability preparation | Completed |
| PREV-013 | Risk assessment preparation | Completed |
| PREV-014 | Recommendation preparation | Completed |
| PREV-015 | Planned local performance test execution | Completed |
| PREV-016 | Final requirements synchronization | Pending |
| PREV-017 | Independent technical review | Pending |
| PREV-018 | Stakeholder review | Pending |
| PREV-019 | Formal document approval | Pending |

### 21.2 Approval Matrix

| Role | Name | Status | Date |
|---|---|---|---|
| Document Author | Prajit D. Sukumar | Initial Draft Prepared | 23 December 2026 |
| Technical Reviewer | To Be Assigned | Pending | — |
| Quality Reviewer | To Be Assigned | Pending | — |
| Project Supervisor | To Be Confirmed | Pending | — |
| Approving Authority | To Be Confirmed | Pending | — |

### 21.3 Document Status

This document represents the revised performance testing
report for lessyouknow.

The report remains subject to additional performance
test execution, technical verification, requirements
synchronization and stakeholder review.

### 21.4 Document Maintenance

This document should be updated whenever:

- Additional performance tests are executed.
- Application architecture changes.
- Database technology changes.
- Hosting infrastructure changes.
- Performance acceptance criteria change.
- New performance defects are discovered.
- Existing performance defects are resolved.
- Updated stakeholder requirements are received.

---
## Appendix A — Volume and Warm Page Performance Testing

### A.1 Execution Details

| Attribute | Details |
|---|---|
| Execution ID | EVALORA-PERF-002 |
| Execution Date | 23 December 2026 |
| Executed By | Prajit D. Sukumar |
| Testing Script | performance/volume_test.py |
| Environment | Isolated Local Environment |
| Testing Port | 55891 |
| Execution Status | Completed |

### A.2 Test Dataset

| Attribute | Value |
|---|---:|
| Sample Assessments | 1 |
| Questions | 5 |
| Assessment Attempts | 1,000 |
| Individual Answer Records | 5,000 |
| Minimum Possible Score | 0 |
| Maximum Possible Score | 5 |
| Pages Tested | 5 |
| Warm-up Requests per Page | 3 |
| Measured Requests per Page | 30 |
| Total Warm-up Requests | 15 |
| Total Measured Requests | 150 |

### A.3 Testing Methodology

Synthetic assessment records were generated directly
inside an isolated SQLite database.

Each application page received three sequential warm-up
requests followed by 30 measured HTTP requests.

Response durations were recorded using time.perf_counter().

The acceptance threshold was defined as a P95 response
duration not exceeding three seconds with zero failed
measured requests.

### A.4 Performance Results

Create Quiz measures GET only. Saving a quiz by POST remains unmeasured (NFR-003).

All response durations are expressed in milliseconds.

| Page | Minimum | Maximum | Average | Median | P95 |
|---|---:|---:|---:|---:|---:|
| Homepage | 4.0 | 7.2 | 4.8 | 4.6 | 7.0 |
| Quiz Library | 5.0 | 10.8 | 6.5 | 6.4 | 9.6 |
| Create Quiz | 4.3 | 6.9 | 5.1 | 4.7 | 6.6 |
| Dashboard | 6.6 | 63.1 | 13.1 | 10.3 | 34.1 |
| Results Page | 24.3 | 47.7 | 30.8 | 29.1 | 43.7 |

### A.5 Request Success Analysis

| Page | Requests | Success | Failed | Success Rate |
|---|---:|---:|---:|---:|
| Homepage | 30 | 30 | 0 | 100% |
| Quiz Library | 30 | 30 | 0 | 100% |
| Create Quiz | 30 | 30 | 0 | 100% |
| Dashboard | 30 | 30 | 0 | 100% |
| Results Page | 30 | 30 | 0 | 100% |
| Total | 150 | 150 | 0 | 100% |

### A.6 Acceptance Criteria Evaluation

| Page | P95 Target | Observed P95 | Status |
|---|---:|---:|---|
| Homepage | 3000 ms | 7.0 ms | PASS |
| Quiz Library | 3000 ms | 9.6 ms | PASS |
| Create Quiz | 3000 ms | 6.6 ms | PASS |
| Dashboard | 3000 ms | 34.1 ms | PASS |
| Results Page | 3000 ms | 43.7 ms | PASS |

### A.7 Updated Test Case Execution

| Test Case ID | Test Scenario | Status |
|---|---|---|
| TC-096 | Dashboard performance with 1,000 attempts | PASS |
| TC-097 | Results performance with 1,000 attempts | PASS |
| TC-099 | Warm page HTTP response performance | PASS |

### A.8 Updated Requirements Verification

| Requirement ID | Requirement | Status |
|---|---|---|
| NFR-001 | Homepage performance | PASS (Local) |
| NFR-002 | Quiz library performance | PASS (Local) |
| NFR-003 | Quiz creation processing | PENDING |
| NFR-005 | Results page performance | PASS (Local) |
| NFR-006 | Dashboard performance | PASS (Local) |

### A.9 Observations

- All 150 measured HTTP requests completed successfully.
- All tested pages satisfied the proposed P95 threshold.
- The results page recorded the highest average response time.
- The dashboard recorded the highest maximum response time.
- No measured HTTP request failures occurred.
- Temporary testing resources were successfully removed.

### A.10 Testing Limitations

The following limitations apply:

- Assessment records were generated directly using SQL.
- Requests were executed sequentially.
- Browser rendering performance was not measured.
- External network latency was excluded.
- The timing run did not verify content. See Appendix B for a separate check.
- Production infrastructure was not tested.
- The dataset represents 1,000 stored attempts rather
  than 1,000 concurrent participants.

### A.11 Updated Performance Testing Summary

| Metric | Result |
|---|---:|
| Concurrent Submission Requests | 85 |
| Measured Page Requests | 150 |
| Combined Measured Requests | 235 |
| Successful Measured Requests | 235 |
| Failed Measured Requests | 0 |
| Overall HTTP Success Rate | 100% |
| Highest Tested Concurrent Submissions | 50 |
| Volume Testing Assessment Attempts | 1,000 |
| Volume Testing Answer Records | 5,000 |
| Pages Meeting Performance Threshold | 5/5 |
| Local Performance Assessment | PASS |

This appendix supersedes the earlier pending performance
measurement statuses for TC-096, TC-097 and TC-099.

Formal production performance acceptance remains pending.

---
## Appendix B — Analytics accuracy

The separate local check below comes from project testing notes, not the timing logs. It adds no requests to the 235 measured requests.

| Check | Reported observation |
|---|---|
| Fixture | One five-question MCQ quiz, 1,000 synthetic attempts and 5,000 answer rows |
| Score pattern | Attempt index modulo six, producing scores from zero to five |
| Dashboard | One quiz, 1,000 attempts, displayed average 50%, highest 100%, lowest 0% |
| Results | 1,000 distinct participant names; quiz, answer summary, score, timestamp presence and detail links checked |

The displayed average is rounded. Link presence does not establish that each detail page rendered correctly. This check did not measure browser performance or verify every timestamp.

## Appendix C — Secured-build retest

**Status: pending.** The [security controls](security.md) change the request prerequisites. A rejected request is not a successful performance sample.

1. Record the exact commit and environment. Use a temporary application copy and verify the database path before seeding synthetic records.
2. Give each participant an independent session. Fetch the quiz form, retain its cookie and submit its `_csrf` value in that same session. Synchronize workers after setup to keep POST timing comparable.
3. Authenticate teacher requests to Create, Dashboard and Results with temporary test credentials. Keep controls enabled and credentials out of reports. Confirm expected page content before timing.
4. Repeat the three bursts and five warm-page runs. Record setup separately, count all failures and report each run’s P95, throughput and database checks. Investigate 401 or 403 responses before comparing timings.
5. Measure quiz creation POST separately for NFR-003. Archive sanitized evidence and update the test cases and RTM without overwriting the historical results.

**End of Performance and Concurrent User Testing Report**

**lessyouknow — Online Quiz Platform**

**find out how much.**
