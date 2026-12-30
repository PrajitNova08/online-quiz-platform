# Requirements Traceability Matrix (RTM)

# lessyouknow — Online Quiz Platform

**find out how much.**

## 1. Document Control

| Field | Details |
|---|---|
| Document ID | EVALORA-RTM-001 |
| Project Name | lessyouknow |
| Document Type | Requirements Traceability Matrix |
| Version | 1.1 |
| Revised | 24 December 2026 |
| Author | Prajit D. Sukumar |
| Created Date | 23 December 2026 |
| Status | Draft — Pending Review |
| Application Baseline | aac7493 (deployment reference; evidence spans builds) |

## 2. Purpose

The Requirements Traceability Matrix establishes
relationships between business requirements, product
requirements, technical implementation and test cases.

It helps identify missing functionality, testing gaps
and requirements awaiting validation.

## 3. Objectives

- Establish end-to-end requirement traceability.
- Map business requirements to functional requirements.
- Map functional requirements to technical components.
- Associate requirements with relevant test cases.
- Identify implementation and testing gaps.
- Support regression testing and impact analysis.
- Support project review and quality assurance.

## 4. Reference Documents

| Reference ID | Document |
|---|---|
| REF-001 | [Business Requirements Document](BRD.md) |
| REF-002 | [Product Requirements Document](PRD.md) |
| REF-003 | [Technical Requirements Document](TRD.md) |
| REF-004 | [Test Case Documentation](test-cases.md) |
| REF-005 | [System Architecture](diagrams/system-architecture.md) |
| REF-006 | [Entity Relationship Diagram](diagrams/erd.md) |
| REF-007 | [Use Case Diagram](diagrams/use-case.md) |
| REF-008 | [Flowcharts](diagrams/flowchart.md) |

## 5. Traceability Identification Standards

| Prefix | Description |
|---|---|
| TR | Traceability Record |
| BR | Business Requirement |
| FR | Functional Requirement |
| NFR | Non-Functional Requirement |
| US | User Story |
| AC | Acceptance Criteria |
| FTR | Feature Specification |
| TRT | Technical Requirement Traceability |
| TC | Test Case |

## 6. Status Classification

### 6.1 Implementation Status

| Status | Description |
|---|---|
| Implemented | Functionality exists |
| Partially Implemented | Some functionality remains incomplete |
| Planned | Scheduled for future development |
| Not Implemented | Functionality is unavailable |

### 6.2 Verification Status

| Status | Description |
|---|---|
| PASS | Relevant verification completed successfully |
| FAIL | Verification identified unexpected behaviour |
| PARTIAL | Only some scenarios have been verified |
| PENDING | Verification remains outstanding |
| BLOCKED | Verification prevented by a dependency |
| NOT APPLICABLE | Verification outside current scope |

PASS and Validated (Scoped) apply only to recorded scenarios. PASS (Local) and Validated (Local) refer to historical local benchmarks. Partial Evidence indicates that the complete target remains unverified.

## 7. Traceability Methodology

The following traceability sequence is adopted:

Business Requirement
→ User Story
→ Functional or Non-Functional Requirement
→ Technical Implementation
→ Acceptance Criteria
→ Test Case
→ Verification Status

Implementation and verification statuses are tracked
independently.

An implemented requirement is not automatically
classified as successfully tested.

---

## 8. Business Requirements Traceability Matrix

### 8.1 Core Functional Requirements

| Trace ID | Business ID | Requirement | Technical Component | Test Cases | Implementation | Verification |
|---|---|---|---|---|---|---|
| TR-001 | BR-001 | Quiz creation | create() | TC-002, TC-008, TC-009, TC-020–023 | Implemented | PASS |
| TR-002 | BR-002 | MCQ support | create(), take_quiz() | TC-002, TC-003, TC-010, TC-011 | Implemented | PASS |
| TR-003 | BR-003 | Theoretical assessments | create(), take_quiz() | TC-004, TC-012, TC-018, TC-023 | Implemented | PASS |
| TR-004 | BR-004 | Automatic MCQ evaluation | submit_created_quiz() | TC-003, TC-024–026 | Implemented | PASS |
| TR-005 | BR-005 | Keyword-based evaluation | grade_theory() | TC-004, TC-018, TC-056–070 | Implemented | PASS |
| TR-006 | BR-006 | Automatic score calculation | submit_created_quiz() | TC-003, TC-024–026 | Implemented | PASS |
| TR-007 | BR-007 | Immediate result publication | result.html | TC-003, TC-098 | Implemented | PASS (Local) |
| TR-008 | BR-008 | Centralized quiz library | quiz_list() | TC-006, TC-039 | Implemented | PASS |
| TR-009 | BR-009 | Student response recording | attempts, attempt_answers | TC-003, TC-028 | Implemented | PASS |
| TR-010 | BR-010 | Individual assessment reports | attempt_detail() | TC-016, TC-029 | Implemented | PASS |
| TR-011 | BR-011 | Performance analytics | teacher_dashboard() | TC-005, TC-030–034, TC-040 | Implemented | PASS |
| TR-012 | BR-012 | Historical attempt review | view_results() | TC-007, TC-029, TC-035 | Implemented | PASS |
| TR-013 | BR-013 | Browser-based access | Flask, Jinja2, HTML | TC-001, TC-081–090 | Implemented | PARTIAL |
| TR-014 | BR-014 | Mandatory input validation | validate_fields(), application routes | TC-008–014, TC-017, TC-041–055 | Implemented | PASS |
| TR-015 | BR-015 | Light and dark themes | script.js, style.css | TC-036–038 | Implemented | PASS |

### 8.2 Scalability and Future Requirements

| Trace ID | Business ID | Requirement | Technical Component | Test Cases | Implementation | Verification |
|---|---|---|---|---|---|---|
| TR-016 | BR-016 | Simultaneous participation | Flask, Gunicorn, SQLite | TC-092–095, TC-100 | Validated (Local) | PASS (Local) |
| TR-017 | BR-017 | Durable cloud storage | Persistent database infrastructure | Not yet defined | Planned | PENDING |
| TR-018 | BR-018 | Access control | app/security.py: shared teacher credential | TC-078 | Partially Implemented | PARTIAL |

### 8.3 Business Requirement Coverage Summary

| Metric | Count |
|---|---:|
| Total Business Requirements | 18 |
| Implemented Requirements | 15 |
| Validated Locally | 1 |
| Partially Implemented | 1 |
| Planned | 1 |
| Requirements with Assigned Test Cases | 17 |
| Requirements without Assigned Test Cases | 1 |
| PASS within documented scenarios | 13 |
| PASS (Local) | 2 |
| PARTIAL | 2 |
| PENDING | 1 |

### 8.4 Traceability Observations

- All 18 business requirements have traceability records.
- BR-017 requires dedicated persistence and recovery tests.
- BR-016 passed controlled local testing with up to 50 concurrent users.
- BR-018 restricts teacher routes but does not separate individual teachers.
- Partial verification does not establish complete compliance.
- Test case assignment does not imply successful execution.
- Verification classifications are preliminary and subject
  to detailed evidence review.

---

## 9. Functional Requirements Traceability Matrix

### 9.1 Navigation and Homepage

| Trace ID | FR ID | BR ID | Requirement | Technical Component | Test Cases | Verification |
|---|---|---|---|---|---|---|
| TR-019 | FR-001 | BR-013 | Homepage access | home(), index.html | TC-001 | PASS |
| TR-020 | FR-002 | BR-013 | Product identity | base.html | Not defined | PENDING |
| TR-021 | FR-003 | BR-001 | Quiz creation navigation | base.html | Not defined | PENDING |
| TR-022 | FR-004 | BR-008 | Library navigation | base.html | TC-006 | PARTIAL |
| TR-023 | FR-005 | BR-012 | Results navigation | base.html | TC-007 | PARTIAL |
| TR-024 | FR-006 | BR-011 | Dashboard navigation | base.html | TC-005 | PARTIAL |

### 9.2 Quiz Creation

| Trace ID | FR ID | BR ID | Requirement | Technical Component | Test Cases | Verification |
|---|---|---|---|---|---|---|
| TR-025 | FR-007 | BR-001 | Create quiz | create() | TC-002 | PASS |
| TR-026 | FR-008 | BR-001 | Enter quiz title | create.html | TC-002 | PARTIAL |
| TR-027 | FR-009 | BR-014 | Reject blank title | create() | TC-008 | PASS |
| TR-028 | FR-010 | BR-001 | Minimum one question | create() | TC-009, TC-020 | PASS |
| TR-029 | FR-011 | BR-001 | Maximum five questions | create() | TC-021, TC-022 | PASS |
| TR-030 | FR-012 | BR-001 | Question descriptions | create.html | TC-002 | PARTIAL |
| TR-031 | FR-013 | BR-002 | MCQ support | create() | TC-002, TC-003 | PASS |
| TR-032 | FR-014 | BR-003 | Theory support | create() | TC-004, TC-018 | PASS |
| TR-033 | FR-015 | BR-001 | Mixed assessments | create() | TC-023 | PASS |
| TR-034 | FR-016 | BR-001 | Question type selection | create.html | TC-023, TC-074 | PARTIAL |
| TR-035 | FR-017 | BR-014 | Quiz validation | create(), validate_fields() | TC-008–012, TC-017 | PARTIAL |
| TR-036 | FR-018 | BR-001 | Store valid quizzes | quizzes, questions | TC-002, TC-020–023 | PASS |

### 9.3 Multiple-Choice Questions

| Trace ID | FR ID | BR ID | Requirement | Technical Component | Test Cases | Verification |
|---|---|---|---|---|---|---|
| TR-037 | FR-019 | BR-002 | Four MCQ options | create() | TC-002, TC-011 | PARTIAL |
| TR-038 | FR-020 | BR-002 | A–D option identifiers | create.html, take_quiz.html | TC-003 | PARTIAL |
| TR-039 | FR-021 | BR-002 | Single correct option | create() | TC-002 | PARTIAL |
| TR-040 | FR-022 | BR-014 | Reject duplicate options | create() | TC-010 | PASS |
| TR-041 | FR-023 | BR-014 | Required option validation | create() | TC-011 | PASS |
| TR-042 | FR-024 | BR-002 | Store correct answer | questions | TC-002, TC-003 | PARTIAL |
| TR-043 | FR-025 | BR-002 | Selectable answer options | take_quiz.html | TC-003 | PARTIAL |

### 9.4 Theoretical Questions

| Trace ID | FR ID | BR ID | Requirement | Technical Component | Test Cases | Verification |
|---|---|---|---|---|---|---|
| TR-044 | FR-026 | BR-003 | Create theory questions | create() | TC-004, TC-018 | PARTIAL |
| TR-045 | FR-027 | BR-003 | Expected answer entry | create.html | TC-049, TC-050 | PASS |
| TR-046 | FR-028 | BR-005 | Configure keywords | create() | TC-004, TC-012 | PARTIAL |
| TR-047 | FR-029 | BR-005 | Comma-separated keywords | create() | TC-004, TC-065 | PASS |
| TR-048 | FR-030 | BR-014 | Reject missing keywords | create() | TC-012 | PASS |
| TR-049 | FR-031 | BR-003 | Written response entry | take_quiz.html | TC-004, TC-018 | PARTIAL |
| TR-050 | FR-032 | BR-009 | Store written responses | attempt_answers | TC-028 | PASS |
| TR-051 | FR-033 | BR-010 | Expected answer review | attempt_detail() | TC-029 | PARTIAL |

### 9.5 Quiz Library

| Trace ID | FR ID | BR ID | Requirement | Technical Component | Test Cases | Verification |
|---|---|---|---|---|---|---|
| TR-052 | FR-034 | BR-008 | Display available quizzes | quiz_list() | TC-006 | PARTIAL |
| TR-053 | FR-035 | BR-008 | Display quiz titles | quiz_list.html | TC-006 | PARTIAL |
| TR-054 | FR-036 | BR-008 | Display question count | quiz_list() | Not defined | PENDING |
| TR-055 | FR-037 | BR-008 | Select quiz | quiz_list.html | Not defined | PENDING |
| TR-056 | FR-038 | BR-008 | Retrieve quiz questions | take_quiz() | TC-015 | PENDING |
| TR-057 | FR-039 | BR-008 | Empty library message | quiz_list.html | TC-039 | PASS |

---

### 9.6 Assessment Participation

| Trace ID | FR ID | BR ID | Requirement | Technical Component | Test Cases | Verification |
|---|---|---|---|---|---|---|
| TR-058 | FR-040 | BR-009 | Participant name entry | take_quiz.html | TC-003 | PARTIAL |
| TR-059 | FR-041 | BR-014 | Reject blank names | submit_created_quiz() | TC-013, TC-014 | PASS |
| TR-060 | FR-042 | BR-013 | Display assessment title | take_quiz.html | Not defined | PENDING |
| TR-061 | FR-043 | BR-013 | Display assessment questions | take_quiz.html | Not defined | PENDING |
| TR-062 | FR-044 | BR-002, BR-003 | Appropriate answer controls | take_quiz.html | TC-023 | PARTIAL |
| TR-063 | FR-045 | BR-009 | Submit responses | submit_created_quiz() | TC-003, TC-004 | PASS |
| TR-064 | FR-046 | BR-009 | Associate responses with quiz | attempts | TC-028 | PASS |
| TR-065 | FR-047 | BR-009 | Associate participant name | attempts | TC-003 | PARTIAL |

### 9.7 Automated Evaluation and Scoring

| Trace ID | FR ID | BR ID | Requirement | Technical Component | Test Cases | Verification |
|---|---|---|---|---|---|---|
| TR-066 | FR-048 | BR-004, BR-005 | Identify question type | submit_created_quiz() | TC-003, TC-004 | PARTIAL |
| TR-067 | FR-049 | BR-004 | Compare MCQ answers | submit_created_quiz() | TC-003, TC-025 | PASS |
| TR-068 | FR-050 | BR-005 | Retrieve keywords | questions | TC-004 | PARTIAL |
| TR-069 | FR-051 | BR-005 | Keyword matching | grade_theory() | TC-004, TC-018, TC-056–070 | PASS |
| TR-070 | FR-052 | BR-005 | Calculate matching proportion | grade_theory() | TC-056–061 | PASS |
| TR-071 | FR-053 | BR-005 | Apply 60% threshold | grade_theory() | TC-004, TC-018, TC-058–059, TC-070 | PASS |
| TR-072 | FR-054 | BR-006 | Award one mark | submit_created_quiz() | TC-003, TC-004 | PASS |
| TR-073 | FR-055 | BR-006 | Award zero marks | submit_created_quiz() | TC-018, TC-025 | PASS |
| TR-074 | FR-056 | BR-006 | Calculate total score | submit_created_quiz() | TC-003, TC-024–026 | PASS |
| TR-075 | FR-057 | BR-006 | Determine maximum score | submit_created_quiz() | TC-024 | PASS |
| TR-076 | FR-058 | BR-009 | Record question outcomes | attempt_answers | TC-028, TC-029 | PASS |

### 9.8 Results Management

| Trace ID | FR ID | BR ID | Requirement | Technical Component | Test Cases | Verification |
|---|---|---|---|---|---|---|
| TR-077 | FR-059 | BR-007 | Display calculated score | result.html | TC-003 | PASS |
| TR-078 | FR-060 | BR-007 | Display maximum score | result.html | TC-024 | PASS |
| TR-079 | FR-061 | BR-009 | Record assessment attempts | attempts | TC-003 | PASS |
| TR-080 | FR-062 | BR-009 | Record timestamps | attempts | TC-035 | PASS |
| TR-081 | FR-063 | BR-012 | Display recorded attempts | view_results() | TC-007 | PARTIAL |
| TR-082 | FR-064 | BR-012 | Display participant names | results.html | TC-097 | PASS (Local) |
| TR-083 | FR-065 | BR-012 | Display corresponding quiz title | results.html | TC-097 | PASS (Local) |
| TR-084 | FR-066 | BR-012 | Display recorded scores | results.html | TC-097 | PASS (Local) |
| TR-085 | FR-067 | BR-010 | Access attempt details | results.html | TC-029 | PASS |
| TR-086 | FR-068 | BR-012 | Display IST timestamps | view_results(), attempt_detail() | TC-035 | PASS |

### 9.9 Individual Assessment Reports

| Trace ID | FR ID | BR ID | Requirement | Technical Component | Test Cases | Verification |
|---|---|---|---|---|---|---|
| TR-087 | FR-069 | BR-010 | Retrieve attempt details | attempt_detail() | TC-016, TC-029 | PASS |
| TR-088 | FR-070 | BR-010 | Display assessment questions | attempt_detail.html | TC-029 | PASS |
| TR-089 | FR-071 | BR-010 | Display submitted responses | attempt_detail.html | TC-028, TC-029 | PASS |
| TR-090 | FR-072 | BR-010 | Display reference answers | attempt_detail.html | TC-029 | PARTIAL |
| TR-091 | FR-073 | BR-010 | Display evaluation outcomes | attempt_detail.html | TC-029 | PASS |
| TR-092 | FR-074 | BR-010 | Display overall score | attempt_detail.html | TC-029 | PASS |

### 9.10 Dashboard and Analytics

| Trace ID | FR ID | BR ID | Requirement | Technical Component | Test Cases | Verification |
|---|---|---|---|---|---|---|
| TR-093 | FR-075 | BR-011 | Total quiz count | teacher_dashboard() | TC-030 | PASS |
| TR-094 | FR-076 | BR-011 | Total attempt count | teacher_dashboard() | TC-031 | PASS |
| TR-095 | FR-077 | BR-011 | Average percentage | teacher_dashboard() | TC-032 | PASS |
| TR-096 | FR-078 | BR-011 | Highest percentage | teacher_dashboard() | TC-033 | PASS |
| TR-097 | FR-079 | BR-011 | Lowest percentage | teacher_dashboard() | TC-034 | PASS |
| TR-098 | FR-080 | BR-011 | Quiz-specific statistics | teacher_dashboard() | TC-096 | PARTIAL |
| TR-099 | FR-081 | BR-011 | Per-quiz attempt count | teacher_dashboard() | Not defined | PENDING |
| TR-100 | FR-082 | BR-011 | Visual analytics | dashboard.html | Not defined | PENDING |

### 9.11 User Interface and Experience

| Trace ID | FR ID | BR ID | Requirement | Technical Component | Test Cases | Verification |
|---|---|---|---|---|---|---|
| TR-101 | FR-083 | BR-015 | Light theme | style.css | TC-037 | PASS |
| TR-102 | FR-084 | BR-015 | Dark theme | style.css | TC-036 | PASS |
| TR-103 | FR-085 | BR-015 | Theme switching | script.js | TC-036, TC-037 | PASS |
| TR-104 | FR-086 | BR-015 | Theme persistence | localStorage | TC-038 | PASS |
| TR-105 | FR-087 | BR-013 | Interaction feedback | script.js, style.css | Not defined | PENDING |
| TR-106 | FR-088 | BR-014 | Validation feedback | problem(), HTML forms | TC-008–014 | PARTIAL |

### 9.12 Security enhancements and planned functions

| Trace ID | FR ID | BR ID | Requirement | Component | Test Cases | Implementation |
|---|---|---|---|---|---|---|
| TR-107 | FR-089 | BR-018 | User registration | User management | Not defined | Planned |
| TR-108 | FR-090 | BR-018 | Secure authentication | app/security.py: shared teacher access | TC-078 | Partially Implemented |
| TR-109 | FR-091 | BR-018 | Role-based access | app/security.py: shared teacher access | TC-078 | Partially Implemented |
| TR-110 | FR-092 | BR-018 | Assessment ownership | Ownership validation | Not defined | Planned |
| TR-111 | FR-093 | BR-018 | Results privacy | app/security.py: shared teacher access | TC-078 | Partially Implemented |
| TR-112 | FR-094 | BR-001 | Quiz editing | Quiz management | Not defined | Planned |
| TR-113 | FR-095 | BR-008 | Quiz deletion | Quiz management | Not defined | Planned |
| TR-114 | FR-096 | BR-001 | Assessment duration | Timer module | Not defined | Planned |
| TR-115 | FR-097 | BR-001 | Assessment scheduling | Scheduling module | Not defined | Planned |
| TR-116 | FR-098 | BR-001 | Question randomisation | Question management | Not defined | Planned |
| TR-117 | FR-099 | BR-001 | Configurable question limits | Quiz configuration | Not defined | Planned |
| TR-118 | FR-100 | BR-006 | Custom marking schemes | Scoring engine | Not defined | Planned |
| TR-119 | FR-101 | BR-006 | Partial marking | Scoring engine | Not defined | Planned |
| TR-120 | FR-102 | BR-010 | Report exports | Export module | Not defined | Planned |
| TR-121 | FR-103 | BR-007 | Automated notifications | Notification service | Not defined | Planned |
| TR-122 | FR-104 | BR-005 | Context-aware evaluation | Intelligent evaluation engine | Not defined | Planned |
| TR-123 | FR-105 | BR-018 | Administrative management | Administration module | Not defined | Planned |

### 9.13 Functional Requirements Coverage Summary

| Category | Requirement Count |
|---|---:|
| Navigation and Homepage | 6 |
| Quiz Creation | 12 |
| Multiple-Choice Questions | 7 |
| Theoretical Questions | 8 |
| Quiz Library | 6 |
| Assessment Participation | 8 |
| Automated Evaluation and Scoring | 11 |
| Results Management | 10 |
| Individual Assessment Reports | 6 |
| Dashboard and Analytics | 8 |
| User Interface and Experience | 6 |
| Security enhancements and planned functions | 17 |
| **Total** | **105** |

### 9.14 Implementation Summary

| Metric | Value |
|---|---:|
| Total Functional Requirements | 105 |
| Requirements Marked Implemented | 88 |
| Partially implemented | 3 |
| Planned | 14 |
| Requirements Mapped | 105 |
| Mapping Coverage | 100% |
| Fully implemented share (88/105, partial excluded) | 83.81% |

### 9.15 Traceability Limitations

- Mapping coverage does not represent testing coverage.
- The original 88 implemented functions are retained; security changes await PRD reconciliation.
- Verification statuses remain subject to evidence review.
- Requirements without dedicated test cases require
  additional test case preparation.
- Planned technical components are proposed solutions
  and do not represent existing application components.
- Business requirement associations are preliminary
  and remain subject to stakeholder review.
- Planned requirements have not been verified.

---

## 10. Non-Functional Requirements Traceability Matrix

### 10.1 Performance Requirements

| Trace ID | NFR ID | Requirement | Target | Test Cases | RTM Status |
|---|---|---|---|---|---|
| TR-124 | NFR-001 | Homepage response | P95 ≤ 3s | TC-091, TC-099 | Validated (Local) |
| TR-125 | NFR-002 | Quiz Library response | P95 ≤ 3s | TC-099 | Validated (Local) |
| TR-126 | NFR-003 | Quiz creation processing | P95 ≤ 3s | Not defined | Pending Validation |
| TR-127 | NFR-004 | Submission processing | P95 ≤ 2s | TC-098 | Validated (Local) |
| TR-128 | NFR-005 | Results retrieval | P95 ≤ 3s | TC-097, TC-099 | Validated (Local) |
| TR-129 | NFR-006 | Dashboard retrieval | P95 ≤ 3s | TC-096, TC-099 | Validated (Local) |
| TR-130 | NFR-007 | Concurrent capacity | 50 participants | TC-094 | Validated (Local) |
| TR-131 | NFR-008 | Request success rate | ≥ 99% | TC-092–094 | Validated (Local) |

### 10.2 Scalability Requirements

| Trace ID | NFR ID | Requirement | Technical Component | Test Cases | RTM Status |
|---|---|---|---|---|---|
| TR-132 | NFR-009 | Progressive concurrent workloads | Flask, SQLite | TC-092–094 | Validated (Local) |
| TR-133 | NFR-010 | 1000 recorded attempts | SQLite | TC-096, TC-097 | Validated (Local) |
| TR-134 | NFR-011 | Database scalability | Managed relational database | Not defined | Planned |
| TR-135 | NFR-012 | Infrastructure scalability | Cloud infrastructure | Not defined | Planned |
| TR-136 | NFR-013 | Concurrent response integrity | Database transactions | TC-095, TC-100 | Validated (Local) |

### 10.3 Reliability Requirements

| Trace ID | NFR ID | Requirement | Technical Component | Test Cases | RTM Status |
|---|---|---|---|---|---|
| TR-137 | NFR-014 | Monthly availability ≥ 99% | Hosting infrastructure | Not defined | Pending Validation |
| TR-138 | NFR-015 | Scoring consistency | Evaluation logic | TC-024–026, TC-056–070 | Validated (Scoped) |
| TR-139 | NFR-016 | Response integrity | SQLite transactions | TC-028, TC-095 | Validated (Scoped) |
| TR-140 | NFR-017 | Invalid input handling | validate_fields() | TC-008–017, TC-041–055 | Validated (Scoped) |
| TR-141 | NFR-018 | Database failure handling | Database operations | Not defined | Pending Validation |
| TR-142 | NFR-019 | Duplicate submission protection | script.js | Not defined | Partially Implemented |
| TR-143 | NFR-020 | Data recovery | Backup infrastructure | Not defined | Planned |

### 10.4 Security Requirements

| Trace ID | NFR ID | Requirement | Technical Component | Test Cases | RTM Status |
|---|---|---|---|---|---|
| TR-144 | NFR-021 | Authentication | app/security.py | TC-078 | Partially Implemented |
| TR-145 | NFR-022 | Authorisation | app/security.py | TC-078 | Partially Implemented |
| TR-146 | NFR-023 | Password protection | Password hashing | Not defined | Planned |
| TR-147 | NFR-024 | HTTPS enforcement | Hosting configuration | Not defined | Pending Validation |
| TR-148 | NFR-025 | Server-side input validation | validate_fields(), routes | TC-008–017, TC-073–077 | Partially Implemented |
| TR-149 | NFR-026 | Database query security | Parameterised SQL | TC-071 | Validated (Scoped) |
| TR-150 | NFR-027 | XSS protection | Jinja2 output encoding | TC-072 | Validated (Scoped) |
| TR-151 | NFR-028 | CSRF protection | Anti-CSRF tokens | TC-079 | Implemented |
| TR-152 | NFR-029 | Session management | app/security.py | TC-079 (indirect) | Partially Implemented |
| TR-153 | NFR-030 | Sensitive information protection | app/security.py | TC-078, TC-080 | Partially Implemented |
| TR-154 | NFR-031 | Error confidentiality | Error handlers | Not defined | Pending Validation |
| TR-155 | NFR-032 | Audit logging | Security event logging | Not defined | Planned |

### 10.5 Usability Requirements

| Trace ID | NFR ID | Requirement | Target | Test Cases | RTM Status |
|---|---|---|---|---|---|
| TR-156 | NFR-033 | Navigation usability | ≥ 90% task completion | Not defined | Pending Validation |
| TR-157 | NFR-034 | Quiz creation usability | ≥ 95% task completion | Not defined | Pending Validation |
| TR-158 | NFR-035 | User satisfaction | ≥ 4/5 | Not defined | Pending Validation |
| TR-159 | NFR-036 | Interface consistency | Consistent visual conventions | Not defined | Pending Validation |
| TR-160 | NFR-037 | Validation feedback | Clear error messages | TC-008–014 | Partial Evidence |
| TR-161 | NFR-038 | Theme readability | Readable light and dark themes | TC-036, TC-037 | Partial Evidence |
| TR-162 | NFR-039 | Participation usability | ≥ 90% task completion | Not defined | Pending Validation |

### 10.6 Compatibility Requirements

| Trace ID | NFR ID | Requirement | Target Environment | Test Cases | RTM Status |
|---|---|---|---|---|---|
| TR-163 | NFR-040 | Chrome compatibility | Latest stable Chrome | TC-081 | Partial Evidence |
| TR-164 | NFR-041 | Edge compatibility | Latest stable Edge | TC-082 | Validated (Scoped) |
| TR-165 | NFR-042 | Firefox compatibility | Latest stable Firefox | TC-083 | Validated (Scoped) |
| TR-166 | NFR-043 | Safari compatibility | Latest stable Safari | TC-084 | Partial Evidence |
| TR-167 | NFR-044 | Mobile compatibility | 360px and 390px | TC-085, TC-086 | Partial Evidence |
| TR-168 | NFR-045 | Tablet compatibility | 768px | TC-087 | Partial Evidence |
| TR-169 | NFR-046 | Desktop compatibility | 1366px and 1920px | TC-088 | Partial Evidence |

### 10.7 Accessibility Requirements

| Trace ID | NFR ID | Requirement | Target | Test Cases | RTM Status |
|---|---|---|---|---|---|
| TR-170 | NFR-047 | Keyboard navigation | Mouse-independent workflows | TC-090 | Validated (Scoped) |
| TR-171 | NFR-048 | Text contrast | WCAG 2.2 AA | Not defined | Pending Validation |
| TR-172 | NFR-049 | Form accessibility | Associated labels | Not defined | Pending Validation |
| TR-173 | NFR-050 | Focus visibility | Visible keyboard focus | TC-090 | Partial Evidence |
| TR-174 | NFR-051 | Screen reader support | Accessible names and structure | Not defined | Pending Validation |
| TR-175 | NFR-052 | Text resizing | 200% text zoom | TC-089 | Validated (Scoped) |

### 10.8 Maintainability Requirements

| Trace ID | NFR ID | Requirement | Evidence or Component | RTM Status |
|---|---|---|---|---|
| TR-176 | NFR-053 | Source code management | Git repository and commit history | Implemented |
| TR-177 | NFR-054 | Remote repository | GitHub repository | Implemented |
| TR-178 | NFR-055 | Dependency management | requirements.txt | Implemented |
| TR-179 | NFR-056 | Automated testing | app/tests/test_app.py | Implemented |
| TR-180 | NFR-057 | Continuous integration | .github/workflows/ci.yml | Implemented |
| TR-181 | NFR-058 | Application documentation | docs/ | Implemented |
| TR-182 | NFR-059 | Requirement traceability | docs/RTM.md — review pending | Implemented |
| TR-183 | NFR-060 | Documented code review | Review and approval process | Planned |

### 10.9 Data Management Requirements

| Trace ID | NFR ID | Requirement | Technical Component | Test Cases | RTM Status |
|---|---|---|---|---|---|
| TR-184 | NFR-061 | Data integrity | SQLite relationships | TC-028, TC-100 | Partial Evidence |
| TR-185 | NFR-062 | Data persistence | Persistent cloud database | Not defined | Planned |
| TR-186 | NFR-063 | Scheduled backups | Backup scheduler | Not defined | Planned |
| TR-187 | NFR-064 | Data restoration | Recovery procedures | Not defined | Planned |
| TR-188 | NFR-065 | Data retention | Retention and deletion policy | Not defined | Planned |
| TR-189 | NFR-066 | Data minimisation | Data collection review | Not defined | Pending Validation |
| TR-190 | NFR-067 | Timestamp consistency | SQLite UTC and IST conversion | TC-035 | Validated (Scoped) |

### 10.10 Deployment and Operational Requirements

| Trace ID | NFR ID | Requirement | Evidence or Component | RTM Status |
|---|---|---|---|---|
| TR-191 | NFR-068 | Cloud deployment | Render hosted prototype | Implemented |
| TR-192 | NFR-069 | Deployment automation | Render deployment configuration | Implemented |
| TR-193 | NFR-070 | Production application server | Gunicorn WSGI server | Implemented |
| TR-194 | NFR-071 | Application monitoring | Monitoring infrastructure | Planned |
| TR-195 | NFR-072 | Deployment recovery | Rollback procedures | Planned |
| TR-196 | NFR-073 | Environment separation | Environment configuration | Planned |
| TR-197 | NFR-074 | Operational logging | Application and hosting logs | Partially Implemented |
| TR-198 | NFR-075 | Release validation | Release checklist | Planned |

### 10.11 Non-Functional Requirement Coverage Summary

| Category | Requirement Count |
|---|---:|
| Performance | 8 |
| Scalability | 5 |
| Reliability | 7 |
| Security | 12 |
| Usability | 7 |
| Compatibility | 7 |
| Accessibility | 6 |
| Maintainability | 8 |
| Data Management | 7 |
| Deployment and Operations | 8 |
| **Total** | **75** |

### 10.12 Non-Functional Requirement Status Summary

| Status | Count |
|---|---:|
| Validated (Local) | 10 |
| Pending Validation | 14 |
| Planned | 14 |
| Validated (Scoped) | 10 |
| Partially Implemented | 7 |
| Implemented | 11 |
| Partial Evidence | 9 |

| **Total** | **75** |

### 10.13 Non-Functional Traceability Observations

- All 75 non-functional requirements have been mapped.
- Status classifications reflect the PRD baseline and subsequent local validation evidence.
- Test case references indicate relevance, not necessarily
  complete verification of the specified target.
- Some requirements require dedicated additional tests.
- Selected performance and scalability targets passed local testing; production capacity remains unverified.
- TC-071 and TC-072 cover specific inputs only. Teacher authentication and POST token checks do not constitute a full security audit.
- Accessibility compliance has not been established.
- Infrastructure evidence requires operational review.
- Planned technical components are proposed solutions.
- NFR-059 has a draft matrix; approval remains pending.
- Mapping coverage does not establish operational readiness.

---

## 11. Overall Requirements Coverage Analysis

### 11.1 Consolidated Traceability Summary

| Requirement Category | Total | Mapped | Mapping Coverage |
|---|---:|---:|---:|
| Business Requirements | 18 | 18 | 100% |
| Functional Requirements | 105 | 105 | 100% |
| Non-Functional Requirements | 75 | 75 | 100% |
| **Total** | **198** | **198** | **100%** |

### 11.2 Traceability Record Distribution

| Record Range | Category | Count |
|---|---|---:|
| TR-001 to TR-018 | Business Requirements | 18 |
| TR-019 to TR-123 | Functional Requirements | 105 |
| TR-124 to TR-198 | Non-Functional Requirements | 75 |
| **Total** | | **198** |

### 11.3 Testing Summary

| Metric | Value |
|---|---|
| Documented Test Case Entries | 100 |
| Latest reported unit suite | 22 passed, 0 failed (earlier suite: 19) |
| PASS | 88 |
| PASS (Local) | 10 |
| PARTIAL | 2: TC-080 and TC-081 |
| FAIL / NOT EXECUTED | 0 / 0 |
| Code coverage | Not measured |

### Evidence and limits

The counts above reflect the reported inventory in [test-cases.md](test-cases.md), not a fresh run. Unit tests overlap with the inventory and are not added to it. The extended retest reported 53 passes, 4 partial and 13 manual cases before follow-up checks.

**Security.** Teacher credentials protect creation, dashboard, results and attempt details. Students can submit without a teacher account. TC-078 and TC-079 passed after the access and CSRF fixes. TC-080 remains partial: theory source was checked, but MCQ answer exposure still needs review. The shared teacher password does not provide per-user ownership.

**Compatibility.** Edge and Firefox workflows passed in tested environments. Safari evidence is from iPhone only. Android, iPhone, tablet, desktop, keyboard and 200% zoom checks do not certify exact viewport sizes or accessibility compliance. TC-081 remains partial because the desktop Chrome private login prompt disappeared before entry.

**Performance.** Before the security changes, local bursts of 10, 25 and 50 submissions completed 85/85 requests with P95 times of 0.243, 0.591 and 1.197 seconds respectively. A separate 1,000-attempt dataset contained 5,000 answers, not 1,000 concurrent users. The single-quiz dataset cannot establish correct grouping across quizzes (FR-080). Creation GET timing does not verify POST processing. Repeat the benchmarks with authentication and CSRF before applying them to the current build.

**Hosting.** Render returned temporary 429 and 502 responses. Access resumed, but previously visible records were missing. The cause remains unconfirmed. SQLite on ephemeral storage cannot guarantee retention across restarts or deployments. A local backup does not establish live recovery.

### 11.4 Coverage Calculation

Requirement Mapping Coverage =
(Mapped Requirements / Total Requirements) × 100

= (198 / 198) × 100

= 100%

This percentage represents requirement inventory mapping
only. It does not represent complete implementation,
test coverage or production readiness.

## 12. Gap Analysis

### 12.1 Identified Requirement Gaps

| Gap ID | Description | Priority | Status |
|---|---|---|---|
| GAP-001 | Local concurrency verified up to 50 users; maximum capacity unknown | High | Partially Resolved |
| GAP-002 | Persistent cloud storage unavailable | High | Open |
| GAP-003 | Shared teacher password only; individual accounts absent | High | Partially Resolved |
| GAP-004 | Role-based access control unavailable | High | Open |
| GAP-005 | POST token checks implemented; TC-079 passed | High | Resolved within tested scope |
| GAP-006 | Scheduled live backups unavailable | High | Open |
| GAP-007 | Recovery procedures unverified | High | Open |
| GAP-008 | Selected local benchmarks verified; remaining benchmarks pending | High | Partially Resolved |
| GAP-009 | Cross-browser testing incomplete | Medium | Open |
| GAP-010 | Accessibility testing incomplete | Medium | Open |
| GAP-011 | Automated test coverage incomplete | High | Open |
| GAP-012 | Server-side duplicate submission protection incomplete | High | Open |
| GAP-013 | Operational monitoring unavailable | Medium | Open |
| GAP-014 | Dedicated test cases missing for some requirements | Medium | Open |
| GAP-015 | Database foreign key enforcement not explicitly enabled | High | Open |
| GAP-016 | Excess question slots not explicitly rejected | Medium | Open |
| GAP-017 | Semantic theoretical answer evaluation unavailable | Low | Future Enhancement |
| GAP-018 | User story and acceptance criteria mapping incomplete | Medium | Open |

### 12.2 Recommended Corrective Actions

| Action ID | Recommended Action | Related Gap |
|---|---|---|
| CA-001 | Local load testing completed; extend performance validation | GAP-001, GAP-008 |
| CA-002 | Introduce persistent database storage | GAP-002 |
| CA-003 | Implement secure identity management | GAP-003 |
| CA-004 | Implement server-side authorisation | GAP-004 |
| CA-005 | Retain CSRF regression checks on all POST forms | GAP-005 |
| CA-006 | Establish backup and restoration procedures | GAP-006, GAP-007 |
| CA-007 | Retest Chrome private login and desktop Safari | GAP-009 |
| CA-008 | Conduct accessibility assessment | GAP-010 |
| CA-009 | Expand automated test coverage | GAP-011, GAP-014 |
| CA-010 | Implement submission idempotency | GAP-012 |
| CA-011 | Introduce operational monitoring | GAP-013 |
| CA-012 | Enable and verify foreign key enforcement | GAP-015 |
| CA-013 | Improve question limit validation | GAP-016 |
| CA-014 | Investigate context-aware evaluation | GAP-017 |
| CA-015 | Extend user story and acceptance criteria mapping | GAP-018 |

## 13. Requirement Change Management

### 13.1 Change Management Procedure

1. Identify the proposed requirement change.
2. Document the reason for the change.
3. Identify affected requirement identifiers.
4. Perform technical impact analysis.
5. Identify affected test cases.
6. Obtain applicable review and approval.
7. Implement the approved change.
8. Execute regression testing.
9. Update relevant documentation.
10. Update the traceability matrix.
11. Commit approved changes through Git.

### 13.2 Change Register

| Change ID | Description | Status |
|---|---|---|
| CHG-001 | Initial traceability matrix preparation | Draft Prepared |
| CHG-002 | Local performance and concurrency validation | Completed |
| CHG-003 | Dashboard and response accuracy verification | Completed |
| CHG-004 | Performance-related traceability updates | Draft Updated |
| CHG-005 | Reconciled security, test outcomes and hosting limitations | Pending review |

## 14. Traceability Maintenance

The RTM should be updated whenever:

- A requirement is introduced.
- A requirement is modified.
- A requirement is removed.
- A feature is implemented.
- A test case is introduced.
- A test result changes.
- A defect is identified or resolved.
- A deployment configuration changes.
- A release is prepared.

## 15. Traceability Limitations

- Requirement mapping is based on the documented baseline.
- Some mappings require independent technical review.
- Test case references do not guarantee complete coverage.
- Planned functionality is not treated as implemented.
- No stakeholder approval is assumed.
- Production readiness has not been established.
- User story and acceptance criteria traceability
  requires further expansion.
- Verification classifications are preliminary.
- Proposed corrective actions are not approved commitments.

## 16. Review and Approval

| Review Activity | Responsible Party | Status |
|---|---|---|
| Document Preparation | Prajit D. Sukumar | Draft Completed |
| Business Requirement Mapping | Project Developer | Draft Completed |
| Functional Requirement Mapping | Project Developer | Draft Completed |
| Non-Functional Requirement Mapping | Project Developer | Draft Completed |
| Traceability Validation | Project Developer | Pending |
| Technical Review | Assigned Reviewer | Pending |
| Quality Assurance Review | Assigned Reviewer | Pending |
| Final Approval | Authorized Reviewer | Pending |

## 17. Conclusion

The lessyouknow Requirements Traceability Matrix establishes
a structured relationship between business requirements,
functional requirements, non-functional requirements,
technical components and available test cases.

A total of 198 requirement records have been mapped
within the current documentation baseline.

The matrix provides a foundation for identifying
implementation gaps, planning verification activities,
supporting regression testing and managing future
application enhancements.

Further validation and independent review are required
before formal approval.

---

**End of Requirements Traceability Matrix**

## Feature extension — Bulk import and question allocation

The [feature traceability and validation matrix](bulk-import-allocation.md#5-validation-and-traceability) maps the additive requirements to 17 new executed tests. The 198 mapped requirements in the original RTM remain the initial baseline.
