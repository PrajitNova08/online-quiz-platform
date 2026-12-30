# Business Requirements Document (BRD)

# lessyouknow — Online Quiz Platform

**find out how much.**

---

## 1. Document Control

| Attribute | Details |
|-----------|---------|
| Document ID | EVALORA-BRD-001 |
| Project Name | lessyouknow |
| Project Title | Online Quiz Platform |
| Document Type | Business Requirements Document |
| Version | 1.1 |
| Document Status | Draft – Pending Review |
| Author | Prajit D. Sukumar |
| Created Date | 23 December 2026 |
| Last revised | 24 December 2026 |
| Deployment reference | `aac7493` (evidence spans builds) |
| Project Duration | 1 Week |
| Development Methodology | Agile-inspired Iterative Development |
| Deployment Approach | DevOps Practices |
| Document Format | Markdown (.md) |

### 1.1 Version History

| Version | Date | Author | Description | Status |
|---------|------|--------|-------------|--------|
| 1.0 | 23 December 2026 | Prajit D. Sukumar | Initial documentation of business requirements for the developed prototype | Draft |
| 1.1 | 24 December 2026 | Prajit D. Sukumar | Updated access controls, deployment risks and validation evidence | Pending review |

### 1.2 Document Purpose

The purpose of this Business Requirements Document (BRD) is to
define the business needs, objectives, scope, functional expectations,
constraints, risks and success criteria of lessyouknow, an online quiz
and assessment management platform.

This document provides a common understanding of the project's
business requirements among stakeholders, developers, reviewers
and potential end users.

It documents the requirements retrospectively based on the original
project brief and the capabilities of the developed prototype.

---

## Table of Contents

1. Document Control
2. Executive Summary
3. Business Background
4. Problem Statement
5. Business Objectives
6. Stakeholders
7. Project Scope
8. Business Requirements
9. Business Rules
10. Assumptions and Constraints
11. Risk Assessment and Mitigation
12. Success Criteria
13. Future Enhancements
14. Review and Approval

---

## 2. Executive Summary

lessyouknow is a web-based online assessment platform developed to
simplify quiz creation, assessment delivery, automated evaluation,
response tracking and result publication.

Traditional assessment processes often involve considerable manual
effort in preparing questions, evaluating responses, calculating
scores and maintaining performance records. These activities can
increase administrative workload, introduce calculation errors
and delay feedback to learners.

lessyouknow addresses these challenges by providing a centralized
platform where educators can create assessments, students can
participate in quizzes, and submitted responses can be evaluated
automatically using predefined evaluation rules.

The platform supports both Multiple Choice Questions (MCQs)
and theoretical questions through a keyword-based evaluation
mechanism.

### 2.1 Key Business Capabilities

- Centralized quiz creation and management.
- Support for objective and theoretical assessments.
- Automated response evaluation.
- Instant score calculation and result publication.
- Student response tracking.
- Detailed individual assessment reports.
- Performance analytics through a teacher dashboard.
- Web-based accessibility.

### 2.2 Expected Business Benefits

- Reduced manual assessment workload.
- Faster evaluation and feedback delivery.
- Improved consistency in rule-based evaluation.
- Reduced dependency on paper-based assessments.
- Improved visibility into student performance.
- Simplified assessment record management.
- Cost-effective implementation using free resources.

### 2.3 Project Overview

| Parameter | Description |
|-----------|-------------|
| Product Name | lessyouknow |
| Product Category | Online Assessment Platform |
| Industry Domain | Education Technology (EdTech) |
| Target Users | Educators and Students |
| Application Type | Web Application |
| Project Duration | One Week |
| Development Approach | Iterative and Incremental |
| Cost Constraint | Free Resources |
| Deployment Status | Deployed Prototype |

### 2.4 Current Limitations

The current version of lessyouknow is a functional prototype developed
within a one-week internship project timeline.

Theoretical answer evaluation is based on predefined keyword
matching rather than semantic understanding. The current version
does not implement authenticated user roles, guaranteed persistent
cloud storage or verified large-scale concurrent user support.

Use fictional data only. Render’s free service stores the SQLite file on temporary storage. Restarts and deployments can erase quizzes and attempts. Keep a separate copy of demonstration questions and recreate the quiz if needed.

These limitations must be addressed before production use with
real student information.

---

## 3. Business Background

Assessments are an essential component of educational institutions,
training organizations and professional development programs.
They help educators evaluate knowledge, measure learning outcomes
and identify areas requiring improvement.

Traditional assessment methods frequently involve manual question
preparation, answer sheet distribution, response evaluation,
score calculation and record maintenance.

Although digital assessment platforms are available, some solutions
may involve subscription costs, complex configurations or limited
support for automated evaluation of theoretical responses.

lessyouknow was developed as a cost-conscious prototype to demonstrate
how these assessment activities can be consolidated within a
single web-based application.

### 3.1 Existing Assessment Process

A typical manual assessment process involves the following steps:

1. Preparation of assessment questions.
2. Distribution of question papers.
3. Collection of student responses.
4. Manual evaluation of individual answers.
5. Calculation of total marks.
6. Preparation and publication of results.
7. Maintenance of assessment records.
8. Analysis of student performance.

### 3.2 Proposed Assessment Process

lessyouknow provides a digital alternative through the following workflow:

1. Educator signs in and creates an online quiz.
2. Educator defines questions and evaluation criteria.
3. The quiz becomes available in the Quiz Library.
4. Students access and attempt the quiz.
5. Students submit their responses.
6. The system automatically evaluates submitted answers.
7. Scores are calculated and displayed immediately.
8. Responses are recorded for subsequent review.
9. Performance statistics are presented through the dashboard.

---

## 4. Problem Statement

Manual assessment processes can introduce operational
inefficiencies, particularly when educators are responsible
for evaluating multiple student submissions.

The absence of centralized assessment management may also
make it difficult to maintain records, monitor performance
and provide timely feedback.

lessyouknow aims to address these challenges through a centralized,
automated and accessible online assessment platform.

### 4.1 Identified Business Problems

| Problem ID | Business Problem | Potential Impact |
|------------|------------------|------------------|
| BP-001 | Manual answer evaluation | Increased educator workload |
| BP-002 | Delayed result publication | Delayed student feedback |
| BP-003 | Manual score calculation | Risk of calculation errors |
| BP-004 | Decentralized assessment records | Difficulty retrieving historical results |
| BP-005 | Limited performance visibility | Difficulty identifying learning gaps |
| BP-006 | Manual theoretical answer evaluation | Increased evaluation time |
| BP-007 | Dependency on physical assessment resources | Additional operational costs |
| BP-008 | Inconsistent application of evaluation rules | Variation in assessment outcomes |

### 4.2 Business Need

There is a need for a simplified online assessment solution
that enables educators to create quizzes, automate supported
evaluation activities, track student responses and access
performance information through a centralized interface.

The solution should minimize manual intervention while
maintaining transparency in the evaluation process.

---

## 5. Business Objectives

The primary objective of lessyouknow is to simplify and automate
assessment management while improving the accessibility,
consistency and efficiency of the evaluation process.

### 5.1 Primary Business Objectives

| Objective ID | Business Objective | Priority |
|--------------|--------------------|----------|
| BO-001 | Simplify online quiz creation | High |
| BO-002 | Automate objective answer evaluation | High |
| BO-003 | Support rule-based theoretical answer evaluation | High |
| BO-004 | Provide immediate assessment results | High |
| BO-005 | Maintain centralized response records | High |
| BO-006 | Enable individual submission review | High |
| BO-007 | Provide performance analytics | Medium |
| BO-008 | Reduce manual administrative workload | High |
| BO-009 | Support web-based assessment accessibility | Medium |
| BO-010 | Minimize implementation costs | High |

### 5.2 Business Success Indicators

| Indicator ID | Success Indicator | Target |
|--------------|-------------------|--------|
| KPI-001 | Automated MCQ evaluation | All valid MCQ submissions evaluated automatically |
| KPI-002 | Theoretical answer evaluation | Consistent application of configured keyword rules |
| KPI-003 | Result availability | Display scores immediately after successful submission |
| KPI-004 | Response tracking | Record successfully submitted quiz attempts |
| KPI-005 | Assessment reporting | Provide individual answer-level reports |
| KPI-006 | Performance visibility | Display aggregate assessment statistics |
| KPI-007 | Development cost | Complete the prototype using free resources |
| KPI-008 | Project timeline | Deliver the prototype within one week |

### 5.3 Expected Business Outcomes

- Reduced dependency on manual evaluation.
- Faster assessment result publication.
- Improved consistency in scoring.
- Better accessibility to assessment information.
- Simplified monitoring of student performance.
- Improved organization of assessment records.
- Reduced administrative effort for educators.

The business objectives and success indicators represent
intended outcomes and evaluation targets. Quantitative
improvements in operational efficiency require further
validation through real-world usage and stakeholder feedback.

---

## 6. Stakeholders

Stakeholders are individuals or groups involved in the
development, evaluation, operation or usage of lessyouknow.

### 6.1 Stakeholder Identification

| Stakeholder ID | Stakeholder | Role | Responsibility |
|----------------|-------------|------|----------------|
| ST-001 | Project Supervisor | Reviewer | Review project deliverables and provide feedback |
| ST-002 | Developer | Implementation | Design, develop, test and document the application |
| ST-003 | Educators | Primary User | Create assessments and review student performance |
| ST-004 | Students | Primary User | Attempt assessments and receive results |
| ST-005 | Educational Institutions | Potential Beneficiary | Evaluate suitability for educational use |
| ST-006 | System Administrator | Future Operational Role | Maintain infrastructure and system availability |

### 6.2 Stakeholder Expectations

| Stakeholder | Expected Outcome |
|-------------|------------------|
| Project Supervisor | Functional and documented prototype |
| Developer | Maintainable and testable application |
| Educators | Simplified assessment creation and evaluation |
| Students | Accessible assessments and immediate feedback |
| Educational Institutions | Cost-effective assessment management |
| System Administrator | Reliable and maintainable infrastructure |

### 6.3 Stakeholder Considerations

The stakeholder roles represent intended business
responsibilities and potential usage scenarios.

The teacher signs in with a shared credential. Students can attempt quizzes without signing in. A submitted name does not verify identity, and teachers cannot restrict records to their own quizzes.



Stakeholder expectations are subject to further validation
and review.

---

## 7. Project Scope

The project scope defines the functional boundaries,
deliverables and exclusions of the lessyouknow prototype.

### 7.1 In-Scope Features

The following capabilities are included in the current
prototype:

- Online quiz creation.
- Quiz title and question configuration.
- Support for multiple-choice questions.
- Support for theoretical questions.
- Teacher-defined keyword configuration.
- Automated response evaluation.
- Automatic score calculation.
- Instant result publication.
- Quiz Library management and access.
- Student name-based attempt identification.
- Response recording in a database.
- Individual assessment reports.
- Teacher performance dashboard.
- Aggregate performance statistics.
- Light and dark mode support.
- Web-based application deployment.
- Automated testing and continuous integration.
- Shared teacher authentication for quiz creation, dashboard, results and individual reports.
- Cross-site request forgery (CSRF) checks on form submissions.

### 7.2 Out-of-Scope Features

The following capabilities are excluded from the current
prototype and may be considered for future development:

- Individual accounts, registration and student authentication.
- Role-based access control.
- Artificial intelligence-based semantic evaluation.
- Automated plagiarism detection.
- Online examination proctoring.
- Webcam-based monitoring.
- Timed assessments.
- Question randomization.
- Negative marking.
- Partial marking.
- Unlimited questions per assessment.
- PDF and Excel result export.
- Email and SMS notifications.
- Native mobile applications.
- Guaranteed persistent cloud database storage.
- High-availability infrastructure.
- Verified large-scale concurrent user support.
- Integration with external learning management systems.

### 7.3 Project Deliverables

| Deliverable ID | Deliverable | Status |
|----------------|-------------|--------|
| DEL-001 | Functional web application | Completed |
| DEL-002 | Quiz creation module | Completed |
| DEL-003 | Automated evaluation module | Completed |
| DEL-004 | Quiz Library | Completed |
| DEL-005 | Results management module | Completed |
| DEL-006 | Performance dashboard | Completed |
| DEL-007 | Database implementation | Completed |
| DEL-008 | Source code repository | Completed |
| DEL-009 | Automated unit testing | Completed |
| DEL-010 | Cloud deployment | Completed |
| DEL-011 | Continuous integration | Completed |
| DEL-012 | Business Requirements Document | Draft Prepared |
| DEL-013 | Product Requirements Document | Draft Prepared |
| DEL-014 | Technical Requirements Document | Draft Prepared |
| DEL-015 | Requirements Traceability Matrix | Draft Prepared |
| DEL-016 | Performance and load testing | Completed (Local) |

### 7.4 Project Boundaries

The current release is intended for demonstration,
learning and functional validation purposes.

The prototype is not intended for production use,
high-stakes examinations or processing sensitive
student information without additional security,
privacy, storage and scalability improvements.

---

## 8. Business Requirements

Business requirements define the capabilities that
lessyouknow must provide to address identified business
problems and achieve project objectives.

Each requirement is assigned a unique identifier
to support documentation, validation and traceability.

### 8.1 Requirement Priority Classification

| Priority | Description |
|----------|-------------|
| High | Essential to the core assessment workflow |
| Medium | Important supporting business capability |
| Low | Optional enhancement or convenience feature |

### 8.2 Business Requirements Register

| Requirement ID | Business Requirement | Priority | Status |
|----------------|----------------------|----------|--------|
| BR-001 | Enable educators to create online assessments | High | Implemented |
| BR-002 | Support multiple-choice assessments | High | Implemented |
| BR-003 | Support theoretical assessments | High | Implemented |
| BR-004 | Automatically evaluate objective answers | High | Implemented |
| BR-005 | Evaluate theoretical answers using predefined keyword rules | High | Implemented |
| BR-006 | Calculate assessment scores automatically | High | Implemented |
| BR-007 | Publish results immediately after successful submission | High | Implemented |
| BR-008 | Maintain a centralized library of available quizzes | High | Implemented |
| BR-009 | Record student responses for review | High | Implemented |
| BR-010 | Provide individual assessment reports | High | Implemented |
| BR-011 | Provide aggregate performance analytics | Medium | Implemented |
| BR-012 | Allow educators to review historical attempts while records remain available | High | Implemented |
| BR-013 | Provide browser-based assessment access | High | Implemented |
| BR-014 | Validate mandatory assessment inputs | High | Implemented |
| BR-015 | Support light and dark display preferences | Low | Implemented |
| BR-016 | Support simultaneous assessment participation | High | Validated (Local) |
| BR-017 | Provide durable cloud-based assessment storage | High | Future Enhancement |
| BR-018 | Protect assessment information through access control | High | Partially Implemented |

### 8.3 Business Requirement Traceability

| Business Problem | Business Objective | Related Requirements |
|------------------|--------------------|----------------------|
| BP-001 | BO-002 | BR-004, BR-006 |
| BP-002 | BO-004 | BR-007 |
| BP-003 | BO-002 | BR-006 |
| BP-004 | BO-005 | BR-008, BR-009, BR-012, BR-017 |
| BP-005 | BO-007 | BR-010, BR-011 |
| BP-006 | BO-003 | BR-003, BR-005 |
| BP-007 | BO-009 | BR-013 |
| BP-008 | BO-003 | BR-004, BR-005, BR-014 |

### 8.4 Requirement Status Definitions

| Status | Description |
|--------|-------------|
| Implemented | Capability exists in the current prototype |
| Validated (Local) | Submission bursts passed locally before security changes. Hosted capacity remains unverified. |
| Partially Implemented | Shared teacher access exists without individual permissions. |
| Future Enhancement | Capability proposed for a subsequent release |
| Planned | Activity identified but not yet completed |

Implementation status does not constitute formal
stakeholder acceptance or production readiness.

---

## 9. Business Rules

Business rules define the conditions, restrictions and
evaluation policies governing the operation of lessyouknow.

### 9.1 Quiz Creation Rules

| Rule ID | Business Rule |
|---------|---------------|
| BL-001 | Every quiz must contain a valid title. |
| BL-002 | Each quiz must contain a minimum of one question. |
| BL-003 | Each quiz may contain a maximum of five questions in the current prototype. |
| BL-004 | Every multiple-choice question must contain four distinct options. |
| BL-005 | Every multiple-choice question must have one correct answer. |
| BL-006 | Every theoretical question must contain teacher-defined evaluation keywords. |
| BL-007 | Blank quiz titles must not be accepted. |

### 9.2 Assessment Rules

| Rule ID | Business Rule |
|---------|---------------|
| BL-008 | Students must provide a non-blank name before submitting an assessment. |
| BL-009 | Submitted answers must be associated with the corresponding quiz attempt. |
| BL-010 | Each successful submission must generate an assessment result. |
| BL-011 | Multiple attempts may be recorded independently. |

### 9.3 Evaluation Rules

| Rule ID | Business Rule |
|---------|---------------|
| BL-012 | Each correctly answered question carries one mark. |
| BL-013 | Incorrect answers receive zero marks. |
| BL-014 | Negative marking is not applicable. |
| BL-015 | Partial marking is not applicable. |
| BL-016 | MCQ evaluation must compare the selected option against the configured correct answer. |
| BL-017 | Theoretical evaluation must use teacher-defined keywords. |
| BL-018 | A minimum keyword match of 60% is required for a theoretical answer to receive a mark. |
| BL-019 | The maximum assessment score equals the total number of questions. |
| BL-020 | Expected theoretical answers serve as reference material for review. |

### 9.4 Theoretical Evaluation Formula

Keyword Match Percentage =

(Distinct configured keywords matched / Total distinct configured keywords) × 100

| Keyword Match | Assessment Decision |
|---------------|---------------------|
| Greater than or equal to 60% | Correct |
| Less than 60% | Incorrect |

Example:

- Total configured keywords: 5
- Matched keywords: 3
- Keyword match percentage: 60%
- Awarded marks: 1

Keyword matching evaluates the presence of predefined
terms and does not establish semantic correctness,
conceptual understanding or factual accuracy.

### 9.5 Reporting Rules

| Rule ID | Business Rule |
|---------|---------------|
| BL-021 | Successfully submitted assessments must generate a score. |
| BL-022 | Assessment responses must be recorded for review. |
| BL-023 | Individual reports must display answer-level evaluation information. |
| BL-024 | Dashboard statistics must be calculated using available assessment records. |
| BL-025 | Assessment results must be associated with the corresponding quiz and submitted student name. |

---

## 10. Assumptions and Constraints

### 10.1 Business Assumptions

| ID | Assumption |
|----|------------|
| AS-001 | Users have access to an internet-enabled device. |
| AS-002 | Users possess basic web browsing knowledge. |
| AS-003 | Educators provide accurate questions and correct answers. |
| AS-004 | Educators configure meaningful evaluation keywords. |
| AS-005 | Students provide an appropriate identification name. |
| AS-006 | The prototype is used for demonstration and functional evaluation. |
| AS-007 | Required free development resources remain available during the project period. |

### 10.2 Project Constraints

| ID | Constraint | Description |
|----|------------|-------------|
| CON-001 | Time | One-week development timeline |
| CON-002 | Budget | Free development and deployment resources |
| CON-003 | Team Size | Individual project development |
| CON-004 | Question Limit | Maximum five questions per quiz |
| CON-005 | Evaluation Method | Rule-based keyword matching |
| CON-006 | Database | SQLite-based local database storage |
| CON-007 | Hosting | Free-tier cloud hosting limitations |
| CON-008 | Authentication | Shared teacher credential; no individual accounts |
| CON-009 | Scalability | Local bursts tested up to 50 submissions; maximum capacity unknown |
| CON-010 | Data Persistence | Cloud database records may be lost during service lifecycle events |
| CON-011 | Privacy | Fictional assessment data only |
| CON-012 | Availability | Free hosting may introduce cold-start delays |

### 10.3 External Dependencies

- Internet connectivity.
- Web browser availability.
- Python runtime environment.
- Flask web framework.
- SQLite database engine.
- Git version control.
- GitHub repository services.
- GitHub Actions.
- Render cloud hosting services.

---

## 11. Risk Assessment and Mitigation

Risk assessment identifies potential events that may
affect the functionality, reliability, security or
successful delivery of the application.

The following risk ratings are preliminary qualitative
assessments and are subject to stakeholder review.

### 11.1 Risk Register

| Risk ID | Risk Description | Impact | Likelihood | Proposed Mitigation |
|---------|------------------|--------|------------|---------------------|
| R-001 | Loss of stored assessment data | High | High | Implement persistent database storage and backups |
| R-002 | Unauthorized access to assessment results | High | High | Protect the shared credential and introduce individual accounts and record-level permissions |
| R-003 | Incorrect theoretical evaluation | High | Medium | Implement teacher review and improved evaluation methods |
| R-004 | Application slowdown under concurrent usage | High | Medium | Repeat load tests with security enabled and assess sustained usage |
| R-005 | Cloud hosting downtime | Medium | Medium | Introduce availability monitoring |
| R-006 | Invalid assessment inputs | Medium | Medium | Maintain server-side input validation |
| R-007 | Incorrect keyword configuration | Medium | Medium | Introduce keyword validation and educator guidance |
| R-008 | Development timeline overrun | Medium | Medium | Prioritize essential requirements |
| R-009 | Software defects | High | Medium | Maintain automated and manual testing |
| R-010 | Database write contention | High | Medium | Evaluate migration to a production database |
| R-011 | Exposure of sensitive student information | High | High | Restrict prototype usage to fictional data |
| R-012 | Free-tier resource limitations | Medium | High | Evaluate infrastructure upgrades based on measured demand |

### 11.2 Risk Classification

| Classification | Description |
|----------------|-------------|
| High | Significant impact on business operations or data integrity |
| Medium | Noticeable impact requiring corrective action |
| Low | Minor impact with limited operational disruption |

### 11.3 Risk Management Strategy

The project adopts the following risk management principles:

- Early identification of functional limitations.
- Incremental development and testing.
- Source code version control.
- Automated regression testing.
- Deployment verification.
- Documentation of known limitations.
- Controlled performance testing.
- Continuous improvement based on stakeholder feedback.

---

## 12. Success Criteria

Project success is evaluated against defined functional,
operational and project delivery expectations.

### 12.1 Functional Success Criteria

| ID | Success Criterion | Acceptance Target |
|----|-------------------|-------------------|
| SC-001 | Quiz creation | Valid quizzes can be created successfully |
| SC-002 | Quiz accessibility | Created quizzes appear in the Quiz Library |
| SC-003 | MCQ evaluation | Correct and incorrect selections are scored according to the answer key |
| SC-004 | Theoretical evaluation | Configured keyword threshold is applied consistently |
| SC-005 | Score calculation | Awarded marks are calculated correctly |
| SC-006 | Result publication | Scores are displayed after successful submission |
| SC-007 | Response tracking | Successful attempts are recorded in the database |
| SC-008 | Individual reporting | Recorded answers can be reviewed individually |
| SC-009 | Dashboard analytics | Statistics reflect available assessment records |
| SC-010 | Input validation | Defined invalid inputs are rejected |

### 12.2 Operational Success Criteria

| ID | Success Criterion | Acceptance Target |
|----|-------------------|-------------------|
| SC-011 | Application deployment | Application accessible through a hosted URL |
| SC-012 | Version control | Source code maintained in a Git repository |
| SC-013 | Automated testing | All existing automated tests pass |
| SC-014 | Continuous integration | Automated tests execute successfully through GitHub Actions |
| SC-015 | Documentation | Required project documentation completed and reviewed |
| SC-016 | Performance assessment | Concurrent usage capacity measured through controlled testing |

### 12.3 Business Success Criteria

The prototype should demonstrate the ability to:

- Reduce manual scoring activities.
- Provide immediate assessment feedback.
- Centralize assessment information.
- Improve visibility into student performance.
- Support consistent application of evaluation rules.
- Demonstrate a cost-conscious assessment solution.

### 12.4 Success Validation

Success criteria must be validated through appropriate
evidence, including:

- Functional test results.
- Automated test reports.
- Application screenshots.
- Git commit history.
- Deployment records.
- Performance testing reports.
- Stakeholder review and feedback.

Successful prototype development does not constitute
production readiness or formal stakeholder acceptance.

### 12.5 Reported evidence as of 24 December 2026

| Area | Evidence | Remaining limitation |
|---|---|---|
| Functional coverage | The [test register](test-cases.md) records 88 passes, 10 local passes and 2 partial checks. | TC-080 needs an MCQ answer exposure check. TC-081 needs a Chrome private-window sign-in retest. |
| Regression testing | The latest reported unit run passed 22 of 22 tests. GitHub Actions passed for the merged changes. | Unit tests overlap with the register and do not increase its total. |
| Deployment | An Android submission and its report were checked across devices on Render. | The service later returned HTTP 502 and 429. Access resumed, but earlier records were no longer visible. The cause remains unconfirmed. |
| Simultaneous submissions | All 85 requests succeeded across local bursts of 10, 25 and 50. In the largest burst, the 95th percentile response time was 1.197 seconds. | These [local tests](performance-testing.md) preceded authentication and CSRF changes. They do not establish sustained or hosted capacity. |
| Record volume | Local reporting checks used 1,000 attempts with 5,000 answer records. | This measures stored volume, not 1,000 concurrent users or durable storage. |

The [traceability matrix](RTM.md) maps requirements to evidence. Before using real records, verify recovery after redeployment, test access boundaries with separate accounts and repeat load testing on the secured build. Stakeholder approval remains pending.

---

## 13. Future Enhancements

Future releases may expand the application based on
stakeholder feedback, technical feasibility, security
requirements and available resources.

### 13.1 Proposed Enhancement Register

| Enhancement ID | Feature | Priority |
|----------------|---------|----------|
| FE-001 | Individual account registration and authentication | High |
| FE-002 | Role-based access control | High |
| FE-003 | Persistent cloud database integration | High |
| FE-004 | Database backup and recovery | High |
| FE-005 | Configurable question limits | High |
| FE-006 | Semantic theoretical answer evaluation | Medium |
| FE-007 | Manual teacher evaluation and score override | High |
| FE-008 | Timed assessments | Medium |
| FE-009 | Question randomization | Medium |
| FE-010 | Negative and partial marking configuration | Medium |
| FE-011 | PDF and Excel report export | Medium |
| FE-012 | Email notifications | Low |
| FE-013 | Student performance history | High |
| FE-014 | Advanced performance analytics | Medium |
| FE-015 | Mobile application development | Low |
| FE-016 | Learning management system integration | Medium |
| FE-017 | Infrastructure scalability improvements | High |
| FE-018 | Application monitoring and logging | High |
| FE-019 | Accessibility improvements | High |
| FE-020 | Multilingual assessment support | Low |

### 13.2 Proposed Development Roadmap

#### Phase 1 — Security and Data Reliability

- Individual teacher and student accounts.
- Role and quiz ownership permissions.
- Persistent database storage.
- Data privacy improvements.
- Backup and recovery mechanisms.

#### Phase 2 — Assessment Improvements

- Configurable assessment settings.
- Timed examinations.
- Expanded question types.
- Teacher evaluation controls.
- Advanced reporting.

#### Phase 3 — Intelligent Evaluation

- Semantic answer analysis.
- AI-assisted evaluation.
- Educator review and correction.
- Evaluation accuracy assessment.

#### Phase 4 — Scalability and Integration

- Production infrastructure.
- Performance optimization.
- Concurrent user capacity improvements.
- External platform integrations.
- Mobile application support.

### 13.3 Enhancement Approval

All proposed enhancements are subject to stakeholder
approval, resource availability, feasibility analysis
and subsequent development planning.

The proposed roadmap does not represent committed
delivery dates or approved project scope.

---

## 14. Review and Approval

### 14.1 Document Review

This document is prepared for stakeholder review to
establish a common understanding of the business
requirements, project scope, operational limitations
and expected outcomes of lessyouknow.

### 14.2 Approval Register

| Role | Name | Status | Approval Date |
|------|------|--------|---------------|
| Prepared By | Prajit D. Sukumar | Revised draft | 24 December 2026 |
| Project Reviewer | Pending Confirmation | Pending Review | Pending |
| Approving Authority | Pending Confirmation | Pending Approval | Pending |

### 14.3 Change Management

Any modification to the business requirements must
be documented through a controlled revision process.

The revision process should include:

1. Identification of the requested change.
2. Analysis of business and technical impact.
3. Review of affected requirements.
4. Stakeholder approval where applicable.
5. Document version update.
6. Revision history maintenance.
7. Communication of approved changes.

### 14.4 Document Ownership

| Attribute | Details |
|-----------|---------|
| Document Owner | Prajit D. Sukumar |
| Document Version | 1.1 |
| Document Status | Draft – Pending Review |
| Project | lessyouknow — Online Quiz Platform |

---

**End of Business Requirements Document**

## Feature extension — Bulk import and question allocation

The mentor-requested bulk import and student-specific allocation business changes are specified in the [feature SDLC change record](bulk-import-allocation.md#1-business-change-and-requirements). The original inventory is retained as the initial baseline.
