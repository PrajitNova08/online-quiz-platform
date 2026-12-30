# Product Requirements Document (PRD)

# lessyouknow — Online Quiz Platform

**find out how much.**

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document Title | Product Requirements Document |
| Document ID | EVALORA-PRD-001 |
| Product Name | lessyouknow |
| Project Name | Online Quiz Platform |
| Document Version | 1.1 |
| Document Status | Draft – Pending Review |
| Author | Prajit D. Sukumar |
| Created Date | 23 December 2026 |
| Last Updated | 24 December 2026 |
| Deployment Baseline | aac7493 |
| Project Duration | 1 Week |
| Project Type | Internship Project |
| Development Methodology | Agile-inspired Iterative Development |
| Delivery Practices | DevOps Practices |
| Parent Document | EVALORA-BRD-001 |
| Documentation Format | Markdown |
| Version Control | Git and GitHub |

### 1.1 Version History

| Version | Date | Author | Description | Status |
|---|---|---|---|---|
| 1.0 | 23 December 2026 | Prajit D. Sukumar | Initial product requirements documentation | Draft |
| 1.1 | 24 December 2026 | Prajit D. Sukumar | Updated access controls, test evidence and deployment risks | Draft |

### 1.2 Document Purpose

The purpose of this Product Requirements Document (PRD)
is to define the functional requirements, non-functional
requirements, user expectations, product behaviour,
feature specifications and acceptance criteria of lessyouknow,
a web-based online quiz and assessment platform.

This document translates the business requirements
identified in the Business Requirements Document (BRD)
into detailed, measurable and testable product requirements.

The document serves as a reference for:

- Product planning and management.
- Software development.
- User interface and user experience design.
- Quality assurance and software testing.
- Requirement validation and traceability.
- Product maintenance and future enhancements.
- Stakeholder review and evaluation.

This document has been prepared retrospectively to
document the developed prototype, clarify its intended
behaviour and establish a foundation for future
product improvements.

Implemented features, proposed enhancements and
requirements awaiting validation are distinguished
throughout this document.

### 1.3 Intended Audience

| Audience | Purpose |
|---|---|
| Project Supervisor | Review product requirements and deliverables |
| Business Stakeholders | Validate business and product alignment |
| Product Management Team | Define product scope and priorities |
| Software Developers | Understand expected application behaviour |
| UI/UX Designers | Understand interface and usability requirements |
| Quality Assurance Team | Develop and execute test scenarios |
| Deployment Team | Understand operational requirements |
| Future Contributors | Maintain and enhance the application |

These audiences represent intended responsibilities
and do not imply that separate teams participated
in the internship project.

### 1.4 Reference Documents

| Reference ID | Document | Status |
|---|---|---|
| REF-001 | [Business Requirements Document](BRD.md) | Draft Prepared |
| REF-002 | [Functional Requirements](requirements.md) | Available |
| REF-003 | [System Architecture](architecture.md) | Available |
| REF-004 | [Testing Documentation](testing.md) | Available |
| REF-005 | [Deployment Documentation](deployment.md) | Available |
| REF-006 | [User Guide](user-guide.md) | Available |
| REF-007 | Technical Requirements Document (TRD) | Draft Prepared |
| REF-008 | Requirements Traceability Matrix (RTM) | Draft Prepared |

### 1.5 Requirement Status Classification

The following classifications are used to communicate
the implementation and validation status of product
requirements.

| Status | Description |
|---|---|
| Implemented | Functionality developed in the current prototype |
| Partially Implemented | Functionality developed with known limitations |
| Pending Validation | Functionality or capability requiring further verification |
| Planned | Functionality proposed for future development |
| Out of Scope | Functionality excluded from the current project scope |
| Validated (Local) | Historical local workload only, before the security changes |

Implementation status does not independently establish
production readiness, security, scalability or successful
acceptance testing.

---

## Table of Contents

1. Document Control
2. Product Overview
3. Product Vision and Strategy
4. Product Goals and Success Metrics
5. Target Audience and User Personas
6. User Roles and Responsibilities
7. Product Scope
8. User Stories
9. User Journeys and Workflows
10. Functional Requirements
11. Non-Functional Requirements
12. Feature Specifications
13. UI/UX Requirements
14. Business and Evaluation Logic
15. Data Requirements
16. Error Handling and Edge Cases
17. Acceptance Criteria
18. Feature Prioritization — MoSCoW
19. Dependencies and Constraints
20. Security and Privacy Requirements
21. Product Analytics and Reporting
22. Future Product Roadmap
23. Requirements Traceability
24. Review and Approval

---

## 2. Product Overview

### 2.1 Product Introduction

lessyouknow is a web-based online quiz and assessment
platform designed to simplify the creation, delivery,
evaluation and management of digital assessments.

The platform enables educators, trainers and assessment
creators to create quizzes, collect participant responses,
automatically evaluate submitted answers and analyse
assessment performance through a centralised interface.

lessyouknow supports both multiple-choice questions (MCQs)
and theoretical questions within a single assessment.

The application provides automated scoring, immediate
result generation, detailed response reports and
performance analytics to reduce repetitive administrative
and evaluation activities.

The current version of lessyouknow has been developed as
a functional Minimum Viable Product (MVP) within a
one-week internship project using freely available
development tools and resources.

### 2.2 Product Identity

| Attribute | Description |
|---|---|
| Product Name | lessyouknow |
| Product Tagline | find out how much. |
| Product Category | Educational Technology (EdTech) |
| Product Type | Web-based Assessment Platform |
| Product Stage | Functional MVP / Prototype |
| Primary Users | Teachers, Educators and Trainers |
| Secondary Users | Students and Assessment Participants |
| Accessibility Method | Web Browser |
| Delivery Model | Web Application |
| Current Evaluation Method | Rule-based Automated Evaluation |
| Hosting Environment | Render Free Tier |
| Development Duration | One Week |

### 2.3 Product Value Proposition

lessyouknow aims to provide a simple and accessible digital
assessment experience by combining quiz creation,
automated evaluation, response tracking and performance
analysis within a single platform.

The product is designed to deliver the following value:

- Reduce repetitive manual evaluation activities.
- Provide immediate feedback through automated scoring.
- Support objective and written-response assessments.
- Simplify quiz creation and management.
- Centralise assessment responses and results.
- Improve visibility into assessment performance.
- Provide a consistent and intuitive user interface.
- Reduce dependency on paper-based assessment processes.
- Support browser-based accessibility without requiring
  application installation.

These benefits represent intended product outcomes
and have not yet been quantified through formal
user studies or comparative performance measurements.

### 2.4 Core Product Capabilities

| Capability ID | Capability | Status |
|---|---|---|
| CAP-001 | Quiz Creation | Implemented |
| CAP-002 | Multiple-Choice Questions | Implemented |
| CAP-003 | Theoretical Questions | Implemented |
| CAP-004 | Mixed Question Assessments | Implemented |
| CAP-005 | Quiz Library | Implemented |
| CAP-006 | Online Quiz Participation | Implemented |
| CAP-007 | Automatic MCQ Evaluation | Implemented |
| CAP-008 | Keyword-based Theoretical Evaluation | Implemented |
| CAP-009 | Automatic Score Calculation | Implemented |
| CAP-010 | Immediate Result Generation | Implemented |
| CAP-011 | Participant Response Recording | Implemented |
| CAP-012 | Detailed Attempt Reports | Implemented |
| CAP-013 | Results Management | Implemented |
| CAP-014 | Teacher Dashboard | Implemented |
| CAP-015 | Performance Analytics | Implemented |
| CAP-016 | Light and Dark Theme Support | Implemented |
| CAP-017 | Input Validation | Implemented |
| CAP-018 | Browser-based Cloud Access | Implemented |
| CAP-019 | Concurrent User Capacity | Validated (Local) |
| CAP-020 | Durable Cloud Data Storage | Planned |
| CAP-021 | User Authentication | Partially Implemented |
| CAP-022 | Role-based Access Control | Planned |
| CAP-023 | Semantic Answer Evaluation | Planned |

### 2.5 Product Modules

lessyouknow is organised into the following functional
modules.

#### 2.5.1 Home Module

Provides the primary entry point to the application,
introduces the product and provides navigation to
the available assessment features.

#### 2.5.2 Quiz Creation Module

Enables assessment creators to configure quiz titles,
questions, answer options, correct answers, expected
theoretical answers and evaluation keywords.

The current prototype supports between one and five
questions per quiz.

#### 2.5.3 Quiz Library Module

Displays available quizzes stored in the application
database and enables participants to select an
assessment.

#### 2.5.4 Quiz Participation Module

Enables participants to enter their names, answer
questions and submit their responses for evaluation.

#### 2.5.5 Automated Evaluation Module

Evaluates submitted responses using predefined
evaluation rules.

Multiple-choice questions are evaluated against the
configured correct option.

Theoretical questions are evaluated using
teacher-defined keywords and a minimum keyword
matching threshold of 60%.

The evaluation mechanism is rule-based and does
not perform semantic or contextual understanding.

#### 2.5.6 Results Module

Displays the participant's calculated score following
successful assessment submission.

The module also provides access to recorded
assessment attempts while the corresponding data
remains available.

#### 2.5.7 Detailed Reports Module

Provides question-level information about participant
responses, expected answers and evaluation outcomes
to support assessment review.

#### 2.5.8 Teacher Dashboard Module

Provides aggregate assessment statistics, including
quiz counts, attempt counts, average performance,
highest scores and lowest scores.

#### 2.5.9 User Interface and Theme Module

Provides consistent navigation, visual components
and light and dark appearance preferences across
the primary application interfaces.

### 2.6 Current Product Limitations

The current prototype operates under the following
limitations:

- A maximum of five questions per created quiz.
- One shared teacher credential protects creation and reporting. There are no individual accounts, ownership checks or student identity verification.
- Keyword-based evaluation without semantic analysis.
- No partial marking mechanism.
- No verified maximum concurrent user capacity.
- No guaranteed persistent storage in the current
  free-tier cloud deployment.
- No formal accessibility compliance certification.
- No comprehensive cross-device compatibility validation.

The current deployment is intended for demonstration,
learning and prototype evaluation purposes.

Only fictional or non-sensitive assessment data
should be used during demonstrations and testing.

---

## 3. Product Vision and Strategy

### 3.1 Product Vision

To develop an accessible, reliable and intelligent
digital assessment platform that enables educators
to create, deliver and evaluate assessments efficiently
while providing learners with timely and meaningful
performance feedback.

The long-term vision of lessyouknow is to support diverse
assessment requirements through automation,
personalisation, secure data management and
data-driven educational insights.

### 3.2 Product Mission

The mission of lessyouknow is to simplify digital
assessment management by reducing repetitive
evaluation activities and improving the accessibility,
consistency and visibility of assessment outcomes.

lessyouknow aims to achieve this mission through:

- Simple and intuitive assessment creation.
- Automated and consistent evaluation mechanisms.
- Immediate assessment result generation.
- Transparent evaluation criteria.
- Centralised response management.
- Actionable performance insights.
- Accessible and user-friendly interfaces.
- Continuous product improvement.

### 3.3 Product Principles

| Principle ID | Principle | Description |
|---|---|---|
| PP-001 | Simplicity | Minimise unnecessary complexity in user workflows |
| PP-002 | Accessibility | Design for users with varying abilities and devices |
| PP-003 | Accuracy | Apply defined evaluation rules consistently |
| PP-004 | Transparency | Make evaluation criteria understandable |
| PP-005 | Efficiency | Reduce unnecessary manual activities |
| PP-006 | Reliability | Maintain predictable application behaviour |
| PP-007 | Scalability | Support future growth in users and assessments |
| PP-008 | Security | Protect user information and assessment records |
| PP-009 | Maintainability | Support straightforward maintenance and improvements |
| PP-010 | User-Centric Design | Prioritise user requirements and usability |

These principles guide product development and
do not imply that every principle has been fully
achieved by the current prototype.

### 3.4 Product Strategy

The proposed product strategy follows an incremental
development approach in which essential assessment
capabilities are established before introducing
advanced functionality.

#### Phase 1 — Core Assessment Platform

Status: Implemented at Prototype Level

- Quiz creation.
- Multiple-choice question support.
- Theoretical question support.
- Mixed question assessments.
- Quiz library.
- Assessment participation.
- Automated evaluation.
- Immediate result generation.
- Response tracking.

#### Phase 2 — User Experience and Analytics

Status: Implemented at Prototype Level

- Modern user interface.
- Consistent navigation.
- Light and dark themes.
- Teacher dashboard.
- Performance analytics.
- Detailed assessment reports.
- Input validation.

#### Phase 3 — Security and Reliability

Status: Partially implemented. Remaining work:

- Individual accounts and authentication.
- Role-based access control.
- Secure assessment access.
- Persistent cloud database.
- Database backup and recovery.
- Session management.
- Application security testing.
- Concurrent user performance validation.
- Accessibility and compatibility improvements.

#### Phase 4 — Advanced Assessment Management

Status: Proposed

- Configurable question limits.
- Timed assessments.
- Question banks.
- Randomised questions.
- Assessment scheduling.
- Multiple attempt management.
- Custom marking schemes.
- Negative marking.
- Partial marking.
- Result export functionality.

#### Phase 5 — Intelligent Assessment

Status: Proposed

- Context-aware theoretical answer evaluation.
- Natural language processing.
- Semantic similarity assessment.
- Personalised learner feedback.
- Automated question generation.
- Learning gap identification.
- Adaptive assessment recommendations.
- Human review of uncertain evaluation outcomes.

All advanced evaluation capabilities would require
independent accuracy testing, fairness assessment,
privacy safeguards and appropriate human oversight
before educational deployment.

### 3.5 Product Positioning

lessyouknow is positioned as a lightweight, browser-based
digital assessment platform intended to simplify
the assessment lifecycle for educational and training
environments.

The product aims to combine ease of use, automated
evaluation and performance visibility within a
unified application.

Its intended positioning emphasises:

- Low initial adoption complexity.
- Browser-based accessibility.
- Mixed assessment formats.
- Automated rule-based evaluation.
- Centralised performance visibility.
- A modern and consistent user experience.

Formal competitive analysis and market validation
have not yet been conducted.

### 3.6 Long-Term Product Direction

The long-term direction of lessyouknow is to evolve
from a functional assessment prototype into a
secure, scalable and configurable educational
assessment platform.

Future development should prioritise the following
areas:

1. Data security and privacy.
2. Reliable and persistent data storage.
3. Authentication and authorisation.
4. Assessment accuracy and fairness.
5. Performance and scalability.
6. Accessibility and usability.
7. Advanced assessment configuration.
8. Intelligent evaluation capabilities.
9. Educational analytics.
10. Integration with external learning platforms.

The proposed product direction is subject to
stakeholder approval, technical feasibility,
resource availability and future user research.

---

## 4. Product Goals and Success Metrics

### 4.1 Product Goals

The primary goal of lessyouknow is to simplify the digital
assessment lifecycle by providing an accessible,
efficient and automated assessment management platform.

The product goals are aligned with the business
objectives documented in the Business Requirements
Document (EVALORA-BRD-001).

| Goal ID | Product Goal | Priority |
|---|---|---|
| PG-001 | Simplify digital assessment creation | High |
| PG-002 | Reduce repetitive manual evaluation activities | High |
| PG-003 | Support multiple assessment formats | High |
| PG-004 | Provide immediate assessment results | High |
| PG-005 | Centralise participant response management | High |
| PG-006 | Improve assessment performance visibility | High |
| PG-007 | Deliver an intuitive user experience | High |
| PG-008 | Improve browser-based accessibility | High |
| PG-009 | Maintain consistent evaluation behaviour | High |
| PG-010 | Support future product scalability | Medium |
| PG-011 | Improve data security and privacy | High |
| PG-012 | Establish reliable data persistence | High |
| PG-013 | Reduce assessment administration effort | Medium |
| PG-014 | Support maintainable product development | Medium |
| PG-015 | Enable future intelligent assessment capabilities | Low |

Priority classifications represent proposed product
priorities and are subject to stakeholder review.

### 4.2 Key Performance Indicators (KPIs)

Key Performance Indicators are defined to measure
the effectiveness, reliability, usability and
performance of the product.

The following targets are proposed evaluation
benchmarks and do not represent measured results.

| KPI ID | Performance Indicator | Proposed Target | Validation Method |
|---|---|---|---|
| KPI-001 | Quiz creation success rate | At least 95% | Usability Testing |
| KPI-002 | Valid quiz submission success rate | At least 99% | Functional and Load Testing |
| KPI-003 | MCQ evaluation rule accuracy | 100% | Automated Testing |
| KPI-004 | Keyword evaluation rule accuracy | 100% | Automated Testing |
| KPI-005 | Score calculation accuracy | 100% | Automated Testing |
| KPI-006 | Result generation time | Within 2 seconds at P95 | Performance Testing |
| KPI-007 | Application page response time | Within 3 seconds at P95 | Performance Testing |
| KPI-008 | Assessment response recording accuracy | 100% | Database Validation |
| KPI-009 | Dashboard calculation accuracy | 100% | Data Validation |
| KPI-010 | Invalid input rejection rate | 100% of defined invalid cases | Negative Testing |
| KPI-011 | User task completion rate | At least 90% | Usability Testing |
| KPI-012 | Concurrent participant support | 50 simultaneous participants | Load Testing |
| KPI-013 | Application availability | At least 99% monthly | Monitoring |
| KPI-014 | Critical unresolved defects | Zero before production release | Defect Tracking |
| KPI-015 | User satisfaction | At least 4 out of 5 | User Feedback Survey |

Performance targets require a defined test environment,
workload, observation period and dataset.

The current free-tier deployment may experience
cold starts, resource limitations and service
interruptions.

Production capacity and monthly availability
targets remain unverified.

Automated evaluation rule accuracy refers to
compliance with configured scoring rules and does
not establish the educational or semantic correctness
of theoretical answer evaluation.

### 4.3 Success Metric Calculation

The following calculation methods are proposed for
consistent product performance measurement.

#### 4.3.1 Quiz Creation Success Rate

Formula:

(Successfully Completed Quiz Creation Tasks /
Total Attempted Quiz Creation Tasks) × 100

#### 4.3.2 Quiz Submission Success Rate

Formula:

(Successfully Processed Valid Submissions /
Total Valid Submission Attempts) × 100

#### 4.3.3 Evaluation Rule Accuracy

Formula:

(Correctly Evaluated Test Responses /
Total Evaluated Test Responses) × 100

The expected evaluation outcome must be independently
defined before test execution.

#### 4.3.4 Score Calculation Accuracy

Formula:

(Correctly Calculated Assessment Scores /
Total Assessment Scores Tested) × 100

#### 4.3.5 Task Completion Rate

Formula:

(Successfully Completed User Tasks /
Total Assigned User Tasks) × 100

#### 4.3.6 Application Availability

Formula:

(Available Service Time /
Total Monitored Service Time) × 100

#### 4.3.7 Average User Satisfaction

Formula:

Sum of User Satisfaction Ratings /
Total Number of Valid User Ratings

Ratings are collected using a five-point scale.

#### 4.3.8 Response Time

Response time measures the elapsed duration between
sending a request and receiving the corresponding
response.

The 95th percentile (P95) response time represents
the duration within which 95% of measured requests
are completed.

Cold-start and warm-service response times should
be measured and reported separately.

### 4.4 Product Success Criteria

| Success ID | Success Criterion | Current Status |
|---|---|---|
| PSC-001 | Users can create quizzes | Implemented |
| PSC-002 | Users can create multiple-choice questions | Implemented |
| PSC-003 | Users can create theoretical questions | Implemented |
| PSC-004 | Users can create mixed assessments | Implemented |
| PSC-005 | Participants can access available quizzes | Implemented |
| PSC-006 | Participants can submit responses | Implemented |
| PSC-007 | The system automatically evaluates answers | Implemented |
| PSC-008 | Participants receive calculated scores | Implemented |
| PSC-009 | Assessment responses are recorded | Implemented |
| PSC-010 | Detailed attempt reports are available | Implemented |
| PSC-011 | Aggregate performance statistics are available | Implemented |
| PSC-012 | Users can switch appearance themes | Implemented |
| PSC-013 | The application is accessible through a deployed URL | Implemented |
| PSC-014 | Concurrent participation meets proposed targets | Validated (Local) |
| PSC-015 | Application performance meets proposed targets | Pending Validation |
| PSC-016 | Assessment records survive deployment changes | Planned |
| PSC-017 | User access is restricted by authenticated roles | Partially Implemented |
| PSC-018 | Product usability meets satisfaction targets | Pending Validation |

### 4.5 Product Goal Validation Strategy

Product goals and success metrics will be evaluated
through a combination of:

- Functional testing.
- Unit testing.
- Integration testing.
- System testing.
- Database validation.
- User acceptance testing.
- Usability testing.
- Performance testing.
- Load testing.
- Security testing.
- Stakeholder feedback.
- Defect tracking and resolution.

Validation results should be documented separately
with the corresponding test environment, execution
date, expected outcome, actual outcome and status.

### 4.6 Reported evidence and open checks

The [test inventory](test-cases.md) records 98 passes (including 10 local performance cases) and two partial checks. The 22 passing unit tests overlap with this inventory. Do not add them to the total. See the [traceability matrix](RTM.md) for requirement mappings.

| Check | Reported observation | Remaining work |
|---|---|---|
| TC-078 and TC-079 | Anonymous access to stored results and submissions without valid CSRF tokens were blocked on retest. | Test individual permissions after accounts are introduced. |
| TC-080 and TC-081 | Source inspection covered theory only. The Chrome private-window login prompt disappeared. | Inspect MCQ source and repeat private-window login. |
| Compatibility | Selected Edge, Firefox, Android Chrome, iPhone Safari and tablet workflows worked. Keyboard navigation and 200% zoom were exercised. | Record versions and viewport sizes and repeat across all primary workflows. Desktop Safari remains unverified. |
| Hosted service | HTTP 429 and 502 responses were observed. After access returned, earlier quizzes and attempts were missing. | The cause is unconfirmed. Use fictional data only. Verify durable storage and recovery before relying on historical reports. |

The local tests below ran before teacher authentication and CSRF protection. They do not establish current deployment capacity.

| Concurrent submissions in one burst | Successful submissions | P95 |
|---:|---:|---:|
| 10 | 10 | 0.243 s |
| 25 | 25 | 0.591 s |
| 50 | 50 | 1.197 s |

All 85 submissions were recorded. A separate volume check used 1,000 stored attempts and 5,000 answers, not 1,000 concurrent users. Across 30 warm requests per page, P95 was 7.0 ms for home, 9.6 ms for the library, 6.6 ms for the creation form, 34.1 ms for the dashboard and 43.7 ms for results. Loading the creation form did not measure saving a quiz (NFR-003). Repeat with authentication and valid tokens before applying these figures to the revised build.

---

## 5. Target Audience and User Personas

### 5.1 Target Audience

lessyouknow is intended for individuals and organisations
that require a simple digital platform for creating,
conducting and evaluating assessments.

The target audience includes educational, professional
training and independent learning environments.

### 5.2 Primary Target Audience

| Audience ID | Audience | Primary Requirement |
|---|---|---|
| TA-001 | School Teachers | Conduct classroom assessments |
| TA-002 | College Faculty | Evaluate student knowledge |
| TA-003 | Students | Participate in digital assessments |
| TA-004 | Training Instructors | Evaluate trainee understanding |
| TA-005 | Assessment Creators | Create and manage quizzes |

### 5.3 Secondary Target Audience

| Audience ID | Audience | Primary Requirement |
|---|---|---|
| TA-006 | Educational Institutions | Centralised assessment management |
| TA-007 | Corporate Training Teams | Employee knowledge assessment |
| TA-008 | Independent Tutors | Conduct practice assessments |
| TA-009 | Self-Learners | Evaluate personal knowledge |
| TA-010 | Academic Administrators | Monitor assessment performance |

Some organisational use cases require additional
security, account management, scalability and data
protection capabilities that are not available
in the current prototype.

### 5.4 User Personas

The following personas are fictional representations
of potential lessyouknow users.

They are based on assumed product use cases and
have not been validated through formal user research,
interviews or surveys.

#### 5.4.1 Persona 01 — College Faculty Member

| Attribute | Description |
|---|---|
| Persona ID | UP-001 |
| Name | Dr. Priya Raman |
| Age | 36 |
| Occupation | Assistant Professor |
| Technical Proficiency | Intermediate |
| Primary Role | Assessment Creator |
| Usage Frequency | Weekly |
| Preferred Device | Laptop |

**Goals**

- Create assessments with minimal effort.
- Evaluate student responses efficiently.
- Identify areas of weak student performance.
- Review individual assessment submissions.
- Reduce repetitive administrative work.

**Pain Points**

- Time-consuming manual evaluation.
- Difficulty organising assessment records.
- Repetitive score calculation.
- Delays in communicating results.

**Expected Product Experience**

- Simple quiz creation workflow.
- Automated evaluation.
- Immediate result generation.
- Detailed assessment reports.
- Centralised performance dashboard.

#### 5.4.2 Persona 02 — College Student

| Attribute | Description |
|---|---|
| Persona ID | UP-002 |
| Name | Arjun Kumar |
| Age | 19 |
| Occupation | Undergraduate Student |
| Technical Proficiency | Intermediate |
| Primary Role | Assessment Participant |
| Usage Frequency | Weekly |
| Preferred Device | Smartphone or Laptop |

**Goals**

- Access assessments easily.
- Complete quizzes without unnecessary complexity.
- Receive immediate assessment results.
- Understand areas requiring improvement.
- Practise academic concepts.

**Pain Points**

- Delayed assessment results.
- Complicated assessment interfaces.
- Unclear submission status.
- Limited performance feedback.

**Expected Product Experience**

- Straightforward quiz access.
- Clear question presentation.
- Simple answer submission.
- Immediate score visibility.
- Understandable feedback.

#### 5.4.3 Persona 03 — Corporate Trainer

| Attribute | Description |
|---|---|
| Persona ID | UP-003 |
| Name | Vikram Raj |
| Age | 32 |
| Occupation | Corporate Training Instructor |
| Technical Proficiency | Advanced |
| Primary Role | Assessment Creator |
| Usage Frequency | Monthly |
| Preferred Device | Laptop or Desktop |

**Goals**

- Evaluate employee training outcomes.
- Conduct knowledge assessments.
- Identify training effectiveness.
- Analyse participant performance.
- Reduce manual reporting activities.

**Pain Points**

- Managing multiple participant responses.
- Manual performance tracking.
- Difficulty comparing assessment outcomes.
- Repetitive report preparation.

**Expected Product Experience**

- Efficient assessment creation.
- Automated evaluation.
- Performance analytics.
- Secure assessment access.
- Exportable assessment reports.

Individual account access and report export are future
requirements rather than current capabilities.

#### 5.4.4 Persona 04 — Independent Tutor

| Attribute | Description |
|---|---|
| Persona ID | UP-004 |
| Name | Meera Krishnan |
| Age | 28 |
| Occupation | Private Tutor |
| Technical Proficiency | Basic |
| Primary Role | Assessment Creator |
| Usage Frequency | Daily |
| Preferred Device | Laptop |

**Goals**

- Create short practice assessments.
- Monitor learner progress.
- Reduce dependence on printed assessments.
- Provide quick assessment results.

**Pain Points**

- Limited access to affordable assessment tools.
- Time-consuming correction activities.
- Difficulty maintaining assessment records.
- Complex software interfaces.

**Expected Product Experience**

- Minimal technical setup.
- Easy-to-understand navigation.
- Quick assessment creation.
- Automated score calculation.
- Accessible assessment reports.

### 5.5 User Needs Summary

| Need ID | User Need | Priority |
|---|---|---|
| UN-001 | Simple assessment creation | High |
| UN-002 | Easy quiz accessibility | High |
| UN-003 | Immediate result generation | High |
| UN-004 | Consistent automated evaluation | High |
| UN-005 | Clear navigation | High |
| UN-006 | Response tracking | High |
| UN-007 | Individual performance review | High |
| UN-008 | Aggregate performance analytics | High |
| UN-009 | Secure assessment access | High |
| UN-010 | Reliable data retention | High |
| UN-011 | Cross-device usability | High |
| UN-012 | Downloadable assessment reports | Medium |
| UN-013 | Personalised learning feedback | Medium |
| UN-014 | Advanced assessment configuration | Medium |
| UN-015 | Intelligent answer evaluation | Low |

---

## 6. User Roles and Responsibilities

### 6.1 User Role Overview

lessyouknow defines logical user roles based on
assessment-related responsibilities and interactions.

The current prototype supports assessment creation,
participation and reporting workflows.

Teachers authenticate with HTTP Basic before creating quizzes, opening the dashboard, listing results or viewing attempt details. Students can browse quizzes, submit answers and see their immediate score without signing in.

### 6.2 Defined User Roles

| Role ID | User Role | Implementation Status |
|---|---|---|
| UR-001 | Teacher / Assessment Creator | Workflow Implemented |
| UR-002 | Student / Assessment Participant | Workflow Implemented |
| UR-003 | System Administrator | Planned |
| UR-004 | Automated Evaluation System | Implemented System Actor |

### 6.3 Teacher / Assessment Creator

**Role ID:** UR-001

The assessment creator is responsible for preparing
assessments, configuring evaluation criteria and
reviewing participant performance.

**Responsibilities**

- Create new quizzes.
- Define assessment titles.
- Configure question types.
- Enter multiple-choice question options.
- Define correct answers.
- Configure expected theoretical answers.
- Define evaluation keywords.
- Review participant submissions.
- Analyse assessment performance.
- Review detailed attempt reports.
- Validate the suitability of evaluation criteria.

### 6.4 Student / Assessment Participant

**Role ID:** UR-002

The assessment participant is responsible for
accessing available assessments and submitting
responses.

**Responsibilities**

- Access the quiz library.
- Select an available assessment.
- Enter participant identification information.
- Read assessment questions.
- Select multiple-choice answers.
- Enter theoretical answers.
- Submit assessment responses.
- Review the calculated score.

The current prototype collects a participant name
without verifying the participant's identity.

### 6.5 System Administrator

**Role ID:** UR-003

**Status:** Planned

The proposed system administrator role will be
responsible for platform administration, security,
operational management and maintenance.

**Proposed Responsibilities**

- Manage user accounts.
- Configure user permissions.
- Monitor application health.
- Manage database backups.
- Review system activity logs.
- Maintain application security.
- Manage platform configuration.
- Monitor application performance.
- Support incident management.
- Maintain data retention policies.

### 6.6 Automated Evaluation System

**Role ID:** UR-004

**Actor Type:** Non-Human System Actor

The automated evaluation system is responsible
for processing submitted assessment responses
according to configured evaluation rules.

**Responsibilities**

- Receive submitted assessment responses.
- Retrieve configured correct answers.
- Compare multiple-choice responses.
- Process theoretical answer keywords.
- Calculate keyword matching percentages.
- Apply scoring rules.
- Calculate total assessment scores.
- Record assessment responses.
- Generate assessment results.
- Provide data for performance reporting.

### 6.7 Proposed Role-Based Access Control Matrix

The following matrix represents the intended
permission model for a future authenticated
version of lessyouknow.

It does not represent permissions currently
enforced by the application.

| Functionality | Teacher | Student | Administrator |
|---|---|---|---|
| Access Home Page | Yes | Yes | Yes |
| View Assigned Quizzes | Yes | Yes | No |
| Create Quiz | Yes | No | No |
| Edit Own Quiz | Yes | No | No |
| Delete Own Quiz | Yes | No | No |
| Attempt Assigned Quiz | No | Yes | No |
| Submit Assessment | No | Yes | No |
| View Own Results | No | Yes | No |
| View Assigned Student Results | Yes | No | No |
| View Assigned Assessment Reports | Yes | No | No |
| Access Teacher Dashboard | Yes | No | No |
| Manage User Accounts | No | No | Yes |
| Manage User Permissions | No | No | Yes |
| Access Operational Logs | No | No | Yes |
| Manage Database Backups | No | No | Yes |
| Configure System Settings | No | No | Yes |

Administrative access to personal assessment data
should require separate authorisation and a
documented operational requirement.

### 6.8 Current Access Control Limitations

The current prototype does not implement:

- User registration.
- Individual account authentication.
- Password management.
- Identity verification.
- Role-based authorisation.
- Assessment ownership enforcement.
- Per-student result permissions.
- Individual assessment access permissions.

The shared teacher credential grants access to all stored reports. It cannot distinguish educators or limit access by class.

### 6.9 Future Access Control Principles

Future access control implementation should
follow the following principles:

- Principle of least privilege.
- Secure authentication.
- Role-based access control.
- Resource ownership validation.
- Secure session management.
- Restricted assessment visibility.
- Restricted result accessibility.
- Accountability through audit logging.
- Data privacy and protection.
- Denial of access by default.

---

## 7. Product Scope

### 7.1 Scope Definition

The product scope defines the functional boundaries,
capabilities, limitations and intended deliverables
of lessyouknow.

The current product scope focuses on delivering a
functional web-based assessment platform within
the allocated one-week development duration using
freely available development resources.

The scope is divided into the following categories:

- In-Scope Requirements.
- Out-of-Scope Requirements.
- Future Product Scope.
- Product Dependencies.
- Scope Constraints.

### 7.2 In-Scope Requirements

The following capabilities are included within
the current MVP scope.

| Scope ID | Functionality | Status |
|---|---|---|
| IS-001 | Web-based application interface | Implemented |
| IS-002 | Home page and navigation | Implemented |
| IS-003 | Quiz creation | Implemented |
| IS-004 | Quiz title configuration | Implemented |
| IS-005 | Multiple-choice question creation | Implemented |
| IS-006 | Theoretical question creation | Implemented |
| IS-007 | Mixed question assessments | Implemented |
| IS-008 | Correct answer configuration | Implemented |
| IS-009 | Expected answer configuration | Implemented |
| IS-010 | Evaluation keyword configuration | Implemented |
| IS-011 | Quiz library | Implemented |
| IS-012 | Participant name collection | Implemented |
| IS-013 | Online assessment participation | Implemented |
| IS-014 | Answer submission | Implemented |
| IS-015 | Automatic MCQ evaluation | Implemented |
| IS-016 | Keyword-based theoretical evaluation | Implemented |
| IS-017 | Automatic score calculation | Implemented |
| IS-018 | Immediate result generation | Implemented |
| IS-019 | Assessment response recording | Implemented |
| IS-020 | Detailed attempt reporting | Implemented |
| IS-021 | Results listing | Implemented |
| IS-022 | Teacher dashboard | Implemented |
| IS-023 | Assessment performance analytics | Implemented |
| IS-024 | Light and dark themes | Implemented |
| IS-025 | Input validation | Implemented |
| IS-026 | Cloud deployment | Implemented |
| IS-027 | Automated unit testing | Implemented |
| IS-028 | Git-based version control | Implemented |
| IS-029 | Continuous integration workflow | Implemented |
| IS-030 | Continuous deployment workflow | Implemented |

IS-027 through IS-030 represent engineering and
delivery capabilities rather than end-user features.

The MVP also includes shared teacher authentication and session-bound CSRF tokens on form submissions.

### 7.3 Out-of-Scope Requirements

The following capabilities are excluded from the
current MVP release.

| Scope ID | Excluded Functionality | Reason |
|---|---|---|
| OS-001 | User registration | Development scope limitation |
| OS-002 | Individual account authentication | Additional security implementation |
| OS-003 | Role-based access control | Additional authorisation requirements |
| OS-004 | Online payment integration | Not required for the MVP |
| OS-005 | Native Android application | Web-first development approach |
| OS-006 | Native iOS application | Web-first development approach |
| OS-007 | AI-based semantic evaluation | Additional research and validation |
| OS-008 | Online examination proctoring | Additional privacy and infrastructure requirements |
| OS-009 | Video-based assessments | Additional media infrastructure |
| OS-010 | Certificate generation | Not essential for the MVP |
| OS-011 | Live video conferencing | Outside core assessment scope |
| OS-012 | Institutional ERP integration | Additional integration requirements |
| OS-013 | Offline assessment mode | Additional synchronisation requirements |
| OS-014 | Multilingual interface | Additional localisation requirements |
| OS-015 | Advanced examination scheduling | Deferred product functionality |
| OS-016 | Persistent managed cloud database | Current hosting architecture limitation |
| OS-017 | Question bank management | Deferred product functionality |
| OS-018 | Automated email notifications | Additional service dependencies |
| OS-019 | Unlimited question creation | Current question limit |
| OS-020 | Assessment report export | Deferred product functionality |

Exclusion from the current MVP does not prevent
future consideration or implementation.

### 7.4 Future Product Scope

The following capabilities may be considered
during subsequent product development cycles.

| Future Scope ID | Proposed Capability | Priority |
|---|---|---|
| FS-001 | Secure user authentication | High |
| FS-002 | Role-based authorisation | High |
| FS-003 | Persistent cloud database | High |
| FS-004 | Database backup and recovery | High |
| FS-005 | Performance and load optimisation | High |
| FS-006 | Configurable question limits | High |
| FS-007 | Quiz editing and deletion | High |
| FS-008 | Timed assessments | Medium |
| FS-009 | Question banks | Medium |
| FS-010 | Randomised questions | Medium |
| FS-011 | Custom marking schemes | Medium |
| FS-012 | Negative marking | Medium |
| FS-013 | Partial marking | Medium |
| FS-014 | Assessment scheduling | Medium |
| FS-015 | Multiple attempt restrictions | Medium |
| FS-016 | PDF and CSV report export | Medium |
| FS-017 | Email notifications | Medium |
| FS-018 | Personalised learner feedback | Medium |
| FS-019 | Semantic answer evaluation | Low |
| FS-020 | Adaptive assessment generation | Low |

Future scope priorities are proposed and remain
subject to stakeholder approval, technical feasibility
and resource availability.

### 7.5 Product Dependencies

| Dependency ID | Dependency | Purpose |
|---|---|---|
| DEP-001 | Python | Application programming language |
| DEP-002 | Flask | Backend web application framework |
| DEP-003 | SQLite | Database management |
| DEP-004 | HTML | Web page structure |
| DEP-005 | CSS | User interface styling |
| DEP-006 | JavaScript | Client-side interactions |
| DEP-007 | Jinja2 | Dynamic HTML template rendering |
| DEP-008 | Git | Source code version control |
| DEP-009 | GitHub | Remote repository management |
| DEP-010 | GitHub Actions | Continuous integration |
| DEP-011 | Render | Cloud application hosting |
| DEP-012 | Gunicorn | WSGI application server |
| DEP-013 | Web Browser | Application access |
| DEP-014 | Internet Connectivity | Remote application access |

### 7.6 Product Constraints

| Constraint ID | Constraint | Description |
|---|---|---|
| PC-001 | Time | One-week development duration |
| PC-002 | Budget | Free development resources |
| PC-003 | Hosting | Free-tier hosting limitations |
| PC-004 | Database | File-based SQLite database |
| PC-005 | Assessment Size | Maximum five questions per quiz |
| PC-006 | Evaluation | Rule-based theoretical evaluation |
| PC-007 | Authentication | Shared teacher access only; no individual accounts |
| PC-008 | Scalability | Production capacity unknown |
| PC-009 | Data Persistence | No guaranteed durable cloud storage |
| PC-010 | Security | Prototype-level access restrictions |
| PC-011 | Connectivity | Internet required for remote access |
| PC-012 | Compatibility | Comprehensive device testing pending |

### 7.7 Scope Change Management

Any proposed modification to the established
product scope should follow a structured change
management process.

1. Identify the requested change.
2. Document the business justification.
3. Analyse technical feasibility.
4. Evaluate development effort.
5. Identify affected requirements.
6. Assess potential risks.
7. Obtain necessary stakeholder approval.
8. Update the product backlog.
9. Implement the approved change.
10. Perform regression testing.
11. Update relevant documentation.
12. Release the validated modification.

This process is proposed for subsequent product
iterations.

---

## 8. User Stories

### 8.1 User Story Definition

User stories describe product functionality from
the perspective of the intended user.

Each user story identifies:

- The intended user.
- The required functionality.
- The expected user benefit.
- The implementation priority.
- The current implementation status.

The following user story format is adopted:

As a [user role], I want [functionality],
so that [expected benefit].

The user stories have been documented retrospectively
for the current prototype and prospectively for
proposed future capabilities.

### 8.2 Product Epics

Related user stories are grouped into product
epics to support requirement organisation,
development planning and traceability.

| Epic ID | Epic Name | Description |
|---|---|---|
| EP-001 | Application Navigation | Access and navigate the platform |
| EP-002 | Quiz Creation | Create and configure assessments |
| EP-003 | Quiz Management | Store and access available assessments |
| EP-004 | Quiz Participation | Participate in online assessments |
| EP-005 | Automated Evaluation | Evaluate submitted responses |
| EP-006 | Result Management | Generate and review assessment results |
| EP-007 | Performance Analytics | Analyse assessment performance |
| EP-008 | User Experience | Improve usability and visual consistency |
| EP-009 | Security and Access Control | Protect user and assessment information |
| EP-010 | Advanced Assessment Management | Extend assessment capabilities |

### 8.3 Epic EP-001 — Application Navigation

| Story ID | User Story | Priority | Status |
|---|---|---|---|
| US-001 | As a user, I want to access lessyouknow through a web browser so that I can use the platform without installing software. | High | Implemented |
| US-002 | As a user, I want a clear home page so that I can understand the purpose of the platform. | High | Implemented |
| US-003 | As a user, I want consistent navigation so that I can move between application modules easily. | High | Implemented |

### 8.4 Epic EP-002 — Quiz Creation

| Story ID | User Story | Priority | Status |
|---|---|---|---|
| US-004 | As a teacher, I want to create a quiz so that I can assess student knowledge. | High | Implemented |
| US-005 | As a teacher, I want to enter a quiz title so that I can identify assessments easily. | High | Implemented |
| US-006 | As a teacher, I want to create multiple-choice questions so that I can assess objective knowledge. | High | Implemented |
| US-007 | As a teacher, I want to create theoretical questions so that I can assess written responses. | High | Implemented |
| US-008 | As a teacher, I want to combine different question types so that I can create mixed assessments. | High | Implemented |
| US-009 | As a teacher, I want to configure correct options so that MCQs can be evaluated automatically. | High | Implemented |
| US-010 | As a teacher, I want to define expected answers so that I can provide reference answers for review. | High | Implemented |
| US-011 | As a teacher, I want to configure evaluation keywords so that written responses can be evaluated automatically. | High | Implemented |
| US-012 | As a teacher, I want invalid inputs to be rejected so that incomplete assessment data is not stored. | High | Implemented |

### 8.5 Epic EP-003 — Quiz Management

| Story ID | User Story | Priority | Status |
|---|---|---|---|
| US-013 | As a teacher, I want created quizzes to appear in a quiz library so that I can locate them easily. | High | Implemented |
| US-014 | As a participant, I want to view available quizzes so that I can select an assessment. | High | Implemented |
| US-015 | As a participant, I want to see the number of questions so that I can understand the assessment length. | Medium | Implemented |
| US-016 | As a teacher, I want to edit my quizzes so that I can correct assessment content. | High | Planned |
| US-017 | As a teacher, I want to delete my quizzes so that I can remove obsolete assessments. | High | Planned |

### 8.6 Epic EP-004 — Quiz Participation

| Story ID | User Story | Priority | Status |
|---|---|---|---|
| US-018 | As a student, I want to enter my name so that my submission can be associated with me. | High | Implemented |
| US-019 | As a student, I want to select MCQ options so that I can submit objective answers. | High | Implemented |
| US-020 | As a student, I want to enter written answers so that I can respond to theoretical questions. | High | Implemented |
| US-021 | As a student, I want to complete mixed assessments so that I can answer different question types. | High | Implemented |
| US-022 | As a student, I want to submit my assessment so that my answers can be evaluated. | High | Implemented |

### 8.7 Epic EP-005 — Automated Evaluation

| Story ID | User Story | Priority | Status |
|---|---|---|---|
| US-023 | As a teacher, I want MCQs to be evaluated automatically so that manual correction effort is reduced. | High | Implemented |
| US-024 | As a teacher, I want theoretical responses evaluated using predefined keywords so that initial correction can be automated. | High | Implemented |
| US-025 | As a teacher, I want a consistent scoring mechanism so that the same rules apply to every submission. | High | Implemented |
| US-026 | As a student, I want my score calculated automatically so that I can receive immediate results. | High | Implemented |

### 8.8 Epic EP-006 — Result Management

| Story ID | User Story | Priority | Status |
|---|---|---|---|
| US-027 | As a student, I want to view my score immediately so that I can understand my performance. | High | Implemented |
| US-028 | As a teacher, I want participant responses recorded so that I can review submitted assessments. | High | Implemented |
| US-029 | As a teacher, I want to view recorded assessment attempts so that I can track participation. | High | Implemented |
| US-030 | As a teacher, I want detailed answer reports so that I can identify incorrect responses. | High | Implemented |
| US-031 | As a teacher, I want to compare submitted and expected answers so that I can review evaluation outcomes. | High | Implemented |

### 8.9 Epic EP-007 — Performance Analytics

| Story ID | User Story | Priority | Status |
|---|---|---|---|
| US-032 | As a teacher, I want to view total quizzes so that I can monitor assessment availability. | High | Implemented |
| US-033 | As a teacher, I want to view total attempts so that I can monitor participation. | High | Implemented |
| US-034 | As a teacher, I want to view average performance so that I can understand overall assessment outcomes. | High | Implemented |
| US-035 | As a teacher, I want to view the highest and lowest scores so that I can understand performance variation. | High | Implemented |
| US-036 | As a teacher, I want quiz-specific analytics so that I can analyse individual assessments. | High | Implemented |

### 8.10 Epic EP-008 — User Experience

| Story ID | User Story | Priority | Status |
|---|---|---|---|
| US-037 | As a user, I want a modern interface so that I can navigate the application comfortably. | Medium | Implemented |
| US-038 | As a user, I want to switch between light and dark themes so that I can select my preferred appearance. | Medium | Implemented |
| US-039 | As a user, I want my theme preference remembered so that I do not need to configure it repeatedly. | Medium | Implemented |
| US-040 | As a user, I want the platform to work across common device sizes so that I can access it conveniently. | High | Pending Validation |

### 8.11 Epic EP-009 — Security and Access Control

| Story ID | User Story | Priority | Status |
|---|---|---|---|
| US-041 | As a user, I want to register an account so that I can maintain my identity securely. | High | Planned |
| US-042 | As a user, I want to authenticate securely so that unauthorised access is prevented. | High | Partially Implemented |
| US-043 | As a teacher, I want assessment ownership restrictions so that other users cannot modify my quizzes. | High | Planned |
| US-044 | As a student, I want my results to remain private so that other participants cannot access them. | High | Partially Implemented |
| US-045 | As an administrator, I want to manage permissions so that access is appropriately controlled. | High | Planned |
| US-046 | As a teacher, I want assessment records stored persistently so that deployment changes do not erase them. | High | Planned |

### 8.12 Epic EP-010 — Advanced Assessment Management

| Story ID | User Story | Priority | Status |
|---|---|---|---|
| US-047 | As a teacher, I want to configure assessment duration so that I can conduct timed examinations. | Medium | Planned |
| US-048 | As a teacher, I want to create larger assessments so that I can cover additional topics. | High | Planned |
| US-049 | As a teacher, I want to randomise questions so that assessment sequences can vary. | Medium | Planned |
| US-050 | As a teacher, I want to export reports so that I can maintain external assessment records. | Medium | Planned |
| US-051 | As a teacher, I want to configure marking schemes so that I can assign different question weights. | Medium | Planned |
| US-052 | As a teacher, I want context-aware answer evaluation so that alternative valid explanations can be considered. | Low | Planned |

### 8.13 User Story Summary

| Classification | Number of Stories |
|---|---|
| Total Epics | 10 |
| Total User Stories | 52 |
| Implemented | 37 |
| Pending Validation | 1 |
| Partially Implemented | 2 |
| Planned | 12 |

Implementation classifications describe the current
documented functionality and do not constitute
formal user acceptance or independent verification.

---

## 9. User Journeys and Workflows

### 9.1 User Journey Overview

User journeys describe the sequence of interactions
between users and the application while completing
specific assessment-related objectives.

Each user journey identifies the following:

- User or system actor.
- Objective.
- Preconditions.
- Interaction sequence.
- Expected outcome.
- Alternative or exception flows.
- Associated user stories.

### 9.2 UJ-001 — Quiz Creation Journey

| Attribute | Description |
|---|---|
| Journey ID | UJ-001 |
| Actor | Teacher |
| Objective | Create a new assessment |
| Precondition | Application is accessible; valid teacher credentials required |
| Related Stories | US-004 to US-012 |
| Outcome | Quiz is created and available in the Quiz Library |

#### Primary Workflow

1. Teacher opens the lessyouknow home page.
2. Teacher selects the Create Quiz option.
3. The application displays the quiz creation interface.
4. Teacher enters the quiz title.
5. Teacher selects a question type.
6. Teacher enters the question.
7. Teacher configures the required answer information.
8. Teacher adds additional questions if required.
9. Teacher submits the quiz creation form.
10. The application validates the submitted information.
11. The application stores the valid assessment.
12. The assessment becomes available in the Quiz Library.

#### Alternative and Exception Flows

- A blank quiz title should prevent quiz creation.
- Duplicate MCQ options should be rejected.
- Missing theoretical evaluation keywords should
  prevent successful quiz creation.
- Invalid assessment information should trigger
  an appropriate validation message.

#### Expected Outcome

A valid assessment is stored in the application
database and becomes available for participation.

### 9.3 UJ-002 — Quiz Participation Journey

| Attribute | Description |
|---|---|
| Journey ID | UJ-002 |
| Actor | Student |
| Objective | Complete an available assessment |
| Precondition | At least one quiz is available |
| Related Stories | US-014, US-015, US-018 to US-022 |
| Outcome | Assessment submitted for evaluation |

#### Primary Workflow

1. Student opens the application.
2. Student navigates to the Quiz Library.
3. Student selects an available assessment.
4. The application retrieves the assessment questions.
5. Student enters a participant name.
6. Student answers the available questions.
7. Student submits the assessment.
8. The application processes the submitted responses.
9. The application evaluates the assessment.
10. The application displays the calculated score.

#### Alternative and Exception Flows

- A blank participant name should prevent submission.
- An unavailable quiz should produce an appropriate
  error or unavailable-resource response.
- An empty Quiz Library should display an appropriate
  informational message.

#### Expected Outcome

The participant successfully completes an assessment
and receives the calculated result.

### 9.4 UJ-003 — Automated Evaluation Workflow

| Attribute | Description |
|---|---|
| Journey ID | UJ-003 |
| Actor | Automated Evaluation System |
| Objective | Evaluate submitted assessment responses |
| Precondition | A valid assessment submission is received |
| Related Stories | US-023 to US-026 |
| Outcome | Assessment score is calculated |

#### Primary Workflow

1. The system receives the submitted answers.
2. The system retrieves the assessment questions.
3. The system identifies each question type.
4. MCQ responses are compared with correct options.
5. Theoretical responses are checked against keywords.
6. The system calculates the keyword matching ratio.
7. The system applies the 60% evaluation threshold.
8. One mark is awarded for each correct response.
9. Zero marks are awarded for incorrect responses.
10. The system calculates the total assessment score.
11. The system records the assessment attempt.
12. The system records question-level response details.
13. The system returns the calculated result.

#### Example Evaluation

A theoretical question contains five predefined
evaluation keywords.

| Evaluation Attribute | Value |
|---|---|
| Total Evaluation Keywords | 5 |
| Matched Keywords | 3 |
| Keyword Matching Percentage | 60% |
| Required Threshold | 60% |
| Evaluation Outcome | Correct under configured rule |
| Marks Awarded | 1 |

Keyword matching does not independently establish
the conceptual correctness of an answer.

### 9.5 UJ-004 — Result Review Journey

| Attribute | Description |
|---|---|
| Journey ID | UJ-004 |
| Actor | Teacher |
| Objective | Review participant assessment results |
| Precondition | Assessment attempts are available; valid teacher credentials required |
| Related Stories | US-028 to US-031 |
| Outcome | Individual assessment performance is reviewed |

#### Primary Workflow

1. Teacher opens the application.
2. Teacher navigates to the Results module.
3. The application retrieves recorded attempts.
4. Teacher reviews participant names and quiz titles.
5. Teacher reviews recorded assessment scores.
6. Teacher selects an individual assessment attempt.
7. The application displays detailed responses.
8. Teacher compares submitted and expected answers.
9. Teacher reviews individual evaluation outcomes.

#### Alternative and Exception Flows

- An empty results list should display an
  appropriate informational message.
- An unavailable attempt should return an
  appropriate unavailable-resource response.

#### Expected Outcome

The teacher can review assessment performance
at both overall and question-specific levels.

### 9.6 UJ-005 — Dashboard Analytics Journey

| Attribute | Description |
|---|---|
| Journey ID | UJ-005 |
| Actor | Teacher |
| Objective | Analyse assessment performance |
| Precondition | Application is accessible; valid teacher credentials required |
| Related Stories | US-032 to US-036 |
| Outcome | Aggregate assessment statistics are displayed |

#### Primary Workflow

1. Teacher opens the application.
2. Teacher selects the Dashboard option.
3. The system retrieves assessment statistics.
4. The dashboard displays the total quiz count.
5. The dashboard displays the total attempt count.
6. The dashboard displays average performance.
7. The dashboard displays highest and lowest
   performance statistics.
8. Teacher reviews quiz-specific analytics.
9. Teacher identifies assessment performance trends
   supported by the available data.

#### Alternative and Exception Flows

- If no quizzes exist, an appropriate empty state
  should be displayed.
- If no attempts exist, the dashboard should handle
  unavailable statistics without calculation errors.

#### Expected Outcome

The teacher can review available assessment
performance statistics through a centralised interface.

### 9.7 UJ-006 — Theme Preference Journey

| Attribute | Description |
|---|---|
| Journey ID | UJ-006 |
| Actor | Application User |
| Objective | Change application appearance |
| Precondition | Application is accessible |
| Related Stories | US-037 to US-039 |
| Outcome | Preferred appearance theme is applied |

#### Primary Workflow

1. User opens the application.
2. User selects the theme toggle control.
3. The application switches the active theme.
4. The interface updates its visual appearance.
5. The application stores the preference locally
   when browser storage is available.
6. The preference is restored on subsequent visits
   when the stored value remains available.

#### Expected Outcome

The application provides a consistent appearance
according to the user's locally stored preference.

### 9.8 End-to-End Assessment Workflow

The following sequence represents the main
assessment lifecycle of lessyouknow.

    Teacher Opens lessyouknow
             |
             v
        Create Quiz
             |
             v
      Validate Quiz Data
             |
             v
      Store Quiz in Database
             |
             v
          Quiz Library
             |
             v
      Student Selects Quiz
             |
             v
       Submit Responses
             |
             v
       Automated Evaluation
             |
             v
        Calculate Score
             |
             v
       Record Assessment
             |
             v
       Display Student Result
             |
             v
      Teacher Reviews Reports
             |
             v
       Dashboard Analytics

This sequence represents the primary successful
assessment lifecycle. Reporting and dashboard
access are independent activities and do not
require a fixed navigation order.

### 9.9 Workflow Validation Requirements

Each documented workflow should be validated
against the following conditions:

- Successful completion.
- Invalid input handling.
- Empty data conditions.
- Missing resource handling.
- Database operation failures.
- Duplicate submission handling.
- Navigation consistency.
- Evaluation accuracy.
- Data recording accuracy.
- Appropriate user feedback.

Detailed validation scenarios and expected
results will be maintained within the test
case documentation.

---

## 10. Functional Requirements

### 10.1 Overview

Functional requirements define the operations,
behaviours and services that lessyouknow is expected
to provide to its users.

Each functional requirement is assigned a unique
identifier to support implementation tracking,
testing, requirement validation and traceability.

Requirements are classified according to their
priority and implementation status.

### 10.2 Requirement Priority Classification

| Priority | Description |
|---|---|
| Critical | Essential for completing the core assessment lifecycle |
| High | Important for product usability and operational effectiveness |
| Medium | Enhances the product experience and functionality |
| Low | Optional or longer-term product enhancement |

### 10.3 Application Navigation Requirements

| Requirement ID | Functional Requirement | Priority | Status |
|---|---|---|---|
| FR-001 | The system shall provide a browser-accessible home page. | Critical | Implemented |
| FR-002 | The system shall display the lessyouknow product identity. | Medium | Implemented |
| FR-003 | The system shall provide navigation to the quiz creation module. | Critical | Implemented |
| FR-004 | The system shall provide navigation to the Quiz Library. | Critical | Implemented |
| FR-005 | The system shall provide navigation to the Results module. | High | Implemented |
| FR-006 | The system shall provide navigation to the Teacher Dashboard. | High | Implemented |

### 10.4 Quiz Creation Requirements

| Requirement ID | Functional Requirement | Priority | Status |
|---|---|---|---|
| FR-007 | The system shall allow users to create a new quiz. | Critical | Implemented |
| FR-008 | The system shall allow users to enter a quiz title. | Critical | Implemented |
| FR-009 | The system shall reject blank quiz titles. | Critical | Implemented |
| FR-010 | The system shall support a minimum of one question per quiz. | Critical | Implemented |
| FR-011 | The system shall support a maximum of five questions per quiz in the current MVP. | Critical | Implemented |
| FR-012 | The system shall allow users to enter question descriptions. | Critical | Implemented |
| FR-013 | The system shall support multiple-choice questions. | Critical | Implemented |
| FR-014 | The system shall support theoretical questions. | Critical | Implemented |
| FR-015 | The system shall support mixed question types within a single assessment. | Critical | Implemented |
| FR-016 | The system shall allow users to configure the question type for individual questions. | High | Implemented |
| FR-017 | The system shall validate submitted quiz information before storage. | Critical | Implemented |
| FR-018 | The system shall store valid quizzes in the application database. | Critical | Implemented |

### 10.5 Multiple-Choice Question Requirements

| Requirement ID | Functional Requirement | Priority | Status |
|---|---|---|---|
| FR-019 | The system shall support four answer options for each MCQ. | Critical | Implemented |
| FR-020 | The system shall identify available options using A, B, C and D. | High | Implemented |
| FR-021 | The system shall allow one correct option per MCQ. | Critical | Implemented |
| FR-022 | The system shall reject duplicate answer options. | High | Implemented |
| FR-023 | The system shall validate required MCQ answer options. | Critical | Implemented |
| FR-024 | The system shall store the configured correct answer. | Critical | Implemented |
| FR-025 | The system shall present selectable answer options to participants. | Critical | Implemented |

### 10.6 Theoretical Question Requirements

| Requirement ID | Functional Requirement | Priority | Status |
|---|---|---|---|
| FR-026 | The system shall allow users to create theoretical questions. | Critical | Implemented |
| FR-027 | The system shall allow assessment creators to enter expected answers. | High | Implemented |
| FR-028 | The system shall allow assessment creators to define evaluation keywords. | Critical | Implemented |
| FR-029 | The system shall support comma-separated evaluation keywords. | High | Implemented |
| FR-030 | The system shall reject missing evaluation keywords. | Critical | Implemented |
| FR-031 | The system shall allow participants to enter written responses. | Critical | Implemented |
| FR-032 | The system shall store submitted theoretical responses. | Critical | Implemented |
| FR-033 | The system shall make expected answers available for assessment review. | High | Implemented |

### 10.7 Quiz Library Requirements

| Requirement ID | Functional Requirement | Priority | Status |
|---|---|---|---|
| FR-034 | The system shall display available quizzes in the Quiz Library. | Critical | Implemented |
| FR-035 | The system shall display quiz titles. | Critical | Implemented |
| FR-036 | The system shall display the number of questions in each quiz. | High | Implemented |
| FR-037 | The system shall allow participants to select a quiz. | Critical | Implemented |
| FR-038 | The system shall retrieve questions associated with the selected quiz. | Critical | Implemented |
| FR-039 | The system shall display an informational message when no quizzes are available. | Medium | Implemented |

### 10.8 Assessment Participation Requirements

| Requirement ID | Functional Requirement | Priority | Status |
|---|---|---|---|
| FR-040 | The system shall allow participants to enter their names. | Critical | Implemented |
| FR-041 | The system shall reject blank participant names. | Critical | Implemented |
| FR-042 | The system shall display the selected assessment title. | High | Implemented |
| FR-043 | The system shall display assessment questions. | Critical | Implemented |
| FR-044 | The system shall display answer controls appropriate to each question type. | Critical | Implemented |
| FR-045 | The system shall allow participants to submit assessment responses. | Critical | Implemented |
| FR-046 | The system shall associate submitted responses with the corresponding assessment. | Critical | Implemented |
| FR-047 | The system shall associate assessment attempts with the supplied participant name. | Critical | Implemented |

### 10.9 Automated Evaluation Requirements

| Requirement ID | Functional Requirement | Priority | Status |
|---|---|---|---|
| FR-048 | The system shall identify the question type before evaluation. | Critical | Implemented |
| FR-049 | The system shall compare MCQ responses against predefined correct options. | Critical | Implemented |
| FR-050 | The system shall retrieve configured theoretical evaluation keywords. | Critical | Implemented |
| FR-051 | The system shall evaluate theoretical responses using configured keyword matching. | Critical | Implemented |
| FR-052 | The system shall calculate the proportion of matched evaluation keywords. | Critical | Implemented |
| FR-053 | The system shall apply a minimum keyword matching threshold of 60%. | Critical | Implemented |
| FR-054 | The system shall award one mark for each response satisfying the evaluation rule. | Critical | Implemented |
| FR-055 | The system shall award zero marks for each unsuccessful response. | Critical | Implemented |
| FR-056 | The system shall calculate the total assessment score. | Critical | Implemented |
| FR-057 | The system shall determine the maximum available score from the number of questions. | Critical | Implemented |
| FR-058 | The system shall record individual question evaluation outcomes. | High | Implemented |

### 10.10 Result Management Requirements

| Requirement ID | Functional Requirement | Priority | Status |
|---|---|---|---|
| FR-059 | The system shall display the calculated assessment score following successful submission. | Critical | Implemented |
| FR-060 | The system shall display the maximum available assessment score. | High | Implemented |
| FR-061 | The system shall record assessment attempts. | Critical | Implemented |
| FR-062 | The system shall record assessment submission timestamps. | High | Implemented |
| FR-063 | The system shall display recorded attempts in the Results module. | High | Implemented |
| FR-064 | The system shall display participant names against recorded attempts. | High | Implemented |
| FR-065 | The system shall display the corresponding quiz title. | High | Implemented |
| FR-066 | The system shall display recorded assessment scores. | High | Implemented |
| FR-067 | The system shall provide access to individual attempt details. | High | Implemented |
| FR-068 | The system shall display submission timestamps in Indian Standard Time on assessment reports. | Medium | Implemented |

### 10.11 Detailed Report Requirements

| Requirement ID | Functional Requirement | Priority | Status |
|---|---|---|---|
| FR-069 | The system shall retrieve individual assessment attempt details. | High | Implemented |
| FR-070 | The system shall display questions associated with an assessment attempt. | High | Implemented |
| FR-071 | The system shall display submitted participant responses. | High | Implemented |
| FR-072 | The system shall display configured reference answers where applicable. | High | Implemented |
| FR-073 | The system shall display individual question evaluation outcomes. | High | Implemented |
| FR-074 | The system shall display overall assessment scores in detailed reports. | High | Implemented |

### 10.12 Dashboard and Analytics Requirements

| Requirement ID | Functional Requirement | Priority | Status |
|---|---|---|---|
| FR-075 | The system shall display the total number of available quizzes. | High | Implemented |
| FR-076 | The system shall display the total number of recorded attempts. | High | Implemented |
| FR-077 | The system shall calculate average assessment performance as a percentage. | High | Implemented |
| FR-078 | The system shall display the highest recorded performance percentage. | High | Implemented |
| FR-079 | The system shall display the lowest recorded performance percentage. | High | Implemented |
| FR-080 | The system shall provide quiz-specific performance statistics. | High | Implemented |
| FR-081 | The system shall display the number of attempts associated with each quiz. | High | Implemented |
| FR-082 | The system shall provide visual representation of assessment performance. | Medium | Implemented |

### 10.13 User Interface Requirements

| Requirement ID | Functional Requirement | Priority | Status |
|---|---|---|---|
| FR-083 | The system shall support a light appearance theme. | Medium | Implemented |
| FR-084 | The system shall support a dark appearance theme. | Medium | Implemented |
| FR-085 | The system shall allow users to switch between appearance themes. | Medium | Implemented |
| FR-086 | The system shall retain theme preferences using browser storage when available. | Medium | Implemented |
| FR-087 | The system shall provide visual feedback for user interactions. | Medium | Implemented |
| FR-088 | The system shall provide form validation feedback for invalid submissions. | High | Implemented |

### 10.14 Functional backlog and partial controls

The original backlog contains 17 requirements. Three now have limited teacher-facing controls. Their full acceptance criteria remain open.

| Requirement ID | Functional Requirement | Priority | Status |
|---|---|---|---|
| FR-089 | The system shall support user registration. | High | Planned |
| FR-090 | The system shall support secure user authentication. | High | Partially Implemented |
| FR-091 | The system shall enforce role-based access control. | High | Partially Implemented |
| FR-092 | The system shall enforce assessment ownership restrictions. | High | Planned |
| FR-093 | The system shall restrict access to participant results. | High | Partially Implemented |
| FR-094 | The system shall support quiz editing. | High | Planned |
| FR-095 | The system shall support quiz deletion. | High | Planned |
| FR-096 | The system shall support configurable assessment durations. | Medium | Planned |
| FR-097 | The system shall support assessment scheduling. | Medium | Planned |
| FR-098 | The system shall support question randomisation. | Medium | Planned |
| FR-099 | The system shall support configurable question limits. | High | Planned |
| FR-100 | The system shall support custom marking schemes. | Medium | Planned |
| FR-101 | The system shall support partial marking. | Medium | Planned |
| FR-102 | The system shall support assessment report exports. | Medium | Planned |
| FR-103 | The system shall support automated notifications. | Medium | Planned |
| FR-104 | The system shall support context-aware theoretical answer evaluation. | Low | Planned |
| FR-105 | The system shall support administrative user management. | High | Planned |

### 10.15 Functional Requirement Summary

| Classification | Count |
|---|---:|
| Implemented | 88 |
| Partially Implemented | 3 |
| Planned | 14 |
| Total Functional Requirements | 105 |

The implementation classifications are based on
documented application behaviour and development
records.

Individual requirements remain subject to formal
verification through requirement-linked test cases
and stakeholder acceptance.

---

## 11. Non-Functional Requirements

### 11.1 Overview

Non-functional requirements define the quality
attributes, operational expectations and performance
characteristics of lessyouknow.

These requirements establish measurable expectations
for product reliability, performance, security,
maintainability, usability and scalability.

The targets defined in this section are proposed
engineering benchmarks rather than verified
production performance guarantees.

### 11.2 Performance Requirements

| Requirement ID | Requirement | Proposed Target | Status |
|---|---|---|---|
| NFR-001 | Home page response time | P95 within 3 seconds | Validated (Local) |
| NFR-002 | Quiz Library response time | P95 within 3 seconds | Validated (Local) |
| NFR-003 | Quiz creation processing time | P95 within 3 seconds | Pending Validation |
| NFR-004 | Assessment submission and evaluation time | P95 within 2 seconds | Validated (Local) |
| NFR-005 | Results retrieval time | P95 within 3 seconds | Validated (Local) |
| NFR-006 | Dashboard retrieval time | P95 within 3 seconds | Validated (Local) |
| NFR-007 | Concurrent user capacity | 50 simultaneous participants | Validated (Local) |
| NFR-008 | Valid request success rate | At least 99% under defined workload | Validated (Local) |

Performance measurements should distinguish between
warm application execution and hosting cold starts.

Initial performance evaluation should use a
controlled local test environment.

Results obtained locally must not be presented
as verified cloud hosting capacity.

### 11.3 Scalability Requirements

| Requirement ID | Requirement | Proposed Target | Status |
|---|---|---|---|
| NFR-009 | Concurrent participation | Validate progressive workloads of 10, 25 and 50 users | Validated (Local) |
| NFR-010 | Assessment record growth | Evaluate application behaviour with 1,000 recorded attempts | Validated (Local) |
| NFR-011 | Database scalability | Support future migration to a managed relational database | Planned |
| NFR-012 | Infrastructure scalability | Support future hosting resource upgrades | Planned |
| NFR-013 | Concurrent response integrity | No missing or incorrectly associated successful submissions during controlled tests | Validated (Local) |

### 11.4 Reliability Requirements

| Requirement ID | Requirement | Proposed Target | Status |
|---|---|---|---|
| NFR-014 | Application availability | At least 99% monthly availability | Pending Validation |
| NFR-015 | Score calculation consistency | Identical inputs and rules produce identical scores | Pending Validation |
| NFR-016 | Response recording integrity | All acknowledged successful submissions are recorded correctly | Pending Validation |
| NFR-017 | Invalid input handling | Reject all documented invalid test inputs | Pending Validation |
| NFR-018 | Database failure handling | No false confirmation of successful submission | Pending Validation |
| NFR-019 | Duplicate submission protection | Prevent duplicate records caused by repeated processing of the same submission | Partially Implemented |
| NFR-020 | Data recovery | Recover assessment data from verified backups | Planned |

Client-side submission protection alone does not
guarantee server-side duplicate prevention.

### 11.5 Security Requirements

| Requirement ID | Requirement | Proposed Target | Status |
|---|---|---|---|
| NFR-021 | User authentication | Require verified identity for protected functions | Partially Implemented |
| NFR-022 | User authorisation | Enforce server-side role permissions | Partially Implemented |
| NFR-023 | Password protection | Store passwords using approved adaptive password hashing | Planned |
| NFR-024 | Transport security | Require HTTPS for public application access | Pending Validation |
| NFR-025 | Input security | Validate untrusted inputs at the server | Partially Implemented |
| NFR-026 | Database query security | Use parameterised database queries for user-supplied values | Pending Validation |
| NFR-027 | Cross-site scripting protection | Safely encode untrusted output | Pending Validation |
| NFR-028 | Cross-site request forgery protection | Validate anti-CSRF tokens for relevant state-changing requests | Implemented |
| NFR-029 | Session management | Implement secure session handling | Partially Implemented |
| NFR-030 | Sensitive information protection | Prevent unauthorised disclosure of personal information | Partially Implemented |
| NFR-031 | Error confidentiality | Prevent exposure of stack traces and sensitive internal information to public users | Pending Validation |
| NFR-032 | Audit logging | Record relevant security and administrative events | Planned |

### 11.6 Usability Requirements

| Requirement ID | Requirement | Proposed Target | Status |
|---|---|---|---|
| NFR-033 | Navigation usability | At least 90% successful completion of defined navigation tasks | Pending Validation |
| NFR-034 | Quiz creation usability | At least 95% successful completion of quiz creation tasks | Pending Validation |
| NFR-035 | User satisfaction | Average rating of at least 4 out of 5 | Pending Validation |
| NFR-036 | Interface consistency | Consistent navigation and visual conventions across primary interfaces | Pending Validation |
| NFR-037 | Validation feedback | Clear messages for documented invalid inputs | Pending Validation |
| NFR-038 | Theme usability | Maintain readable content in light and dark themes | Pending Validation |
| NFR-039 | Assessment completion usability | At least 90% completion of defined participation tasks | Pending Validation |

### 11.7 Compatibility Requirements

| Requirement ID | Requirement | Proposed Target | Status |
|---|---|---|---|
| NFR-040 | Google Chrome compatibility | Pass core workflows on the latest stable version at test time | Pending Validation |
| NFR-041 | Microsoft Edge compatibility | Pass core workflows on the latest stable version at test time | Pending Validation |
| NFR-042 | Mozilla Firefox compatibility | Pass core workflows on the latest stable version at test time | Pending Validation |
| NFR-043 | Safari compatibility | Pass core workflows on the latest stable version at test time | Pending Validation |
| NFR-044 | Mobile compatibility | Complete core workflows at 360px and 390px viewport widths | Pending Validation |
| NFR-045 | Tablet compatibility | Complete core workflows at a 768px viewport width | Pending Validation |
| NFR-046 | Desktop compatibility | Complete core workflows at 1366px and 1920px viewport widths | Pending Validation |

### 11.8 Accessibility Requirements

| Requirement ID | Requirement | Proposed Target | Status |
|---|---|---|---|
| NFR-047 | Keyboard navigation | Complete primary workflows without a mouse | Pending Validation |
| NFR-048 | Text contrast | Meet applicable WCAG 2.2 AA contrast requirements | Pending Validation |
| NFR-049 | Form accessibility | Provide programmatically associated labels for form controls | Pending Validation |
| NFR-050 | Focus visibility | Provide visible keyboard focus indicators | Pending Validation |
| NFR-051 | Screen reader support | Provide meaningful accessible names and structure | Pending Validation |
| NFR-052 | Text resizing | Preserve essential functionality at 200% text zoom | Pending Validation |

The above requirements represent proposed accessibility
objectives and do not establish WCAG compliance.

### 11.9 Maintainability Requirements

| Requirement ID | Requirement | Proposed Target | Status |
|---|---|---|---|
| NFR-053 | Source code management | Maintain application source code using Git | Implemented |
| NFR-054 | Remote repository | Maintain a GitHub repository | Implemented |
| NFR-055 | Dependency management | Maintain application dependency declarations | Implemented |
| NFR-056 | Automated testing | Maintain executable automated tests | Implemented |
| NFR-057 | Continuous integration | Execute automated tests through the configured CI workflow | Implemented |
| NFR-058 | Application documentation | Maintain setup, architecture and operational documentation | Implemented |
| NFR-059 | Requirement traceability | Maintain a requirement-to-test mapping | Implemented |
| NFR-060 | Code review | Require documented review before production changes | Planned |

### 11.10 Data Management Requirements

| Requirement ID | Requirement | Proposed Target | Status |
|---|---|---|---|
| NFR-061 | Data integrity | Maintain correct relationships between quizzes, questions and attempts | Pending Validation |
| NFR-062 | Data persistence | Preserve assessment data across application redeployments and restarts | Planned |
| NFR-063 | Data backup | Perform scheduled database backups | Planned |
| NFR-064 | Data restoration | Validate recovery using backup restoration tests | Planned |
| NFR-065 | Data retention | Establish documented retention and deletion policies | Planned |
| NFR-066 | Data minimisation | Collect only information necessary for approved assessment purposes | Pending Validation |
| NFR-067 | Timestamp consistency | Maintain consistent timestamp storage and display conventions | Pending Validation |

### 11.11 Deployment and Operational Requirements

| Requirement ID | Requirement | Proposed Target | Status |
|---|---|---|---|
| NFR-068 | Cloud deployment | Maintain an accessible deployed prototype | Implemented |
| NFR-069 | Deployment automation | Automatically deploy configured production branch updates | Implemented |
| NFR-070 | Production application server | Use a WSGI application server for deployed execution | Implemented |
| NFR-071 | Application monitoring | Monitor availability and application failures | Planned |
| NFR-072 | Deployment recovery | Maintain a tested rollback procedure | Planned |
| NFR-073 | Environment separation | Separate development, testing and production environments | Planned |
| NFR-074 | Operational logging | Maintain appropriate operational and diagnostic logs | Partially Implemented |
| NFR-075 | Release validation | Complete documented release checks before production delivery | Planned |

### 11.12 Non-Functional Requirement Summary

| Quality Attribute | Requirement Count |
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
| Total | 75 |

### 11.13 Non-Functional Validation Strategy

Non-functional requirements should be evaluated
using appropriate testing and monitoring techniques.

| Quality Attribute | Proposed Validation Method |
|---|---|
| Performance | Response time measurement |
| Scalability | Controlled load testing |
| Reliability | Failure and recovery testing |
| Security | Security review and authorised testing |
| Usability | User task completion testing |
| Compatibility | Cross-browser and device testing |
| Accessibility | Automated and manual accessibility testing |
| Maintainability | Code and documentation review |
| Data Management | Database integrity and recovery testing |
| Deployment | Deployment and operational verification |

### 11.14 Performance Testing Policy

Performance testing should initially be conducted
in an isolated local environment using synthetic
assessment data.

Testing should progressively increase simulated
user workloads while recording:

- Total requests.
- Successful requests.
- Failed requests.
- Average response time.
- Minimum response time.
- Maximum response time.
- Median response time.
- 95th percentile response time.
- Requests per second.
- Database operation failures.
- Successful submission integrity.
- Application resource utilisation.

Public deployment load testing must only be
conducted with appropriate authorisation and
in compliance with the hosting provider's terms
and resource limitations.

---

## 12. Feature Specifications

### 12.1 Overview

Feature specifications define the expected behaviour,
inputs, processing requirements, outputs, validation
conditions and exception scenarios associated with
individual product features.

Each feature is assigned a unique feature identifier
to support product development and testing.

### 12.2 Feature Inventory

| Feature ID | Feature Name | Related Epic |
|---|---|---|
| FTR-001 | Home and Navigation | EP-001 |
| FTR-002 | Quiz Creation | EP-002 |
| FTR-003 | Multiple-Choice Questions | EP-002 |
| FTR-004 | Theoretical Questions | EP-002 |
| FTR-005 | Quiz Library | EP-003 |
| FTR-006 | Assessment Participation | EP-004 |
| FTR-007 | Automated MCQ Evaluation | EP-005 |
| FTR-008 | Automated Theoretical Evaluation | EP-005 |
| FTR-009 | Score Calculation | EP-005 |
| FTR-010 | Immediate Results | EP-006 |
| FTR-011 | Attempt Recording | EP-006 |
| FTR-012 | Detailed Assessment Reports | EP-006 |
| FTR-013 | Teacher Dashboard | EP-007 |
| FTR-014 | Theme Management | EP-008 |
| FTR-015 | Input Validation | EP-002 / EP-004 |

### 12.3 FTR-001 — Home and Navigation

| Attribute | Specification |
|---|---|
| Primary Actor | Application User |
| Priority | High |
| Status | Implemented |
| Related Requirements | FR-001 to FR-006 |
| Related User Stories | US-001 to US-003 |

**Description**

Provides the primary entry point to lessyouknow and
allows users to navigate between application modules.

**Inputs**

- Application URL.
- Navigation selection.

**Processing**

1. Receive the application request.
2. Load the home page.
3. Display available navigation controls.
4. Process the selected navigation destination.

**Outputs**

- Home page.
- Product introduction.
- Navigation controls.
- Selected application interface.

### 12.4 FTR-002 — Quiz Creation

| Attribute | Specification |
|---|---|
| Primary Actor | Teacher |
| Priority | Critical |
| Status | Implemented |
| Related Requirements | FR-007 to FR-018 |
| Related User Stories | US-004 to US-012 |

**Description**

Allows assessment creators to create quizzes
containing one to five questions.

**Inputs**

- Quiz title.
- Question descriptions.
- Question types.
- Answer options.
- Correct answers.
- Expected theoretical answers.
- Evaluation keywords.

**Processing**

1. Retrieve submitted quiz information.
2. Validate the quiz title.
3. Validate the configured questions.
4. Identify individual question types.
5. Validate corresponding answer information.
6. Store the quiz.
7. Associate questions with the stored quiz.
8. Make the quiz available in the Quiz Library.

**Outputs**

- Stored quiz record.
- Associated question records.
- Availability in the Quiz Library.

**Validation Rules**

- Quiz title must not be blank.
- At least one valid question must be provided.
- The current MVP supports up to five questions.
- Required answer information must be supplied.

### 12.5 FTR-003 — Multiple-Choice Questions

| Attribute | Specification |
|---|---|
| Primary Actor | Teacher |
| Priority | Critical |
| Status | Implemented |
| Related Requirements | FR-019 to FR-025 |
| Related User Stories | US-006, US-009 |

**Inputs**

- Question description.
- Option A.
- Option B.
- Option C.
- Option D.
- Correct option identifier.

**Processing**

1. Validate the question description.
2. Validate all four answer options.
3. Validate option uniqueness.
4. Validate the correct option identifier.
5. Store the question and evaluation information.

**Outputs**

- Configured multiple-choice question.

**Validation Rules**

- Four answer options are required.
- Answer options must be distinct.
- A single correct option must be configured.

### 12.6 FTR-004 — Theoretical Questions

| Attribute | Specification |
|---|---|
| Primary Actor | Teacher |
| Priority | Critical |
| Status | Implemented |
| Related Requirements | FR-026 to FR-033 |
| Related User Stories | US-007, US-010, US-011 |

**Inputs**

- Theoretical question.
- Expected answer.
- Comma-separated evaluation keywords.

**Processing**

1. Receive the question information.
2. Identify the theoretical question type.
3. Validate the evaluation keywords.
4. Store the question and reference information.
5. Associate the question with its corresponding quiz.

**Outputs**

- Configured theoretical question.
- Stored reference answer.
- Stored evaluation keywords.

**Evaluation Limitation**

The expected answer provides reference information
for assessment review.

Automated scoring is determined using configured
evaluation keywords rather than semantic comparison
with the expected answer.

### 12.7 FTR-005 — Quiz Library

| Attribute | Specification |
|---|---|
| Primary Actor | Teacher / Student |
| Priority | Critical |
| Status | Implemented |
| Related Requirements | FR-034 to FR-039 |
| Related User Stories | US-013 to US-015 |

**Inputs**

- Quiz Library access request.
- Selected quiz identifier.

**Processing**

1. Retrieve available quizzes.
2. Retrieve associated question counts.
3. Display available assessments.
4. Process the selected quiz identifier.
5. Retrieve the selected assessment.

**Outputs**

- Available quiz list.
- Quiz titles.
- Question counts.
- Assessment access controls.

**Exception Scenario**

If no quizzes are available, an informational
empty state should be displayed.

### 12.8 FTR-006 — Assessment Participation

| Attribute | Specification |
|---|---|
| Primary Actor | Student |
| Priority | Critical |
| Status | Implemented |
| Related Requirements | FR-040 to FR-047 |
| Related User Stories | US-018 to US-022 |

**Inputs**

- Selected quiz.
- Participant name.
- Multiple-choice responses.
- Theoretical responses.

**Processing**

1. Retrieve the selected assessment.
2. Display assessment questions.
3. Collect the participant name.
4. Collect question responses.
5. Validate submitted participant information.
6. Submit responses for automated evaluation.

**Outputs**

- Submitted assessment data.
- Evaluation request.

**Validation Rules**

A blank participant name must not be accepted.

The supplied participant name does not constitute
verified user identity.

### 12.9 FTR-007 — Automated MCQ Evaluation

| Attribute | Specification |
|---|---|
| Primary Actor | Automated Evaluation System |
| Priority | Critical |
| Status | Implemented |
| Related Requirements | FR-048, FR-049, FR-054, FR-055 |
| Related User Story | US-023 |

**Inputs**

- Participant-selected option.
- Configured correct option.

**Evaluation Logic**

IF selected answer equals correct answer:

    Award 1 mark.

ELSE:

    Award 0 marks.

**Outputs**

- Individual question evaluation outcome.
- Awarded mark.

**Example**

| Attribute | Value |
|---|---|
| Question | Which language is used with Flask? |
| Option A | Python |
| Option B | Java |
| Option C | C++ |
| Option D | Swift |
| Correct Option | A |
| Submitted Option | A |
| Result | Correct |
| Marks Awarded | 1 |

### 12.10 FTR-008 — Automated Theoretical Evaluation

| Attribute | Specification |
|---|---|
| Primary Actor | Automated Evaluation System |
| Priority | Critical |
| Status | Implemented |
| Related Requirements | FR-050 to FR-055 |
| Related User Story | US-024 |
| Evaluation Threshold | 60% |

**Inputs**

- Submitted theoretical response.
- Teacher-defined evaluation keywords.
- Configured evaluation threshold.

**Processing**

1. Retrieve the submitted theoretical response.
2. Retrieve the configured evaluation keywords.
3. Prepare keywords and response for matching.
4. Identify matching keywords.
5. Calculate the keyword matching ratio.
6. Compare the calculated ratio with the threshold.
7. Determine the evaluation outcome.
8. Record the awarded mark.

**Calculation Formula**

Keyword Matching Percentage =
(Matched Keywords / Total Evaluation Keywords) × 100

**Evaluation Logic**

IF keyword matching percentage >= 60%:

    Award 1 mark.

ELSE:

    Award 0 marks.

**Example**

Question:

What is cloud computing?

Configured Keywords:

- Internet
- Servers
- Storage
- Computing
- Resources

Submitted Answer:

Cloud computing provides computing resources
through the internet.

| Evaluation Attribute | Value |
|---|---|
| Total Keywords | 5 |
| Matched Keywords | 3 |
| Matched Terms | Computing, Resources, Internet |
| Matching Percentage | 60% |
| Required Threshold | 60% |
| Evaluation Outcome | Correct under configured rule |
| Marks Awarded | 1 |

**Evaluation Boundary Examples**

| Total Keywords | Matched Keywords | Match Percentage | Marks |
|---|---|---|---|
| 5 | 0 | 0% | 0 |
| 5 | 1 | 20% | 0 |
| 5 | 2 | 40% | 0 |
| 5 | 3 | 60% | 1 |
| 5 | 4 | 80% | 1 |
| 5 | 5 | 100% | 1 |

**Known Limitations**

- Keyword matching does not establish semantic accuracy.
- Alternative valid terminology may not be recognised.
- Incorrect statements may contain matching keywords.
- Context and negation may not be interpreted.
- Partial marks are not supported.
- Evaluation quality depends on keyword selection.

The current evaluation mechanism is rule-based
and must not be represented as an artificial
intelligence or machine learning model.

### 12.11 FTR-009 — Score Calculation

| Attribute | Specification |
|---|---|
| Primary Actor | Automated Evaluation System |
| Priority | Critical |
| Status | Implemented |
| Related Requirements | FR-054 to FR-058 |
| Related User Stories | US-025, US-026 |

**Inputs**

- Individual question evaluation outcomes.
- Total number of assessment questions.

**Processing**

1. Initialise the assessment score.
2. Retrieve individual evaluation outcomes.
3. Sum the marks awarded.
4. Determine the maximum available score.
5. Return the calculated result.

**Calculation Formula**

Total Score = Sum of Individual Question Marks

Maximum Score = Total Number of Questions

Performance Percentage =
(Total Score / Maximum Score) × 100

**Example**

| Question | Evaluation | Marks |
|---|---|---|
| Question 1 | Correct | 1 |
| Question 2 | Incorrect | 0 |
| Question 3 | Correct | 1 |
| Question 4 | Correct | 1 |
| Question 5 | Correct | 1 |

Total Score: 4/5

Performance Percentage: 80%

### 12.12 FTR-010 — Immediate Results

| Attribute | Specification |
|---|---|
| Primary Actor | Student |
| Priority | Critical |
| Status | Implemented |
| Related Requirements | FR-059, FR-060 |
| Related User Story | US-027 |

**Inputs**

- Evaluated assessment score.
- Maximum available score.
- Participant information.

**Processing**

1. Retrieve calculated assessment results.
2. Prepare participant result information.
3. Display the calculated score.

**Outputs**

- Assessment result page.
- Participant score.
- Maximum available score.

### 12.13 FTR-011 — Attempt Recording

| Attribute | Specification |
|---|---|
| Primary Actor | Application System |
| Priority | Critical |
| Status | Implemented |
| Related Requirements | FR-061 to FR-068 |
| Related User Stories | US-028, US-029 |

**Inputs**

- Quiz identifier.
- Participant name.
- Submitted responses.
- Evaluation outcomes.
- Calculated score.
- Submission timestamp.

**Processing**

1. Create an assessment attempt record.
2. Associate the attempt with the relevant quiz.
3. Associate responses with the attempt.
4. Record question-level evaluation outcomes.
5. Make recorded information available for review.

**Outputs**

- Assessment attempt record.
- Individual response records.
- Submission timestamp.
- Results list entry.

**Storage Limitation**

Records are retained only while the underlying
application database remains available.

The current cloud deployment does not guarantee
data retention across infrastructure restarts
or redeployments.

### 12.14 FTR-012 — Detailed Assessment Reports

| Attribute | Specification |
|---|---|
| Primary Actor | Teacher |
| Priority | High |
| Status | Implemented |
| Related Requirements | FR-069 to FR-074 |
| Related User Stories | US-030, US-031 |

**Inputs**

- Selected assessment attempt identifier.

**Processing**

1. Retrieve assessment attempt information.
2. Retrieve associated participant responses.
3. Retrieve reference answer information.
4. Retrieve evaluation outcomes.
5. Present question-level assessment details.

**Outputs**

- Participant name.
- Assessment title.
- Recorded score.
- Submission timestamp.
- Individual questions.
- Submitted responses.
- Reference answers.
- Evaluation outcomes.

**Security Limitation**

The shared teacher credential protects reports. Individual teacher accounts and record ownership checks are still required.

### 12.15 FTR-013 — Teacher Dashboard

| Attribute | Specification |
|---|---|
| Primary Actor | Teacher |
| Priority | High |
| Status | Implemented |
| Related Requirements | FR-075 to FR-082 |
| Related User Stories | US-032 to US-036 |

**Inputs**

- Available quiz records.
- Recorded assessment attempts.
- Assessment scores.
- Available question counts.

**Processing**

1. Retrieve available assessment information.
2. Count available quizzes.
3. Count recorded assessment attempts.
4. Calculate assessment performance percentages.
5. Calculate average performance.
6. Identify highest and lowest performance.
7. Calculate quiz-specific statistics.
8. Prepare dashboard visualisations.

**Outputs**

- Total quizzes.
- Total assessment attempts.
- Average performance percentage.
- Highest performance percentage.
- Lowest performance percentage.
- Quiz-specific performance statistics.
- Performance visualisations.

**Exception Scenarios**

The dashboard should handle:

- No available quizzes.
- No recorded assessment attempts.
- Quizzes without submissions.
- Unavailable statistical values.

Undefined averages should not be interpreted
as measured learner performance.

### 12.16 FTR-014 — Theme Management

| Attribute | Specification |
|---|---|
| Primary Actor | Application User |
| Priority | Medium |
| Status | Implemented |
| Related Requirements | FR-083 to FR-086 |
| Related User Stories | US-038, US-039 |

**Inputs**

- Theme toggle interaction.
- Existing browser theme preference.

**Processing**

1. Retrieve the current appearance preference.
2. Apply the selected appearance theme.
3. Update the user interface.
4. Store the preference locally when supported.
5. Restore the preference on subsequent visits
   when the stored value remains available.

**Outputs**

- Light appearance theme.
- Dark appearance theme.
- Locally stored theme preference.

### 12.17 FTR-015 — Input Validation

| Attribute | Specification |
|---|---|
| Primary Actor | Application System |
| Priority | Critical |
| Status | Implemented |
| Related Requirements | FR-009, FR-017, FR-022, FR-023, FR-030, FR-041, FR-088 |
| Related User Story | US-012 |

**Purpose**

Prevent invalid assessment information from
being accepted or stored during supported workflows.

**Validation Matrix**

| Validation ID | Input Condition | Expected Behaviour |
|---|---|---|
| VAL-001 | Blank quiz title | Reject submission |
| VAL-002 | Missing assessment questions | Reject submission |
| VAL-003 | Missing required MCQ options | Reject submission |
| VAL-004 | Duplicate MCQ options | Reject submission |
| VAL-005 | Invalid correct answer identifier | Reject submission |
| VAL-006 | Missing theoretical evaluation keywords | Reject submission |
| VAL-007 | Blank participant name | Reject submission |
| VAL-008 | Invalid quiz identifier | Return an appropriate error response |
| VAL-009 | Invalid assessment attempt identifier | Return an appropriate error response |
| VAL-010 | Unavailable assessment | Display an appropriate unavailable-resource response |

The validation matrix describes expected product
behaviour. Each validation condition requires
independent verification through positive and
negative test cases.

### 12.18 Feature Specification Summary

| Classification | Count |
|---|---:|
| Core Feature Specifications | 15 |
| Defined Input Validation Scenarios | 10 |
| Related Product Epics Covered | 8 |

Feature specifications are intended to guide
development, maintenance, testing and future
product enhancement.

Formal requirement coverage will be documented
through the Requirements Traceability Matrix (RTM).

---

## 13. UI/UX Requirements

### 13.1 Overview

The user interface and user experience requirements
define the visual appearance, interaction behaviour,
navigation structure and usability expectations
of lessyouknow.

The application is designed to provide a modern,
minimal, consistent and intuitive assessment
experience across its primary interfaces.

The design prioritises readability, simplicity,
visual hierarchy and efficient task completion.

### 13.2 Design Objectives

| Objective ID | Design Objective |
|---|---|
| UXO-001 | Minimise unnecessary user interactions |
| UXO-002 | Maintain consistent visual identity |
| UXO-003 | Improve content readability |
| UXO-004 | Simplify assessment creation |
| UXO-005 | Simplify assessment participation |
| UXO-006 | Provide clear interaction feedback |
| UXO-007 | Maintain visual consistency across modules |
| UXO-008 | Support multiple screen sizes |
| UXO-009 | Support light and dark appearance preferences |
| UXO-010 | Improve application accessibility |

### 13.3 Design Philosophy

lessyouknow follows a minimal and contemporary
interface design approach incorporating:

- Clean visual layouts.
- Soft gradient backgrounds.
- Rounded interface components.
- Glass-style navigation elements.
- Consistent spacing.
- Clear typography hierarchy.
- Subtle interface animations.
- Consistent iconography.
- Responsive layout principles.
- Light and dark appearance themes.

The interface aims to minimise visual distractions
while maintaining sufficient emphasis on primary
user actions.

### 13.4 Visual Design System

| Design Element | Specification |
|---|---|
| Product Identity | lessyouknow |
| Tagline | find out how much. |
| Primary Colour Family | Violet and purple |
| Secondary Colour Family | Blue and lavender |
| Background Style | Soft gradient and neutral backgrounds |
| Light Theme | Light surfaces with dark foreground text |
| Dark Theme | Dark surfaces with light foreground text |
| Heading Typography | Plus Jakarta Sans |
| Body Typography | Inter |
| Iconography | Lucide Icons |
| Component Style | Rounded and card-based |
| Navigation Style | Consistent top navigation |
| Interaction Style | Subtle animated transitions |
| Layout Approach | Responsive web design |

Exact design tokens, colour values, breakpoints
and component dimensions should be maintained
within the application stylesheet and supporting
technical documentation.

### 13.5 Screen Inventory

| Screen ID | Screen Name | Purpose |
|---|---|---|
| SCR-001 | Home Page | Introduce the product and provide navigation |
| SCR-002 | Create Quiz | Configure new assessments |
| SCR-003 | Quiz Library | Display available assessments |
| SCR-004 | Take Quiz | Collect participant responses |
| SCR-005 | Result Page | Display calculated assessment scores |
| SCR-006 | Results Listing | Display recorded assessment attempts |
| SCR-007 | Attempt Details | Display question-level assessment reports |
| SCR-008 | Teacher Dashboard | Display assessment analytics |

The inventory covers the primary assessment
workflows of the current prototype.

### 13.6 Navigation Requirements

| Requirement ID | Requirement |
|---|---|
| UI-001 | The application shall provide consistent primary navigation. |
| UI-002 | The product identity shall be displayed consistently. |
| UI-003 | Users shall be able to navigate to the home page. |
| UI-004 | Users shall be able to access the Quiz Library. |
| UI-005 | Users shall be able to access the quiz creation interface. |
| UI-006 | Users shall be able to access the Results module. |
| UI-007 | Users shall be able to access the Teacher Dashboard. |
| UI-008 | Users shall be able to switch appearance themes. |
| UI-009 | Navigation controls should provide clear visual feedback. |
| UI-010 | Navigation should remain usable at supported screen sizes. |

### 13.7 Screen-Level Requirements

#### 13.7.1 SCR-001 — Home Page

The home page should contain:

- lessyouknow product identity.
- Product introduction.
- Product tagline.
- Primary call-to-action controls.
- Quiz creation navigation.
- Quiz Library navigation.
- Product feature highlights.
- Application navigation.
- Appearance theme control.
- Footer information.

Any illustrative dashboard information displayed
on the home page should be clearly distinguishable
from actual assessment analytics.

#### 13.7.2 SCR-002 — Create Quiz

The quiz creation interface should contain:

- Quiz title input.
- Question configuration components.
- Question type selection.
- Question description inputs.
- Multiple-choice answer fields.
- Correct answer selection.
- Expected theoretical answer input.
- Evaluation keyword input.
- Quiz creation submission control.
- Input validation feedback.

Question-specific input fields should be displayed
according to the selected question type.

#### 13.7.3 SCR-003 — Quiz Library

The Quiz Library should contain:

- Available assessment titles.
- Assessment question counts.
- Assessment selection controls.
- Consistent quiz presentation.
- Appropriate empty-state information.

#### 13.7.4 SCR-004 — Take Quiz

The assessment participation interface should
contain:

- Assessment title.
- Participant name input.
- Numbered assessment questions.
- Multiple-choice selection controls.
- Theoretical answer input fields.
- Assessment submission control.
- Appropriate validation feedback.

Correct answers and evaluation keywords must
not be disclosed through the participation
interface before submission.

#### 13.7.5 SCR-005 — Result Page

The result interface should contain:

- Assessment completion information.
- Participant information where applicable.
- Calculated assessment score.
- Maximum available score.
- Relevant navigation controls.

The result presentation should clearly distinguish
between the awarded score and maximum score.

#### 13.7.6 SCR-006 — Results Listing

The Results interface should contain:

- Participant names.
- Assessment titles.
- Recorded assessment scores.
- Submission timestamps.
- Attempt detail navigation.
- Appropriate empty-state information.

#### 13.7.7 SCR-007 — Attempt Details

The detailed assessment report should contain:

- Participant information.
- Assessment title.
- Overall score.
- Submission timestamp.
- Individual questions.
- Submitted responses.
- Correct or expected answers.
- Question-level evaluation outcomes.

#### 13.7.8 SCR-008 — Teacher Dashboard

The Teacher Dashboard should contain:

- Total quiz count.
- Total assessment attempt count.
- Average performance.
- Highest performance.
- Lowest performance.
- Quiz-specific statistics.
- Performance visualisations.
- Appropriate empty-state information.

### 13.8 Interaction Requirements

| Requirement ID | Requirement |
|---|---|
| UI-011 | Interactive controls should provide hover feedback where applicable. |
| UI-012 | Interactive controls should provide visible keyboard focus. |
| UI-013 | Form controls should have clear descriptive labels. |
| UI-014 | Primary actions should be visually distinguishable. |
| UI-015 | Invalid inputs should produce understandable feedback. |
| UI-016 | Successful operations should provide clear confirmation. |
| UI-017 | Repeated submission risks should be minimised. |
| UI-018 | Theme changes should update the visible interface. |
| UI-019 | Interface animations should not interfere with task completion. |
| UI-020 | Users should not depend exclusively on colour to understand information. |

### 13.9 Responsive Design Requirements

| Device Category | Proposed Test Width | Expected Behaviour |
|---|---:|---|
| Small Smartphone | 360px | Usable single-column layout |
| Standard Smartphone | 390px | Readable and accessible controls |
| Tablet | 768px | Adapted content arrangement |
| Laptop | 1366px | Complete desktop interface |
| Desktop | 1920px | Consistent content alignment |

Responsive design requirements include:

- Avoid unintended horizontal scrolling.
- Prevent overlapping interface components.
- Maintain readable text.
- Preserve essential navigation functionality.
- Maintain accessible form controls.
- Adapt card layouts to available screen space.
- Preserve assessment functionality across devices.

Cross-device compatibility remains subject to
formal validation.

### 13.10 User Experience Validation

The interface should be evaluated using:

- Task completion testing.
- Navigation testing.
- Form interaction testing.
- Cross-browser testing.
- Responsive layout testing.
- Accessibility testing.
- Light and dark theme testing.
- User feedback collection.

The requirements in this section describe intended
interface behaviour and do not establish formal
usability or accessibility compliance.

---

## 14. Business and Evaluation Logic

### 14.1 Overview

Business and evaluation logic defines the operational
rules, mathematical calculations and decision-making
conditions governing lessyouknow.

These rules support consistent quiz creation,
assessment participation, automated evaluation,
result generation and performance reporting.

### 14.2 Quiz Creation Rules

| Rule ID | Business Rule |
|---|---|
| EL-001 | Every created quiz must contain a non-empty title. |
| EL-002 | Every created quiz must contain at least one valid question. |
| EL-003 | The current MVP supports a maximum of five questions per quiz. |
| EL-004 | Every configured question must have a supported question type. |
| EL-005 | Supported question types are MCQ and theoretical. |
| EL-006 | Each MCQ must contain four valid options. |
| EL-007 | MCQ options must be distinct. |
| EL-008 | Each MCQ must contain one configured correct answer. |
| EL-009 | Theoretical questions must contain valid evaluation keywords. |
| EL-010 | A quiz may contain both supported question types. |

### 14.3 Assessment Participation Rules

| Rule ID | Business Rule |
|---|---|
| EL-011 | Participants must select an available assessment. |
| EL-012 | Participants must provide a non-empty name. |
| EL-013 | Responses must be associated with the selected assessment. |
| EL-014 | Responses must be evaluated against the corresponding questions. |
| EL-015 | Successfully processed submissions must generate assessment results. |
| EL-016 | Each recorded attempt must be associated with a quiz. |
| EL-017 | Each recorded attempt must contain a submission timestamp. |

Participant names are supplied by users and do
not constitute authenticated identities.

### 14.4 Multiple-Choice Evaluation Logic

The multiple-choice evaluation mechanism compares
the participant-selected answer with the configured
correct answer.

#### Evaluation Formula

    Marks = 1, if Submitted Answer = Correct Answer
    Marks = 0, otherwise

#### Decision Table

| Submitted Answer | Correct Answer | Outcome | Marks |
|---|---|---|---:|
| A | A | Correct | 1 |
| B | A | Incorrect | 0 |
| C | A | Incorrect | 0 |
| D | A | Incorrect | 0 |

#### Evaluation Rules

| Rule ID | Business Rule |
|---|---|
| EL-018 | A correct MCQ response receives one mark. |
| EL-019 | An incorrect MCQ response receives zero marks. |
| EL-020 | Negative marking is not applied. |
| EL-021 | Partial marking is not applied. |

### 14.5 Theoretical Answer Evaluation Logic

lessyouknow uses a deterministic keyword-based
evaluation mechanism for theoretical responses.

The mechanism compares the submitted response
against a predefined set of teacher-configured
evaluation keywords.

It does not use machine learning, large language
models or semantic reasoning.

#### 14.5.1 Evaluation Parameters

| Parameter | Value |
|---|---|
| Evaluation Method | Keyword Matching |
| Keyword Input Format | Comma-Separated |
| Minimum Matching Threshold | 60% |
| Maximum Marks Per Question | 1 |
| Minimum Marks Per Question | 0 |
| Partial Marking | Not Supported |
| Negative Marking | Not Supported |
| Expected Answer Usage | Reference and Review |
| Semantic Evaluation | Not Supported |

#### 14.5.2 Keyword Matching Formula

Let:

- K = Total number of valid configured keywords.
- M = Number of configured keywords matched.
- P = Keyword matching percentage.
- T = Required evaluation threshold.

    P = (M / K) × 100

    T = 60%

The calculation requires K greater than zero.

#### 14.5.3 Evaluation Decision

    IF P >= 60:
        Marks = 1
    ELSE:
        Marks = 0

#### 14.5.4 Minimum Keyword Requirement

The minimum number of matches required can be
expressed mathematically as:

    Minimum Required Matches = Ceiling(0.60 × K)

The ceiling function rounds a fractional result
upward to the nearest integer.

| Configured Keywords | Minimum Matches Required | Minimum Achievable Passing Percentage |
|---:|---:|---:|
| 1 | 1 | 100% |
| 2 | 2 | 100% |
| 3 | 2 | 66.67% |
| 4 | 3 | 75% |
| 5 | 3 | 60% |
| 6 | 4 | 66.67% |
| 7 | 5 | 71.43% |
| 8 | 5 | 62.50% |
| 9 | 6 | 66.67% |
| 10 | 6 | 60% |

Percentages are rounded for presentation only.

Evaluation decisions should use the underlying
ratio without prematurely rounding percentages.

#### 14.5.5 Successful Evaluation Example

Question:

What is a database?

Configured Keywords:

- Data
- Organised
- Stored
- Collection
- Information

Submitted Response:

A database is an organised collection of data.

| Parameter | Value |
|---|---|
| Total Keywords | 5 |
| Matched Keywords | 3 |
| Matching Percentage | 60% |
| Required Threshold | 60% |
| Evaluation Outcome | Correct under configured rule |
| Marks Awarded | 1 |

#### 14.5.6 Unsuccessful Evaluation Example

Question:

What is a database?

Submitted Response:

A database contains information and data.

| Parameter | Value |
|---|---|
| Total Keywords | 5 |
| Matched Keywords | 2 |
| Matching Percentage | 40% |
| Required Threshold | 60% |
| Evaluation Outcome | Incorrect under configured rule |
| Marks Awarded | 0 |

#### 14.5.7 Evaluation Rules

| Rule ID | Business Rule |
|---|---|
| EL-022 | Evaluation keywords must be configured before assessment participation. |
| EL-023 | The matching threshold is 60%. |
| EL-024 | Responses meeting or exceeding the threshold receive one mark. |
| EL-025 | Responses below the threshold receive zero marks. |
| EL-026 | Expected answers are used as reference information. |
| EL-027 | Awarded marks cannot exceed one per question. |
| EL-028 | Evaluation must not divide by zero when keywords are unavailable. |

### 14.6 Total Score Calculation

The total assessment score is calculated by
adding marks awarded for individual questions.

Let:

- N = Total number of assessment questions.
- S = Total score obtained.
- Mi = Marks awarded for question i.

    S = M1 + M2 + M3 + ... + Mn

    Maximum Score = N

    0 <= S <= N

### 14.7 Assessment Percentage Calculation

    Assessment Percentage = (S / N) × 100

The calculation requires at least one valid
assessment question.

| Total Questions | Correct Answers | Score | Percentage |
|---:|---:|---|---:|
| 1 | 1 | 1/1 | 100% |
| 2 | 1 | 1/2 | 50% |
| 3 | 2 | 2/3 | 66.67% |
| 4 | 3 | 3/4 | 75% |
| 5 | 4 | 4/5 | 80% |
| 5 | 5 | 5/5 | 100% |
| 5 | 0 | 0/5 | 0% |

### 14.8 Dashboard Calculation Logic

#### 14.8.1 Total Quizzes

    Total Quizzes = Count of Available Quiz Records

#### 14.8.2 Total Attempts

    Total Attempts = Count of Recorded Assessment Attempts

#### 14.8.3 Average Performance

The intended calculation uses individual assessment
percentages to account for assessments of different
lengths.

    Average Performance =
    Sum of Individual Attempt Percentages /
    Number of Valid Attempts

#### 14.8.4 Highest Performance

    Highest Performance =
    Maximum Recorded Attempt Percentage

#### 14.8.5 Lowest Performance

    Lowest Performance =
    Minimum Recorded Attempt Percentage

#### 14.8.6 Example Dashboard Calculation

| Participant | Score | Percentage |
|---|---|---:|
| Participant A | 4/5 | 80% |
| Participant B | 3/5 | 60% |
| Participant C | 5/5 | 100% |
| Participant D | 2/5 | 40% |
| Participant E | 4/5 | 80% |

    Total Attempts = 5

    Average Performance =
    (80 + 60 + 100 + 40 + 80) / 5

    Average Performance = 72%

    Highest Performance = 100%

    Lowest Performance = 40%

### 14.9 Statistical Calculation Rules

| Rule ID | Business Rule |
|---|---|
| EL-029 | Total scores must not exceed maximum available marks. |
| EL-030 | Assessment percentages must remain between 0% and 100%. |
| EL-031 | Percentage calculations must prevent division by zero. |
| EL-032 | Dashboard statistics must use valid assessment records. |
| EL-033 | Quiz-specific statistics must use attempts associated with the selected quiz. |
| EL-034 | Empty datasets must not produce misleading performance statistics. |
| EL-035 | Presentation rounding must not alter underlying evaluation decisions. |

### 14.10 Evaluation Limitations

The current evaluation mechanism has the following
limitations:

- No semantic understanding.
- No contextual reasoning.
- No automatic synonym recognition.
- No guaranteed grammatical interpretation.
- No partial credit.
- No negative marking.
- No guaranteed detection of contradictory responses.
- Dependence on teacher-configured keywords.

For example, a conceptually incorrect answer may
contain enough matching keywords to receive a mark.

Similarly, a conceptually correct response using
alternative terminology may not satisfy the
configured keyword threshold.

The current evaluation mechanism should therefore
be treated as a preliminary rule-based assessment
method rather than a substitute for expert
evaluation in high-stakes examinations.

---

## 15. Data Requirements

### 15.1 Overview

Data requirements define the information that
lessyouknow must collect, process, store, retrieve
and present during the assessment lifecycle.

The current prototype uses SQLite as its
relational database management system.

This section describes the logical data model
and intended data relationships.

The physical database schema, SQL definitions,
indexes and constraint enforcement will be
documented separately in the Technical Requirements
Document.

### 15.2 Data Entities

| Entity ID | Entity Name | Purpose |
|---|---|---|
| ENT-001 | Quizzes | Store assessment information |
| ENT-002 | Questions | Store assessment questions |
| ENT-003 | Attempts | Store participant assessment attempts |
| ENT-004 | Attempt Answers | Store individual question responses |

### 15.3 Logical Data Dictionary

#### 15.3.1 ENT-001 — Quizzes

| Attribute | Logical Data Type | Description |
|---|---|---|
| Quiz ID | Integer | Unique assessment identifier |
| Quiz Title | Text | Name of the assessment |

**Primary Identifier:** Quiz ID

**Additional Requirements**

- Each quiz must have a unique identifier.
- Each quiz must contain a valid title.
- Each current MVP quiz must contain one to five questions.
- A quiz may receive multiple assessment attempts.

#### 15.3.2 ENT-002 — Questions

| Attribute | Logical Data Type | Description |
|---|---|---|
| Question ID | Integer | Unique question identifier |
| Quiz ID | Integer | Associated assessment identifier |
| Question Description | Text | Assessment question content |
| Question Type | Text | MCQ or theoretical |
| Option A | Text | First multiple-choice option |
| Option B | Text | Second multiple-choice option |
| Option C | Text | Third multiple-choice option |
| Option D | Text | Fourth multiple-choice option |
| Correct Answer | Text | Configured correct MCQ option |
| Expected Answer | Text | Reference theoretical answer |
| Keywords | Text | Configured evaluation keywords |

**Primary Identifier:** Question ID

**Related Entity:** Quizzes

**Additional Requirements**

- Each question must belong to a valid quiz.
- MCQ questions require four answer options.
- Theoretical questions require evaluation keywords.
- Question-specific attributes depend on the
  configured question type.

#### 15.3.3 ENT-003 — Attempts

| Attribute | Logical Data Type | Description |
|---|---|---|
| Attempt ID | Integer | Unique submission identifier |
| Quiz ID | Integer | Associated assessment identifier |
| Student Name | Text | Participant-supplied name |
| Score | Integer | Total awarded assessment marks |
| Submitted At | Date and Time | Assessment submission timestamp |

**Primary Identifier:** Attempt ID

**Related Entity:** Quizzes

**Additional Requirements**

- Each recorded attempt must refer to a valid quiz.
- Each recorded attempt must contain participant information.
- Scores must remain within the assessment's valid range.
- Submission timestamps must be recorded.
- Multiple attempts may exist for the same assessment.

#### 15.3.4 ENT-004 — Attempt Answers

| Attribute | Logical Data Type | Description |
|---|---|---|
| Answer Record ID | Integer | Logical response record identifier |
| Attempt ID | Integer | Associated assessment attempt |
| Question ID | Integer | Associated assessment question |
| Selected Answer | Text | Submitted participant response |
| Is Correct | Boolean / Integer | Individual evaluation outcome |

**Related Entities**

- Attempts.
- Questions.

**Additional Requirements**

- Each recorded response must belong to a valid attempt.
- Each recorded response must refer to a valid question.
- Evaluation outcomes must be associated with the
  corresponding submitted response.
- A recorded response must not be associated with
  an unrelated assessment.

### 15.4 Entity Relationships

| Relationship ID | Parent Entity | Child Entity | Relationship |
|---|---|---|---|
| REL-001 | Quizzes | Questions | One-to-Many |
| REL-002 | Quizzes | Attempts | One-to-Many |
| REL-003 | Attempts | Attempt Answers | One-to-Many |
| REL-004 | Questions | Attempt Answers | One-to-Many |

### 15.5 Logical Data Relationship Diagram

    QUIZZES
        |
        | One-to-Many
        v
    QUESTIONS
        |
        | One-to-Many
        v
    ATTEMPT ANSWERS
        ^
        | One-to-Many
        |
    ATTEMPTS
        ^
        | One-to-Many
        |
    QUIZZES

The repeated Quizzes label represents the same
logical entity.

The diagram illustrates intended relationships
and does not establish physical foreign key
constraint enforcement.

### 15.6 Data Classification

| Data Category | Classification | Recommended Handling |
|---|---|---|
| Product Information | Public | Public display permitted |
| Quiz Titles | Assessment Content | Controlled according to intended audience |
| Assessment Questions | Assessment Content | Controlled assessment access |
| Correct Answers | Restricted | Prevent unauthorised disclosure |
| Evaluation Keywords | Restricted | Prevent unauthorised disclosure |
| Participant Names | Personal Information | Restrict access |
| Participant Responses | Confidential | Restrict access |
| Assessment Scores | Confidential | Restrict access |
| Performance Reports | Confidential | Authorised access only |
| Aggregate Analytics | Internal | Review disclosure risks |

These classifications describe recommended
information-handling requirements.

These classifications describe target policy. Shared teacher access does not enforce record-level permissions.

### 15.7 Data Validation Requirements

| Requirement ID | Data Validation Requirement |
|---|---|
| DR-001 | Quiz titles must not be blank. |
| DR-002 | Questions must contain valid question descriptions. |
| DR-003 | Question types must belong to supported categories. |
| DR-004 | Required MCQ options must not be blank. |
| DR-005 | MCQ options must be distinct. |
| DR-006 | Correct answer identifiers must be valid. |
| DR-007 | Theoretical evaluation keywords must be valid. |
| DR-008 | Participant names must not be blank. |
| DR-009 | Recorded scores must not be negative. |
| DR-010 | Recorded scores must not exceed maximum marks. |
| DR-011 | Assessment attempts must reference valid quizzes. |
| DR-012 | Response records must reference valid attempts. |
| DR-013 | Response records must reference valid questions. |
| DR-014 | Submission timestamps must follow consistent conventions. |
| DR-015 | Unrelated assessment records must not be incorrectly associated. |

### 15.8 Data Lifecycle

The intended assessment data lifecycle consists
of the following stages:

1. Data creation.
2. Input collection.
3. Data validation.
4. Database storage.
5. Data retrieval.
6. Assessment processing.
7. Result generation.
8. Performance reporting.
9. Data retention.
10. Data archival or deletion.

Formal retention, archival and deletion workflows
are not implemented in the current prototype.

### 15.9 Data Persistence Requirements

The current application stores assessment data
using an SQLite database file.

Data availability depends on the availability
of the corresponding database file.

The current free-tier cloud deployment does
not guarantee durable storage across application
restarts, redeployments or infrastructure changes.

Future releases should provide:

- Persistent database storage.
- Automated database backups.
- Verified restoration procedures.
- Database migration management.
- Data retention policies.
- Controlled data deletion.
- Database access restrictions.
- Appropriate encryption controls.

### 15.10 Data Privacy Requirements

The application should follow the following
data privacy principles:

- Data minimisation.
- Purpose limitation.
- Appropriate access restrictions.
- Secure data handling.
- Defined retention periods.
- Controlled information disclosure.
- Secure transmission.
- Secure disposal of obsolete information.

Only fictional or synthetic assessment data
should be used in the current public prototype.

### 15.11 Timestamp Requirements

The application should maintain consistent
timestamp conventions for submission records.

- Store timestamps using a consistent time standard.
- Convert timestamps for appropriate local display.
- Display Indian Standard Time where configured.
- Preserve chronological ordering.
- Avoid repeated timezone conversion.

The current assessment reporting interfaces
are intended to display submission timestamps
in Indian Standard Time.

### 15.12 Data Integrity Requirements

The application should prevent:

- Orphaned assessment questions.
- Orphaned response records.
- Incorrect assessment associations.
- Invalid score values.
- Duplicate processing of the same submission.
- Partial database writes.
- Loss of acknowledged successful submissions.
- Inconsistent assessment statistics.

These requirements require database-level and
application-level validation.

---

## 16. Error Handling and Edge Cases

### 16.1 Overview

Error handling requirements define how lessyouknow
should respond to invalid inputs, unavailable
resources, unexpected application failures and
exceptional operating conditions.

The objectives are to:

- Prevent invalid data processing.
- Preserve data integrity.
- Provide understandable user feedback.
- Prevent misleading success confirmations.
- Protect sensitive application information.
- Maintain predictable application behaviour.
- Support application troubleshooting.

This section defines expected behaviour and
does not imply that every scenario has been
implemented or tested.

### 16.2 Error Categories

| Category ID | Error Category | Description |
|---|---|---|
| ERR-C01 | Input Validation | Invalid or incomplete user input |
| ERR-C02 | Resource Availability | Requested records are unavailable |
| ERR-C03 | Evaluation | Assessment evaluation cannot complete correctly |
| ERR-C04 | Database | Database operation failures |
| ERR-C05 | Network | Connectivity and communication failures |
| ERR-C06 | Security | Unauthorised or unsafe requests |
| ERR-C07 | Application | Unexpected internal application failures |
| ERR-C08 | Concurrency | Conflicts caused by overlapping operations |
| ERR-C09 | Compatibility | Browser or device-specific failures |
| ERR-C10 | Deployment | Hosting or application startup failures |

### 16.3 Quiz Creation Error Scenarios

| Error ID | Scenario | Expected Behaviour |
|---|---|---|
| ERR-001 | Blank quiz title | Reject submission and request a title |
| ERR-002 | Whitespace-only quiz title | Reject submission |
| ERR-003 | No valid questions supplied | Reject quiz creation |
| ERR-004 | Missing required MCQ option | Request valid answer options |
| ERR-005 | Duplicate MCQ options | Reject duplicate options |
| ERR-006 | Invalid correct answer identifier | Reject invalid answer configuration |
| ERR-007 | Missing theoretical keywords | Request evaluation keywords |
| ERR-008 | Unsupported question type | Reject unsupported configuration |
| ERR-009 | More than five questions submitted | Enforce current assessment limit |
| ERR-010 | Empty keyword entries | Ignore invalid entries or reject an empty effective keyword list |

### 16.4 Assessment Participation Error Scenarios

| Error ID | Scenario | Expected Behaviour |
|---|---|---|
| ERR-011 | Blank participant name | Prevent submission |
| ERR-012 | Whitespace-only participant name | Prevent submission |
| ERR-013 | Invalid quiz identifier | Return an appropriate unavailable-resource response |
| ERR-014 | Non-existent quiz | Inform the user that the quiz is unavailable |
| ERR-015 | Invalid submitted MCQ option | Prevent invalid option from receiving credit |
| ERR-016 | Repeated submission | Prevent unintended duplicate processing |
| ERR-017 | Browser refresh after submission | Avoid unintended duplicate assessment records |
| ERR-018 | Network interruption during submission | Avoid misleading confirmation and provide recovery guidance |
| ERR-019 | Unavailable assessment questions | Prevent invalid assessment processing |
| ERR-020 | Manipulated question identifiers | Reject or disregard unrelated question data safely |

### 16.5 Evaluation Error Scenarios

| Error ID | Scenario | Expected Behaviour |
|---|---|---|
| ERR-021 | No valid evaluation keywords | Prevent division by zero and identify invalid configuration |
| ERR-022 | Empty theoretical response | Do not award unearned marks |
| ERR-023 | Keyword match exactly at 60% | Award one mark |
| ERR-024 | Keyword match below 60% | Award zero marks |
| ERR-025 | Keyword match above 60% | Award one mark |
| ERR-026 | Repeated occurrences of a keyword | Do not inflate the matching score |
| ERR-027 | Different letter case | Apply the defined case-normalisation rules consistently |
| ERR-028 | Punctuation around keywords | Apply consistent keyword boundary handling |
| ERR-029 | Keyword appears only inside an unrelated longer word | Prevent unintended substring matching |
| ERR-030 | Assessment contains zero valid questions | Prevent invalid percentage calculation |

### 16.6 Database and Storage Error Scenarios

| Error ID | Scenario | Expected Behaviour |
|---|---|---|
| ERR-031 | Database unavailable | Return a controlled failure response |
| ERR-032 | Database write failure | Avoid false success confirmation |
| ERR-033 | Database lock conflict | Handle the conflict without corrupting records |
| ERR-034 | Missing question record | Prevent inconsistent evaluation |
| ERR-035 | Missing attempt record | Return an unavailable-resource response |
| ERR-036 | Incomplete assessment transaction | Roll back incomplete database changes |
| ERR-037 | Invalid record association | Prevent incorrect relationship storage |
| ERR-038 | Database file unavailable after redeployment | Avoid claiming recovery of unavailable historical data |
| ERR-039 | Storage capacity exceeded | Return controlled failure information |
| ERR-040 | Simultaneous database writes | Preserve submission integrity or return a controlled failure |

### 16.7 Dashboard and Reporting Error Scenarios

| Error ID | Scenario | Expected Behaviour |
|---|---|---|
| ERR-041 | No quizzes available | Display an appropriate empty state |
| ERR-042 | No assessment attempts available | Display an appropriate empty state |
| ERR-043 | Quiz without participant attempts | Avoid invalid statistical calculations |
| ERR-044 | Missing performance percentage | Display an appropriate unavailable value |
| ERR-045 | Invalid attempt identifier | Return an unavailable-resource response |
| ERR-046 | Invalid submission timestamp | Avoid application failure and misleading timestamps |
| ERR-047 | Missing response details | Display available information without inventing responses |
| ERR-048 | Assessments with different question counts | Calculate comparable performance percentages |
| ERR-049 | Very long quiz titles | Preserve interface readability |
| ERR-050 | Large results dataset | Maintain usable reporting behaviour |

### 16.8 User Interface and Browser Edge Cases

| Error ID | Scenario | Expected Behaviour |
|---|---|---|
| ERR-051 | Browser storage unavailable | Preserve essential application functionality |
| ERR-052 | JavaScript unavailable | Provide graceful degradation where feasible |
| ERR-053 | Theme preference unavailable | Apply an appropriate default appearance |
| ERR-054 | External font unavailable | Use fallback typography |
| ERR-055 | External icon library unavailable | Preserve understandable navigation |
| ERR-056 | Small screen width | Prevent inaccessible assessment controls |
| ERR-057 | Long theoretical answer | Maintain usable form layout |
| ERR-058 | Browser zoom increased | Preserve essential application functionality |
| ERR-059 | Slow network connection | Provide appropriate loading or waiting feedback |
| ERR-060 | Rapid repeated button interaction | Avoid unintended repeated processing |

### 16.9 Proposed HTTP Error Handling

| HTTP Status | Meaning | Intended Application Usage |
|---|---|---|
| 200 | OK | Successful request |
| 201 | Created | Successful resource creation where applicable |
| 302 | Found | Temporary navigation redirection |
| 303 | See Other | Redirect following a successful form submission |
| 400 | Bad Request | Invalid request information |
| 401 | Unauthorized | Missing or invalid teacher credentials |
| 403 | Forbidden | Missing or invalid CSRF token on form submission |
| 404 | Not Found | Requested resource unavailable |
| 405 | Method Not Allowed | Unsupported HTTP method |
| 409 | Conflict | Conflicting operation or resource state |
| 422 | Unprocessable Content | Semantically invalid submitted information |
| 429 | Too Many Requests | Future request rate limitation |
| 500 | Internal Server Error | Unexpected application failure |
| 503 | Service Unavailable | Temporary service unavailability |

The table defines proposed response conventions.

Actual HTTP response codes must be verified
against the implemented application routes.

### 16.10 User-Facing Error Messages

User-facing error messages should be concise,
understandable and actionable.

| Message ID | Scenario | Proposed Message |
|---|---|---|
| MSG-001 | Missing quiz title | Please enter a quiz title. |
| MSG-002 | Missing questions | Please add at least one valid question. |
| MSG-003 | Duplicate answer options | Please provide four distinct answer options. |
| MSG-004 | Missing evaluation keywords | Please enter evaluation keywords. |
| MSG-005 | Missing participant name | Please enter your name. |
| MSG-006 | Quiz unavailable | The selected quiz is no longer available. |
| MSG-007 | Attempt unavailable | The requested assessment attempt could not be found. |
| MSG-008 | Submission failure | We could not confirm your submission. Please check your results before trying again. |
| MSG-009 | Application failure | Something went wrong. Please try again later. |
| MSG-010 | Service unavailable | The service is temporarily unavailable. Please try again later. |

These messages represent proposed interface copy
and may differ from current application messages.

### 16.11 Error Logging Requirements

Application error logging should capture appropriate
diagnostic information, including:

- Error timestamp.
- Error category.
- Application module.
- Request method.
- Error severity.
- Relevant operation identifier.
- Sanitised diagnostic information.

Application logs should avoid unnecessary storage
of:

- Participant names.
- Complete assessment responses.
- Authentication credentials.
- Session identifiers.
- Sensitive personal information.
- Confidential configuration values.

### 16.12 Error Severity Classification

| Severity | Classification | Description |
|---|---|---|
| S1 | Critical | Application outage, serious information exposure or significant data loss |
| S2 | High | Core assessment functionality unavailable or incorrect evaluation |
| S3 | Medium | Non-critical functionality affected with an available workaround |
| S4 | Low | Minor visual, wording or usability defect |

### 16.13 Error Recovery Principles

The application should follow these recovery
principles:

1. Detect the failure.
2. Prevent further invalid processing.
3. Preserve existing valid information.
4. Roll back incomplete transactions where applicable.
5. Record sanitised diagnostic information.
6. Provide understandable user feedback.
7. Offer an appropriate recovery path.
8. Verify successful recovery.
9. Document recurring defects.

### 16.14 Edge Case Validation Strategy

The documented error and edge-case scenarios
should be validated through:

- Positive testing.
- Negative testing.
- Boundary value analysis.
- Equivalence partitioning.
- Database integrity testing.
- Controlled concurrency testing.
- Browser compatibility testing.
- Accessibility testing.
- Regression testing.
- Authorised security testing.

Each executed scenario should include:

- Test case identifier.
- Related requirement identifier.
- Preconditions.
- Test input.
- Execution steps.
- Expected result.
- Actual result.
- Execution status.
- Supporting evidence.
- Defect reference where applicable.

The scenarios presented in this section represent
expected product behaviour and remain subject to
formal test execution.

---

## 17. Acceptance Criteria

### 17.1 Overview

Acceptance criteria define the conditions that
must be satisfied for a product requirement or
feature to be considered acceptable.

lessyouknow uses scenario-based acceptance criteria
to establish expected application behaviour.

The Given-When-Then structure is adopted to
improve clarity, testability and communication
between stakeholders, developers and testers.

### 17.2 Acceptance Criteria Structure

| Component | Description |
|---|---|
| Given | Initial condition or precondition |
| When | User action or system event |
| Then | Expected application behaviour |
| And | Additional condition or expected outcome |
| But | Contrasting condition or outcome |

The acceptance criteria documented below represent
expected behaviour and do not independently establish
successful test execution or stakeholder approval.

### 17.3 Application Navigation Acceptance Criteria

#### AC-001 — Application Accessibility

Related Requirements: FR-001, FR-002

    Given the application is running
    When a user accesses the application URL
    Then the home page shall be displayed
    And the lessyouknow product identity shall be visible

#### AC-002 — Quiz Creation Navigation

Related Requirement: FR-003

    Given the user is on the home page
    When the user selects Create Quiz
    Then the quiz creation interface shall open

#### AC-003 — Quiz Library Navigation

Related Requirement: FR-004

    Given the application is accessible
    When the user selects the Quiz Library
    Then the available assessments shall be displayed
    Or an appropriate empty state shall be presented

#### AC-004 — Dashboard Navigation

Related Requirement: FR-006

    Given the application is accessible
    When the user selects Dashboard
    Then the dashboard interface shall be displayed

### 17.4 Quiz Creation Acceptance Criteria

#### AC-005 — Successful Quiz Creation

Related Requirements: FR-007 to FR-018

    Given a teacher has opened the quiz creation interface
    And a valid quiz title has been entered
    And at least one valid question has been configured
    When the teacher submits the quiz
    Then the system shall store the assessment
    And the quiz shall become available in the Quiz Library

#### AC-006 — Blank Quiz Title

Related Requirement: FR-009

    Given a teacher has configured a valid question
    And the quiz title is blank
    When the teacher attempts to create the quiz
    Then the system shall reject the submission
    And an appropriate validation message shall appear

#### AC-007 — Minimum Question Count

Related Requirement: FR-010

    Given a teacher has entered a valid quiz title
    And one valid question has been configured
    When the teacher submits the quiz
    Then the system shall accept the assessment

#### AC-008 — Maximum Question Count

Related Requirement: FR-011

    Given a teacher has configured five valid questions
    And a valid quiz title has been entered
    When the teacher submits the quiz
    Then the system shall accept all five questions

#### AC-009 — Question Limit Enforcement

Related Requirement: FR-011

    Given a quiz creation request contains six questions
    When the system processes the request
    Then no more than five questions shall be stored
    And the system shall not silently discard questions
    while reporting full creation success

#### AC-010 — Mixed Assessment Creation

Related Requirement: FR-015

    Given a teacher has configured an MCQ
    And a theoretical question
    When the assessment is successfully submitted
    Then both question types shall be stored
    And both shall be available for participation

### 17.5 Multiple-Choice Question Acceptance Criteria

#### AC-011 — Valid MCQ Creation

Related Requirements: FR-019 to FR-025

    Given a teacher has entered an MCQ
    And four distinct answer options
    And one valid correct option
    When the quiz is submitted
    Then the MCQ shall be stored successfully

#### AC-012 — Duplicate MCQ Options

Related Requirement: FR-022

    Given an MCQ contains duplicate answer options
    When the teacher submits the quiz
    Then the system shall reject the invalid configuration
    And request distinct answer options

#### AC-013 — Missing MCQ Option

Related Requirement: FR-023

    Given an MCQ contains only three valid options
    When the teacher submits the quiz
    Then the system shall reject the incomplete question

#### AC-014 — Correct MCQ Evaluation

Related Requirements: FR-049, FR-054

    Given the configured correct answer is Option A
    When a participant submits Option A
    Then the system shall award one mark

#### AC-015 — Incorrect MCQ Evaluation

Related Requirements: FR-049, FR-055

    Given the configured correct answer is Option A
    When a participant submits Option B
    Then the system shall award zero marks

### 17.6 Theoretical Answer Acceptance Criteria

#### AC-016 — Theoretical Question Creation

Related Requirements: FR-026 to FR-030

    Given a teacher has entered a theoretical question
    And valid evaluation keywords
    And the required reference information
    When the quiz is submitted
    Then the theoretical question shall be stored

#### AC-017 — Missing Evaluation Keywords

Related Requirement: FR-030

    Given a theoretical question has been configured
    And no valid evaluation keywords are supplied
    When the quiz is submitted
    Then the system shall reject the configuration

#### AC-018 — Exact Evaluation Threshold

Related Requirements: FR-052 to FR-054

    Given five distinct evaluation keywords are configured
    When a participant response matches exactly three keywords
    Then the matching percentage shall be 60%
    And the system shall award one mark

#### AC-019 — Below Evaluation Threshold

Related Requirements: FR-052, FR-053, FR-055

    Given five distinct evaluation keywords are configured
    When a participant response matches two keywords
    Then the matching percentage shall be 40%
    And the system shall award zero marks

#### AC-020 — Above Evaluation Threshold

Related Requirements: FR-052 to FR-054

    Given five distinct evaluation keywords are configured
    When a participant response matches four keywords
    Then the matching percentage shall be 80%
    And the system shall award one mark

#### AC-021 — Repeated Keyword Handling

Related Requirement: FR-051

    Given five distinct evaluation keywords are configured
    When a participant repeats only one configured keyword
    Then repetition shall not increase the matched keyword count
    And the system shall not award a mark

#### AC-022 — Keyword Boundary Handling

Related Requirement: FR-051

    Given the configured keyword is "data"
    When the submitted response contains only "database"
    Then the system shall not treat the substring
    as an exact whole-word keyword match

### 17.7 Assessment Participation Acceptance Criteria

#### AC-023 — Successful Assessment Access

Related Requirements: FR-037, FR-038

    Given an assessment is available
    When a participant selects the assessment
    Then the associated questions shall be displayed

#### AC-024 — Blank Participant Name

Related Requirement: FR-041

    Given a participant has opened an assessment
    And the participant name is blank
    When the participant submits the assessment
    Then the system shall reject the submission

#### AC-025 — Successful Assessment Submission

Related Requirements: FR-045 to FR-047

    Given a participant has entered a valid name
    And supplied valid assessment responses
    When the participant submits the assessment
    Then the system shall evaluate the responses
    And generate an assessment result

#### AC-026 — Assessment Association

Related Requirement: FR-046

    Given multiple assessments are available
    When a participant completes a selected assessment
    Then the recorded responses shall be associated
    with the selected assessment only

### 17.8 Score Calculation Acceptance Criteria

#### AC-027 — Full Score Calculation

Related Requirements: FR-056, FR-057

    Given an assessment contains five questions
    When all five responses satisfy the evaluation rules
    Then the system shall generate a score of 5/5

#### AC-028 — Partial Assessment Score

Related Requirements: FR-056, FR-057

    Given an assessment contains five questions
    When three responses satisfy the evaluation rules
    And two responses do not satisfy the evaluation rules
    Then the system shall generate a score of 3/5

#### AC-029 — Zero Score Calculation

Related Requirements: FR-055, FR-056

    Given an assessment contains five questions
    When none of the responses satisfy the evaluation rules
    Then the system shall generate a score of 0/5

#### AC-030 — Immediate Result Generation

Related Requirements: FR-059, FR-060

    Given assessment evaluation has completed successfully
    When the result page is displayed
    Then the awarded score shall be visible
    And the maximum available score shall be visible

### 17.9 Results and Reporting Acceptance Criteria

#### AC-031 — Assessment Attempt Recording

Related Requirements: FR-061, FR-062

    Given an assessment submission is successfully processed
    When the database transaction completes
    Then an assessment attempt shall be recorded
    And a submission timestamp shall be available

#### AC-032 — Results Listing

Related Requirements: FR-063 to FR-066

    Given recorded assessment attempts are available
    When a user opens the Results module
    Then participant names shall be displayed
    And corresponding quiz titles and scores shall appear

#### AC-033 — Detailed Assessment Report

Related Requirements: FR-067, FR-069 to FR-074

    Given a recorded assessment attempt exists
    When the attempt details are selected
    Then the system shall display individual questions
    And submitted answers
    And corresponding evaluation outcomes

#### AC-034 — Submission Timestamp

Related Requirement: FR-068

    Given an assessment timestamp has been recorded
    When the corresponding report is displayed
    Then the timestamp shall be presented in IST
    And the displayed time shall reflect the correct conversion

### 17.10 Dashboard Acceptance Criteria

#### AC-035 — Total Quiz Count

Related Requirement: FR-075

    Given three quizzes exist in the database
    When the dashboard is opened
    Then the total quiz count shall display three

#### AC-036 — Total Attempt Count

Related Requirement: FR-076

    Given five valid assessment attempts exist
    When the dashboard is opened
    Then the total attempt count shall display five

#### AC-037 — Average Performance Calculation

Related Requirement: FR-077

    Given assessment percentages are 60%, 80% and 100%
    When the dashboard calculates average performance
    Then the average performance shall equal 80%

#### AC-038 — Highest and Lowest Performance

Related Requirements: FR-078, FR-079

    Given assessment percentages are 40%, 60% and 100%
    When dashboard statistics are generated
    Then the highest performance shall equal 100%
    And the lowest performance shall equal 40%

#### AC-039 — Empty Dashboard

Related Requirements: FR-075 to FR-082

    Given no assessment attempts exist
    When the dashboard is opened
    Then the system shall display an appropriate empty state
    And no division-by-zero error shall occur

### 17.11 User Interface Acceptance Criteria

#### AC-040 — Dark Theme Activation

Related Requirements: FR-083 to FR-085

    Given the application is using the light theme
    When the user activates the theme toggle
    Then the dark appearance theme shall be applied

#### AC-041 — Theme Preference Persistence

Related Requirement: FR-086

    Given browser storage is available
    And the user has selected the dark theme
    When the application is reopened in the same browser
    Then the stored appearance preference shall be restored

#### AC-042 — Responsive Interface

Related Requirements: NFR-044 to NFR-046

    Given the application is opened at a supported screen width
    When the user performs a primary assessment workflow
    Then essential controls shall remain accessible
    And interface components shall not overlap

### 17.12 Non-Functional Acceptance Criteria

#### AC-043 — Concurrent Assessment Participation

Related Requirements: NFR-007, NFR-009, NFR-013

    Given a controlled performance test environment
    And a predefined workload of 50 concurrent participants
    When participants submit assessment responses
    Then at least 99% of valid requests should succeed
    And all acknowledged submissions must be recorded correctly

#### AC-044 — Assessment Response Time

Related Requirement: NFR-004

    Given a warmed application test environment
    And a documented assessment workload
    When assessment submissions are processed
    Then the P95 response time should not exceed two seconds

#### AC-045 — Database Failure Handling

Related Requirement: NFR-018

    Given a controlled database write failure
    When an assessment submission is processed
    Then the system shall not provide false success confirmation
    And existing valid information shall remain protected

### 17.13 Acceptance Criteria Summary

| Category | Count |
|---|---:|
| Application Navigation | 4 |
| Quiz Creation | 6 |
| Multiple-Choice Questions | 5 |
| Theoretical Evaluation | 7 |
| Assessment Participation | 4 |
| Score Calculation | 4 |
| Results and Reporting | 4 |
| Dashboard | 5 |
| User Interface | 3 |
| Non-Functional Requirements | 3 |
| Total Acceptance Criteria | 45 |

### 17.14 Acceptance Status Classification

| Status | Description |
|---|---|
| Not Executed | Acceptance scenario has not been tested |
| Passed | Actual behaviour matches expected behaviour |
| Failed | Actual behaviour differs from expected behaviour |
| Blocked | Validation cannot proceed due to a dependency |
| Partially Satisfied | Only some expected conditions are satisfied |
| Not Applicable | Scenario does not apply to the selected release |

### 17.15 Definition of Done

A product requirement should be considered complete
when the applicable conditions have been satisfied:

- Requirement is documented.
- Expected behaviour is defined.
- Implementation is completed.
- Relevant source code is committed.
- Functional testing is completed.
- Applicable acceptance criteria are satisfied.
- Regression testing is completed.
- Critical defects are resolved.
- Documentation is updated.
- Required security checks are completed.
- Deployment validation is completed where applicable.
- Supporting evidence is available.
- Required stakeholder acceptance is obtained.

This Definition of Done is a proposed quality
standard for requirement completion.

---

## 18. Feature Prioritization — MoSCoW

### 18.1 Overview

The MoSCoW prioritisation technique is adopted to
classify product requirements according to their
importance within a defined release.

The method supports product planning, resource
allocation, scope management and development
decision-making.

### 18.2 Prioritisation Categories

| Category | Definition |
|---|---|
| Must Have | Essential functionality required for the selected release |
| Should Have | Important functionality that substantially improves product value |
| Could Have | Desirable functionality that enhances the experience |
| Won't Have | Functionality intentionally excluded from the selected release |

The following classification is a retrospective
assessment of the current internship MVP and a
proposed basis for future development planning.

### 18.3 Must Have Requirements

The following features are considered essential
for delivering the core MVP assessment lifecycle.

| Priority ID | Feature | Status |
|---|---|---|
| MOS-M01 | Browser-based application access | Implemented |
| MOS-M02 | Quiz creation | Implemented |
| MOS-M03 | Quiz title configuration | Implemented |
| MOS-M04 | Multiple-choice questions | Implemented |
| MOS-M05 | Theoretical questions | Implemented |
| MOS-M06 | Mixed question assessments | Implemented |
| MOS-M07 | Correct answer configuration | Implemented |
| MOS-M08 | Evaluation keyword configuration | Implemented |
| MOS-M09 | Quiz storage | Implemented |
| MOS-M10 | Quiz Library | Implemented |
| MOS-M11 | Assessment participation | Implemented |
| MOS-M12 | Participant name collection | Implemented |
| MOS-M13 | Assessment submission | Implemented |
| MOS-M14 | Automated MCQ evaluation | Implemented |
| MOS-M15 | Keyword-based theoretical evaluation | Implemented |
| MOS-M16 | Automatic score calculation | Implemented |
| MOS-M17 | Immediate assessment results | Implemented |
| MOS-M18 | Assessment response recording | Implemented |
| MOS-M19 | Essential input validation | Implemented |
| MOS-M20 | Cloud-hosted demonstration | Implemented |

### 18.4 Should Have Requirements

These features improve usability, reporting,
maintainability and operational effectiveness.

| Priority ID | Feature | Status |
|---|---|---|
| MOS-S01 | Detailed assessment reports | Implemented |
| MOS-S02 | Teacher dashboard | Implemented |
| MOS-S03 | Aggregate assessment statistics | Implemented |
| MOS-S04 | Quiz-specific performance analytics | Implemented |
| MOS-S05 | Assessment submission timestamps | Implemented |
| MOS-S06 | Localised timestamp presentation | Implemented |
| MOS-S07 | Automated unit testing | Implemented |
| MOS-S08 | Continuous integration | Implemented |
| MOS-S09 | Continuous deployment | Implemented |
| MOS-S10 | Technical and user documentation | Implemented |
| MOS-S11 | Cross-device compatibility validation | Pending Validation |
| MOS-S12 | Concurrent participation validation | Validated (Local) |

### 18.5 Could Have Requirements

The following features enhance product appearance
and user experience without defining the core
assessment workflow.

| Priority ID | Feature | Status |
|---|---|---|
| MOS-C01 | Dark appearance theme | Implemented |
| MOS-C02 | Theme preference persistence | Implemented |
| MOS-C03 | Subtle interface animations | Implemented |
| MOS-C04 | Gradient-based visual design | Implemented |
| MOS-C05 | Custom iconography | Implemented |
| MOS-C06 | Interactive dashboard visualisations | Implemented |
| MOS-C07 | Advanced report filtering | Planned |
| MOS-C08 | Downloadable assessment reports | Planned |

### 18.6 Won't Have — Current MVP Release

The following features are excluded from the
current demonstration release.

| Priority ID | Feature | Future Consideration |
|---|---|---|
| MOS-W01 | User registration | High |
| MOS-W02 | Secure authentication | High |
| MOS-W03 | Role-based access control | High |
| MOS-W04 | Persistent managed cloud database | High |
| MOS-W05 | Automated database backups | High |
| MOS-W06 | Quiz editing and deletion | High |
| MOS-W07 | Configurable question limits | High |
| MOS-W08 | Timed assessments | Medium |
| MOS-W09 | Question banks | Medium |
| MOS-W10 | Negative marking | Medium |
| MOS-W11 | Partial marking | Medium |
| MOS-W12 | Automated notifications | Medium |
| MOS-W13 | Question randomisation | Medium |
| MOS-W14 | Assessment scheduling | Medium |
| MOS-W15 | AI-based semantic evaluation | Low |
| MOS-W16 | Native mobile applications | Low |
| MOS-W17 | Certificate generation | Low |
| MOS-W18 | External LMS integration | Low |
| MOS-W19 | Online examination proctoring | Low |
| MOS-W20 | Payment integration | Low |

### 18.7 MoSCoW Summary

| Classification | Feature Count |
|---|---:|
| Must Have | 20 |
| Should Have | 12 |
| Could Have | 8 |
| Won't Have — Current Release | 20 |
| Total Prioritised Items | 60 |

The prioritisation inventory groups related
requirements into feature-level items.

Its total is not expected to equal the number
of individual functional or non-functional
requirements.

### 18.8 Production Release Priorities

Before lessyouknow is considered suitable for actual
educational or organisational deployment, the
following capabilities should be reassessed
as mandatory production release requirements:

- Secure user authentication.
- Role-based authorisation.
- Restricted assessment ownership.
- Participant result confidentiality.
- Durable database storage.
- Database backup and recovery.
- Security testing.
- Performance validation.
- Data privacy controls.
- Appropriate operational monitoring.
- Reliable error handling.
- Accessibility validation.

The current MVP prioritisation must not be
interpreted as permission to operate a production
assessment platform without these safeguards.

### 18.9 Prioritisation Review Process

Product priorities should be reviewed based on:

1. Stakeholder requirements.
2. User feedback.
3. Business value.
4. Technical feasibility.
5. Security and privacy risks.
6. Development complexity.
7. Available resources.
8. Infrastructure requirements.
9. Product dependencies.
10. Testing and maintenance effort.

Any approved change in product priorities should
be reflected in the relevant requirements,
product backlog and traceability documentation.

---

## 19. Dependencies and Constraints

### 19.1 Overview

Dependencies and constraints identify the technical,
operational and project-related factors that
influence the development, deployment and
maintenance of lessyouknow.

This section expands the high-level dependencies
and constraints identified in Section 7.

### 19.2 Technical Dependency Classification

Technical dependencies are classified into the
following categories:

- Programming language dependencies.
- Application framework dependencies.
- Database dependencies.
- Frontend dependencies.
- Development environment dependencies.
- Version control dependencies.
- Testing dependencies.
- Hosting and deployment dependencies.
- External resource dependencies.

### 19.3 Application Runtime Dependencies

| ID | Dependency | Purpose | Impact if Unavailable |
|---|---|---|---|
| TD-001 | Python | Execute application code | Application cannot execute |
| TD-002 | Flask | Handle web requests and routing | Application cannot initialise |
| TD-003 | Jinja2 | Render dynamic HTML templates | Dynamic page rendering fails |
| TD-004 | SQLite | Store assessment information | Database operations fail |
| TD-005 | Python sqlite3 Module | Provide database connectivity | Database access fails |
| TD-006 | Gunicorn | Serve the deployed WSGI application | Current deployment cannot start as configured |
| TD-007 | HTML | Define page structure | Web content cannot be presented as intended |
| TD-008 | CSS | Define application styling | Visual presentation is degraded |
| TD-009 | JavaScript | Support interactive behaviour | Dynamic interface functionality is affected |

### 19.4 Development Dependencies

| ID | Dependency | Purpose |
|---|---|---|
| TD-010 | Visual Studio Code | Application development and documentation |
| TD-011 | Git | Local version control |
| TD-012 | GitHub | Remote source code management |
| TD-013 | PowerShell | Command execution |
| TD-014 | pip | Python package installation |
| TD-015 | Python unittest | Automated test execution |
| TD-016 | Markdown | Documentation management |
| TD-017 | Web Browser | Application execution and manual validation |

Equivalent development tools may be substituted
where compatibility is maintained.

### 19.5 Deployment Dependencies

| ID | Dependency | Purpose |
|---|---|---|
| TD-018 | Render | Application hosting |
| TD-019 | GitHub Actions | Continuous integration |
| TD-020 | GitHub Repository | Deployment source |
| TD-021 | requirements.txt | Runtime dependency installation |
| TD-022 | Build Configuration | Prepare deployment environment |
| TD-023 | Start Command | Initialise application execution |
| TD-024 | Internet Connectivity | Enable remote access |

### 19.6 External Interface Dependencies

| ID | Dependency | Purpose | Fallback Requirement |
|---|---|---|---|
| TD-025 | Lucide Icons | Interface iconography | Meaningful labels and accessible controls |
| TD-026 | Plus Jakarta Sans | Heading typography | System font fallback |
| TD-027 | Inter | Body typography | System font fallback |
| TD-028 | Browser Local Storage | Appearance preference persistence | Default theme behaviour |

External visual resources should not prevent
essential assessment operations when unavailable.

### 19.7 Internal Module Dependencies

| Module | Depends On |
|---|---|
| Quiz Creation | Input validation and database access |
| Quiz Library | Available quiz records |
| Assessment Participation | Quiz and question retrieval |
| Automated Evaluation | Submitted responses and evaluation configuration |
| Score Calculation | Individual evaluation outcomes |
| Attempt Recording | Successful assessment processing |
| Results Listing | Recorded assessment attempts |
| Detailed Reports | Attempts, questions and response records |
| Teacher Dashboard | Quiz records and assessment statistics |
| Theme Management | Stylesheets, JavaScript and optional browser storage |

### 19.8 Project Constraints

| Constraint ID | Category | Constraint | Impact |
|---|---|---|---|
| CON-P01 | Schedule | One-week internship duration | Limited development capacity |
| CON-P02 | Budget | Free resources only | Restricted infrastructure choices |
| CON-P03 | Hosting | Free-tier cloud environment | Possible cold starts and resource limitations |
| CON-P04 | Database | File-based SQLite database | Limited concurrent write capability |
| CON-P05 | Persistence | Temporary deployment filesystem | Potential loss of stored records |
| CON-P06 | Question Count | Maximum five questions | Limited assessment size |
| CON-P07 | Evaluation | Keyword-based scoring | Limited conceptual interpretation |
| CON-P08 | Authentication | Shared teacher credential | No individual accountability |
| CON-P09 | Authorisation | No enforced role permissions | Restricted suitability for confidential data |
| CON-P10 | Performance | Load testing pending | Maximum participant capacity unknown |
| CON-P11 | Compatibility | Comprehensive device testing pending | Selected workflows tested; coverage incomplete |
| CON-P12 | Monitoring | Limited operational monitoring | Limited availability evidence |
| CON-P13 | Connectivity | Remote access requires internet | No supported offline assessment mode |
| CON-P14 | Security | Formal security testing pending | Production readiness not established |
| CON-P15 | User Research | Formal user studies pending | User assumptions remain unvalidated |

### 19.9 Dependency Risk Assessment

| Risk ID | Dependency Risk | Impact | Proposed Mitigation |
|---|---|---|---|
| DRK-001 | Missing runtime package | High | Maintain and validate dependency declarations |
| DRK-002 | Incompatible package update | High | Validate versions and execute regression tests |
| DRK-003 | Hosting service interruption | High | Introduce monitoring and recovery procedures |
| DRK-004 | Database write contention | High | Conduct concurrent workload tests |
| DRK-005 | Temporary filesystem data loss | High | Migrate to persistent managed storage |
| DRK-006 | External font unavailability | Low | Configure fallback typography |
| DRK-007 | External icon library failure | Medium | Maintain accessible text alternatives |
| DRK-008 | Browser storage restrictions | Low | Preserve default appearance functionality |
| DRK-009 | GitHub workflow failure | Medium | Maintain local test execution procedures |
| DRK-010 | Deployment configuration error | High | Validate build and startup configuration |

### 19.10 Dependency Management Strategy

The following dependency management practices
should be maintained:

- Declare required runtime packages.
- Record validated package versions.
- Maintain dependency declarations under version control.
- Test dependency updates before deployment.
- Remove obsolete dependencies.
- Review dependency security advisories.
- Validate deployment configuration.
- Maintain reproducible installation instructions.
- Document dependency-related incidents.
- Maintain recovery and rollback procedures.
### 19.11 Deployment Dependency Update

During deployment preparation, Gunicorn was added
to the application's runtime dependencies to
support application deployment on Render.

The dependency update was recorded in the
project's Git version control history.

| Attribute | Description |
|---|---|
| Update ID | DEP-UPD-001 |
| Environment | Render Cloud Deployment |
| Update Category | Runtime Dependency Configuration |
| Affected Component | Application Startup |
| Dependency | Gunicorn |
| Purpose | Production WSGI application server |
| Configuration File | requirements.txt |
| Action Taken | Added Gunicorn to runtime dependencies |
| Git Commit Reference | d94bab6 |
| Verification | Successful Render deployment |
| Verification Method | Deployment logs and application accessibility |
| Update Status | Completed |

#### Technical Significance

Gunicorn provides a Web Server Gateway Interface
(WSGI) server for running the Flask application
in the cloud-hosted environment.

Explicitly declaring runtime dependencies helps
maintain consistency between development and
deployment environments and supports reproducible
application installation.

#### Preventive Action

Future deployment preparation should include:

- Runtime dependency verification.
- Clean-environment installation testing.
- Application startup validation.
- Dependency compatibility verification.
- Deployment configuration validation.
- Deployment log review.
- Post-deployment smoke testing.
- Dependency version management.
- Recovery and rollback planning.

#### Documentation Note

The dependency update is supported by the
project's Git commit history and successful
deployment records.

No specific historical deployment failure or
root cause is asserted without supporting
diagnostic evidence.

### 19.12 Constraint Management Strategy

Project constraints should be reviewed during
each subsequent development iteration.

Where a constraint cannot be resolved within
the available project scope, its impact should
be documented and communicated to the relevant
stakeholders.

Unsupported functionality and unverified
performance characteristics must not be represented
as completed production capabilities.

---

## 20. Security and Privacy Requirements

### 20.1 Overview

Security and privacy requirements define the
controls necessary to protect application users,
assessment information, participant responses
and operational resources.

lessyouknow is currently a demonstration prototype
and does not implement all security controls
required for production deployment.

The requirements in this section establish
security objectives for future development,
validation and production readiness.

### 20.2 Security Objectives

lessyouknow should follow the fundamental information
security principles of confidentiality, integrity
and availability.

| Principle | Objective |
|---|---|
| Confidentiality | Prevent unauthorised information disclosure |
| Integrity | Prevent unauthorised or incorrect data modification |
| Availability | Maintain appropriate access to application services |

Additional security objectives include:

- Accountability.
- Authentication.
- Authorisation.
- Privacy protection.
- Secure application configuration.
- Secure software development.
- Data recovery and resilience.

### 20.3 Protected Information Assets

| Asset ID | Information Asset | Recommended Protection Level |
|---|---|---|
| AST-001 | Participant names | High |
| AST-002 | Assessment responses | High |
| AST-003 | Assessment scores | High |
| AST-004 | Correct answers | High |
| AST-005 | Evaluation keywords | High |
| AST-006 | Assessment questions | Medium to High |
| AST-007 | Individual performance reports | High |
| AST-008 | Aggregate performance analytics | Medium |
| AST-009 | Application source code | According to repository policy |
| AST-010 | Application configuration | High |
| AST-011 | Database files | High |
| AST-012 | Authentication credentials | Critical |
| AST-013 | Session information | Critical |
| AST-014 | Database backups | High |

Protect the shared credential, session secret and any database backups. Never commit them to source control.

### 20.4 Authentication Requirements

| Requirement ID | Requirement | Status |
|---|---|---|
| SEC-001 | The system shall authenticate users before granting protected access. | Partially Implemented |
| SEC-002 | The system shall support secure account registration where required. | Planned |
| SEC-003 | The system shall protect stored passwords using approved adaptive hashing. | Planned |
| SEC-004 | The system shall support secure account recovery. | Planned |
| SEC-005 | The system shall limit repeated unsuccessful authentication attempts. | Planned |
| SEC-006 | The system shall provide secure logout functionality. | Planned |
| SEC-007 | The system shall support appropriate session expiration. | Planned |

### 20.5 Authorisation Requirements

| Requirement ID | Requirement | Status |
|---|---|---|
| SEC-008 | The system shall enforce role-based permissions. | Partially Implemented |
| SEC-009 | Teachers shall access only authorised assessment records. | Planned |
| SEC-010 | Students shall access only their authorised results. | Planned |
| SEC-011 | Administrative operations shall require appropriate privileges. | Planned |
| SEC-012 | Resource ownership shall be validated on the server. | Planned |
| SEC-013 | Access shall be denied by default unless explicitly authorised. | Partially Implemented |
| SEC-014 | Direct resource requests shall undergo authorisation checks. | Partially Implemented |

### 20.6 Input and Application Security

| Requirement ID | Requirement | Status |
|---|---|---|
| SEC-015 | User-supplied input shall be validated on the server. | Partially Implemented |
| SEC-016 | Database access shall use parameterised queries for user-supplied values. | Pending Validation |
| SEC-017 | User-generated content shall be safely encoded when displayed. | Pending Validation |
| SEC-018 | Relevant state-changing requests shall include CSRF protection. | Implemented |
| SEC-019 | Application input lengths shall be appropriately restricted. | Planned |
| SEC-020 | Unsupported question types shall be rejected. | Pending Validation |
| SEC-021 | Invalid resource identifiers shall be handled safely. | Pending Validation |
| SEC-022 | Sensitive internal application details shall not be disclosed to users. | Pending Validation |
| SEC-023 | Assessment scoring shall be calculated using server-controlled information. | Implemented |
| SEC-024 | Unauthorised modification of submitted scores shall be prevented. | Pending Validation |

### 20.7 Data Security Requirements

| Requirement ID | Requirement | Status |
|---|---|---|
| SEC-025 | Public application communication shall use HTTPS. | Pending Validation |
| SEC-026 | Sensitive stored information shall receive appropriate protection at rest. | Planned |
| SEC-027 | Database files shall not be directly accessible through public application routes. | Pending Validation |
| SEC-028 | Sensitive configuration values shall not be committed to source control. | Pending Validation |
| SEC-029 | Database backup access shall be restricted. | Planned |
| SEC-030 | Database recovery procedures shall be documented and tested. | Planned |
| SEC-031 | Sensitive information shall not be unnecessarily recorded in logs. | Pending Validation |
| SEC-032 | Assessment data shall be protected against unauthorised modification. | Planned |

### 20.8 Privacy Requirements

| Requirement ID | Requirement | Status |
|---|---|---|
| PRI-001 | Collect only information required for approved assessment purposes. | Pending Validation |
| PRI-002 | Inform users about the purpose of data collection. | Planned |
| PRI-003 | Define appropriate data retention periods. | Planned |
| PRI-004 | Provide controlled data correction procedures. | Planned |
| PRI-005 | Provide appropriate data deletion procedures. | Planned |
| PRI-006 | Restrict disclosure of individual assessment results. | Planned |
| PRI-007 | Protect participant identities from unauthorised access. | Planned |
| PRI-008 | Establish appropriate safeguards for assessments involving minors. | Planned |
| PRI-009 | Review applicable privacy and data protection obligations before production use. | Planned |
| PRI-010 | Use fictional or synthetic information during prototype demonstrations. | Required Operating Policy |

### 20.9 Assessment Integrity Requirements

| Requirement ID | Requirement | Status |
|---|---|---|
| AIR-001 | Correct answers shall not be exposed through the participation interface before submission. | Pending Validation |
| AIR-002 | Evaluation keywords shall not be disclosed before assessment submission. | Pending Validation |
| AIR-003 | Assessment scores shall be calculated on the server. | Implemented |
| AIR-004 | Submitted answers shall be associated with valid assessment questions. | Pending Validation |
| AIR-005 | Invalid answer identifiers shall not receive unearned marks. | Pending Validation |
| AIR-006 | Duplicate submission processing shall be controlled. | Partially Implemented |
| AIR-007 | Assessment attempt information shall be protected against unauthorised modification. | Planned |
| AIR-008 | Future assessment timing and attempt restrictions shall be enforced on the server. | Planned |

### 20.10 Security Risk Assessment

| Risk ID | Security Risk | Severity | Proposed Mitigation |
|---|---|---|---|
| SR-001 | Unauthorised access to assessment reports | High | Authentication and authorisation |
| SR-002 | Participant identity impersonation | High | Verified user accounts |
| SR-003 | Unauthorised assessment creation | Medium | Teacher-specific access permissions |
| SR-004 | Unauthorised personal information disclosure | High | Restricted result visibility |
| SR-005 | Database information loss | High | Persistent storage and verified backups |
| SR-006 | Unsafe user input | High | Server-side validation |
| SR-007 | Database query manipulation | High | Parameterised queries and security review |
| SR-008 | Unsafe rendering of submitted content | High | Context-aware output encoding |
| SR-009 | Unintended repeated submissions | Medium | Server-side duplicate protection |
| SR-010 | Sensitive error information disclosure | High | Controlled exception handling |
| SR-011 | Unauthorised access to configuration information | High | Secure configuration management |
| SR-012 | Service disruption caused by excessive requests | High | Rate limiting and resource monitoring |
| SR-013 | Assessment answer disclosure | High | Server-controlled evaluation information |
| SR-014 | Vulnerable software dependencies | High | Dependency security review |
| SR-015 | Missing operational accountability | Medium | Appropriate audit logging |

Risk severity classifications represent preliminary
qualitative assessments rather than independently
verified vulnerability findings.

### 20.11 Secure Development Requirements

Future application development should incorporate
the following practices:

- Secure coding standards.
- Server-side input validation.
- Parameterised database operations.
- Context-aware output encoding.
- Secure configuration management.
- Dependency security reviews.
- Source code review.
- Automated security checks.
- Protected deployment environments.
- Appropriate error handling.
- Authentication and authorisation testing.
- Secure database backup management.
- Controlled release procedures.

### 20.12 Security Validation Strategy

Security validation should include:

- Authentication testing.
- Authorisation testing.
- Session management testing.
- Input validation testing.
- Database access security review.
- Output encoding verification.
- Assessment ownership verification.
- Information disclosure review.
- Dependency vulnerability assessment.
- Configuration security review.
- Transport security verification.
- Backup and recovery validation.

Security testing must be conducted within
authorised environments using approved test
accounts and fictional assessment data.

### 20.13 Current Security Limitations

The current prototype does not provide complete
production security controls.

Known limitations include:

- Shared teacher access only; no individual accounts.
- No enforced role-based authorisation.
- No verified participant identity.
- All teachers using the shared credential can read all reports.
- No assessment ownership enforcement.
- No guaranteed persistent cloud storage.
- No formal data retention policy.
- No verified automated database recovery.
- No completed independent security assessment.
- No established production security certification.

### 20.14 Production Readiness Conditions

Before the application is used with actual
participant information, the following conditions
should be satisfied:

1. Replace shared credentials with individual authentication.
2. Implement server-side authorisation.
3. Restrict assessment ownership and report access.
4. Establish persistent database storage.
5. Implement verified backup and recovery procedures.
6. Validate application security controls.
7. Establish appropriate data privacy procedures.
8. Complete relevant performance testing.
9. Resolve critical security and integrity defects.
10. Obtain appropriate stakeholder approval.

### 20.15 Security and Privacy Disclaimer

lessyouknow is currently intended for educational,
development and demonstration purposes.

The prototype must not be treated as a certified
production examination platform.

Real participant information, confidential
assessment records and sensitive institutional
information should not be entered into the
current public demonstration environment.

Production deployment requires additional
engineering, security validation, operational
preparation and privacy review.

---

## 21. Product Analytics and Reporting

### 21.1 Overview

Product analytics and reporting requirements define
the information required to evaluate assessment
outcomes, monitor application usage and support
future product improvement decisions.

lessyouknow currently provides assessment-related
analytics through the Teacher Dashboard and
Results interfaces.

Advanced product analytics, user engagement
tracking and operational monitoring are proposed
for future product releases.

### 21.2 Analytics Objectives

| Objective ID | Analytics Objective |
|---|---|
| AO-001 | Monitor assessment participation |
| AO-002 | Measure assessment performance |
| AO-003 | Identify assessment outcome variations |
| AO-004 | Provide individual assessment reports |
| AO-005 | Support teacher decision-making |
| AO-006 | Evaluate assessment effectiveness |
| AO-007 | Monitor application performance |
| AO-008 | Identify product usability improvements |
| AO-009 | Support data-driven product development |
| AO-010 | Improve operational reliability |

### 21.3 Analytics Classification

| Analytics Category | Purpose | Status |
|---|---|---|
| Assessment Analytics | Measure assessment outcomes | Implemented |
| Participant Analytics | Review individual assessment attempts | Implemented |
| Quiz-Level Analytics | Evaluate individual quiz performance | Implemented |
| Aggregate Analytics | Measure overall assessment performance | Implemented |
| Product Usage Analytics | Measure feature adoption | Planned |
| User Engagement Analytics | Understand user interactions | Planned |
| Performance Analytics | Monitor application responsiveness | Pending Validation |
| Operational Analytics | Monitor application health | Planned |
| Security Analytics | Monitor relevant security events | Planned |

### 21.4 Assessment Analytics Requirements

| Analytics ID | Metric | Calculation or Source | Status |
|---|---|---|---|
| AN-001 | Total Quizzes | Count of available quizzes | Implemented |
| AN-002 | Total Attempts | Count of recorded attempts | Implemented |
| AN-003 | Average Performance | Average assessment percentage | Implemented |
| AN-004 | Highest Performance | Maximum assessment percentage | Implemented |
| AN-005 | Lowest Performance | Minimum assessment percentage | Implemented |
| AN-006 | Quiz Question Count | Number of questions per quiz | Implemented |
| AN-007 | Quiz Participation | Recorded attempts per quiz | Implemented |
| AN-008 | Quiz Average Performance | Average attempt percentage per quiz | Implemented |
| AN-009 | Quiz Highest Performance | Highest attempt percentage per quiz | Implemented |
| AN-010 | Quiz Lowest Performance | Lowest attempt percentage per quiz | Implemented |
| AN-011 | Individual Assessment Score | Awarded assessment marks | Implemented |
| AN-012 | Question-Level Evaluation | Recorded evaluation outcome | Implemented |

### 21.5 Dashboard Reporting Requirements

The Teacher Dashboard should provide a centralised
summary of available assessment information.

#### 21.5.1 Summary Metrics

The dashboard should display:

- Total available quizzes.
- Total recorded assessment attempts.
- Average assessment performance.
- Highest recorded performance.
- Lowest recorded performance.

#### 21.5.2 Quiz-Specific Metrics

The dashboard should provide:

- Quiz title.
- Number of assessment questions.
- Total assessment attempts.
- Average performance percentage.
- Highest performance percentage.
- Lowest performance percentage.

#### 21.5.3 Visual Analytics

Visual analytics should:

- Communicate assessment information clearly.
- Maintain consistent measurement units.
- Avoid misleading graphical representations.
- Provide understandable metric labels.
- Handle empty datasets appropriately.
- Remain readable across supported appearance themes.

### 21.6 Individual Assessment Reporting

Individual assessment reports should provide
sufficient information to review a recorded
assessment submission.

| Report Field | Description |
|---|---|
| Participant Name | Name supplied during participation |
| Assessment Title | Name of the attempted quiz |
| Assessment Score | Marks awarded |
| Submission Timestamp | Recorded assessment submission time |
| Question Description | Assessment question content |
| Question Type | MCQ or theoretical |
| Submitted Response | Participant-provided answer |
| Reference Answer | Configured correct or expected answer |
| Evaluation Outcome | Correct or incorrect according to configured rules |

Individual reports should be restricted to
authorised users before production deployment.

### 21.7 Proposed Product Usage Analytics

The following metrics may be introduced during
future development iterations.

| Analytics ID | Proposed Metric | Purpose |
|---|---|---|
| AN-013 | Daily Active Users | Measure daily engagement |
| AN-014 | Monthly Active Users | Measure monthly engagement |
| AN-015 | Quiz Creation Rate | Measure assessment creation activity |
| AN-016 | Quiz Completion Rate | Identify successful participation |
| AN-017 | Assessment Abandonment Rate | Identify incomplete assessment journeys |
| AN-018 | Feature Adoption Rate | Measure usage of individual capabilities |
| AN-019 | Returning User Rate | Measure repeat product usage |
| AN-020 | Average Session Duration | Understand user interaction duration |
| AN-021 | User Retention Rate | Measure continued product usage |
| AN-022 | User Satisfaction Score | Evaluate user experience |

Reliable measurement of unique users and retention
requires a suitable identity or privacy-preserving
measurement strategy.

Participant-supplied names must not be treated
as reliable unique user identifiers.

### 21.8 Proposed Operational Analytics

| Analytics ID | Metric | Purpose |
|---|---|---|
| AN-023 | Application Availability | Monitor service accessibility |
| AN-024 | Average Response Time | Measure application responsiveness |
| AN-025 | P95 Response Time | Measure high-percentile request latency |
| AN-026 | Request Failure Rate | Identify unsuccessful requests |
| AN-027 | Database Error Rate | Identify database operation failures |
| AN-028 | Concurrent User Capacity | Evaluate simultaneous usage |
| AN-029 | Requests Per Second | Measure application throughput |
| AN-030 | Deployment Success Rate | Evaluate deployment reliability |

These metrics require appropriate monitoring,
instrumentation or controlled performance testing.

### 21.9 Product Analytics Calculation Methods

#### 21.9.1 Quiz Completion Rate

    Quiz Completion Rate =
    (Completed Quiz Attempts /
    Started Quiz Attempts) × 100

#### 21.9.2 Assessment Abandonment Rate

    Assessment Abandonment Rate =
    (Abandoned Quiz Attempts /
    Started Quiz Attempts) × 100

An abandonment timeout and measurement window
must be defined before calculation.

#### 21.9.3 Feature Adoption Rate

    Feature Adoption Rate =
    (Eligible Users Using a Feature /
    Total Eligible Active Users) × 100

#### 21.9.4 Returning User Rate

    Returning User Rate =
    (Returning Active Users /
    Total Active Users) × 100

#### 21.9.5 Request Failure Rate

    Request Failure Rate =
    (Failed Requests /
    Total Requests) × 100

#### 21.9.6 Deployment Success Rate

    Deployment Success Rate =
    (Successful Deployments /
    Total Deployment Attempts) × 100

#### 21.9.7 Application Throughput

    Requests Per Second =
    Total Processed Requests /
    Measurement Duration in Seconds

All calculations require valid non-zero
denominators and explicitly defined measurement
periods.

### 21.10 Reporting Requirements

| Report ID | Report Name | Status |
|---|---|---|
| RPT-001 | Individual Assessment Result | Implemented |
| RPT-002 | Assessment Attempt Listing | Implemented |
| RPT-003 | Detailed Response Report | Implemented |
| RPT-004 | Teacher Dashboard Summary | Implemented |
| RPT-005 | Quiz-Specific Performance Report | Implemented |
| RPT-006 | Downloadable PDF Report | Planned |
| RPT-007 | CSV Assessment Export | Planned |
| RPT-008 | Historical Performance Trend Report | Planned |
| RPT-009 | Question Difficulty Report | Planned |
| RPT-010 | Participant Progress Report | Planned |
| RPT-011 | Assessment Completion Report | Planned |
| RPT-012 | Application Performance Report | Planned |

### 21.11 Analytics Accuracy Requirements

Analytics calculations should satisfy the
following conditions:

- Use valid and relevant assessment records.
- Prevent duplicate counting.
- Maintain consistent calculation methods.
- Handle assessments containing different
  numbers of questions.
- Prevent division-by-zero errors.
- Distinguish missing information from zero values.
- Maintain consistent timestamp interpretation.
- Apply rounding only for presentation where appropriate.
- Avoid treating repeated attempts as unique users.

### 21.12 Analytics Privacy Requirements

Future analytics implementation should:

- Collect only necessary information.
- Avoid unnecessary personal identifiers.
- Restrict access to individual-level reporting.
- Define appropriate data retention periods.
- Avoid exposing confidential assessment data.
- Use aggregated information where appropriate.
- Review applicable privacy obligations.
- Provide transparent information regarding
  data collection and usage.

### 21.13 Current Analytics Limitations

The current prototype does not provide:

- Verified unique participant identification.
- Long-term user retention analytics.
- Formal user engagement tracking.
- Comprehensive operational monitoring.
- Guaranteed historical data retention.
- Automated report export.
- Real-time infrastructure monitoring.
- Verified production performance benchmarks.

Assessment statistics reflect available database
records and should not be interpreted as complete
historical records when storage persistence is
not guaranteed.

---

## 22. Future Product Roadmap

### 22.1 Overview

The product roadmap establishes a proposed
direction for the continued development of lessyouknow.

The roadmap focuses on improving product security,
reliability, assessment capabilities, usability
and scalability.

Future releases are subject to stakeholder
approval, technical feasibility, resource
availability and development priorities.

### 22.2 Roadmap Objectives

| Roadmap ID | Objective |
|---|---|
| RO-001 | Strengthen application security |
| RO-002 | Establish durable assessment storage |
| RO-003 | Improve concurrent participation support |
| RO-004 | Expand assessment configuration capabilities |
| RO-005 | Improve assessment reporting |
| RO-006 | Improve product accessibility |
| RO-007 | Introduce intelligent evaluation capabilities |
| RO-008 | Support institutional assessment workflows |
| RO-009 | Improve operational reliability |
| RO-010 | Support maintainable long-term development |

### 22.3 Proposed Release Overview

| Release | Development Focus | Status |
|---|---|---|
| Version 1.0 | Core Assessment MVP | Prototype Implemented |
| Version 1.1 | Security and Reliability | Proposed |
| Version 1.2 | Advanced Assessment Management | Proposed |
| Version 1.3 | Analytics and Reporting | Proposed |
| Version 2.0 | Intelligent Assessment | Proposed |
| Version 3.0 | Institutional Platform | Proposed |

Version identifiers are planning labels and
do not represent existing repository release tags.

### 22.4 Version 1.0 — Core Assessment MVP

**Objective**

Deliver a functional web-based assessment
prototype within the allocated internship
development duration.

**Implemented Capabilities**

- Modern web-based user interface.
- Quiz creation.
- Multiple-choice questions.
- Theoretical questions.
- Mixed assessment support.
- Automatic MCQ evaluation.
- Keyword-based theoretical evaluation.
- Automatic score calculation.
- Immediate result generation.
- Quiz Library.
- Assessment response recording.
- Detailed assessment reports.
- Teacher Dashboard.
- Performance analytics.
- Light and dark appearance themes.
- Automated unit testing.
- Git-based version control.
- Continuous integration workflow.
- Automated cloud deployment.

**Current Limitations**

- Shared teacher access only; no individual accounts.
- No enforced role-based access control.
- Maximum five questions per quiz.
- No guaranteed durable cloud database.
- No established maximum concurrent capacity.
- Rule-based theoretical evaluation.
- Limited production monitoring.
- Comprehensive security validation pending.

**Release Classification**

Functional demonstration prototype.

### 22.5 Version 1.1 — Security and Reliability

**Objective**

Establish a stronger foundation for secure
and reliable assessment operations.

**Proposed Features**

| Roadmap Item | Feature | Priority |
|---|---|---|
| RM-001 | Secure user registration | High |
| RM-002 | User authentication | High |
| RM-003 | Role-based access control | High |
| RM-004 | Assessment ownership restrictions | High |
| RM-005 | Private participant results | High |
| RM-006 | Persistent relational database | High |
| RM-007 | Automated database backups | High |
| RM-008 | Database restoration procedures | High |
| RM-009 | Server-side submission protection | High |
| RM-010 | Performance and concurrency validation | High |
| RM-011 | Security validation | High |
| RM-012 | Operational monitoring | High |

**Proposed Exit Criteria**

- Protected workflows require authentication.
- Resource-level authorisation is verified.
- Assessment records survive redeployments.
- Database recovery is successfully tested.
- Approved performance targets are evaluated.
- Critical security issues are resolved.
- Production privacy requirements are reviewed.

### 22.6 Version 1.2 — Advanced Assessment Management

**Objective**

Expand the assessment capabilities available
to teachers and participants.

| Roadmap Item | Feature | Priority |
|---|---|---|
| RM-013 | Quiz editing | High |
| RM-014 | Quiz deletion | High |
| RM-015 | Configurable question limits | High |
| RM-016 | Question bank management | Medium |
| RM-017 | Timed assessments | Medium |
| RM-018 | Assessment scheduling | Medium |
| RM-019 | Randomised question order | Medium |
| RM-020 | Randomised answer options | Medium |
| RM-021 | Custom marking schemes | Medium |
| RM-022 | Negative marking | Medium |
| RM-023 | Partial marking | Medium |
| RM-024 | Multiple attempt restrictions | Medium |
| RM-025 | Assessment publishing controls | Medium |

**Proposed Exit Criteria**

- Teachers can manage authorised assessments.
- Configurable question limits are validated.
- Assessment rules are enforced on the server.
- Historical assessment records remain consistent.
- Existing assessment workflows pass regression tests.

### 22.7 Version 1.3 — Analytics and Reporting

**Objective**

Provide more comprehensive assessment information
and performance analysis capabilities.

| Roadmap Item | Feature | Priority |
|---|---|---|
| RM-026 | PDF report generation | Medium |
| RM-027 | CSV report export | Medium |
| RM-028 | Participant progress tracking | Medium |
| RM-029 | Historical performance analytics | Medium |
| RM-030 | Question difficulty analysis | Medium |
| RM-031 | Assessment comparison | Medium |
| RM-032 | Advanced dashboard filtering | Medium |
| RM-033 | Automated assessment notifications | Medium |
| RM-034 | Assessment completion analytics | Medium |
| RM-035 | Teacher feedback management | Medium |

**Proposed Exit Criteria**

- Generated reports match source assessment records.
- Exported information respects access permissions.
- Analytics calculations are independently verified.
- Historical reporting uses reliable stored records.

### 22.8 Version 2.0 — Intelligent Assessment

**Objective**

Explore intelligent assessment support beyond
deterministic keyword matching.

| Roadmap Item | Feature | Priority |
|---|---|---|
| RM-036 | Semantic answer evaluation | Research |
| RM-037 | Context-aware theoretical assessment | Research |
| RM-038 | Rubric-based evaluation | Research |
| RM-039 | Automated formative feedback | Research |
| RM-040 | Intelligent question generation | Research |
| RM-041 | Personalised practice recommendations | Research |
| RM-042 | Adaptive assessment difficulty | Research |
| RM-043 | Evaluation confidence indicators | Research |
| RM-044 | Teacher review and override | High |
| RM-045 | Evaluation fairness monitoring | High |

**Proposed Evaluation Safeguards**

- Validate evaluation against expert-reviewed answers.
- Measure false-positive and false-negative outcomes.
- Evaluate performance across different writing styles.
- Protect participant information.
- Document evaluation limitations.
- Provide human review mechanisms.
- Allow authorised correction of evaluation outcomes.
- Maintain appropriate evaluation audit records.
- Avoid unsupported claims of evaluation accuracy.

Intelligent evaluation should not be used as
the sole decision-maker for high-stakes assessments
without appropriate validation and human oversight.

### 22.9 Version 3.0 — Institutional Platform

**Objective**

Support larger educational and organisational
assessment workflows.

| Roadmap Item | Feature | Priority |
|---|---|---|
| RM-046 | Organisation management | Future |
| RM-047 | Department management | Future |
| RM-048 | Class and batch management | Future |
| RM-049 | Institutional administrator accounts | Future |
| RM-050 | Learning management system integration | Future |
| RM-051 | External API integration | Future |
| RM-052 | Single sign-on | Future |
| RM-053 | Multilingual interface | Future |
| RM-054 | Native mobile applications | Future |
| RM-055 | Scalable infrastructure architecture | Future |

**Proposed Exit Criteria**

- Institutional access boundaries are verified.
- Organisation-specific information is isolated.
- Infrastructure performance is validated.
- Integration requirements are documented.
- Applicable security and privacy reviews are completed.
- Support and maintenance procedures are established.

### 22.10 Proposed Roadmap Sequence

    Version 1.0
    Core Assessment MVP
            |
            v
    Version 1.1
    Security and Reliability
            |
            v
    Version 1.2
    Advanced Assessment Management
            |
            v
    Version 1.3
    Analytics and Reporting
            |
            v
    Version 2.0
    Intelligent Assessment
            |
            v
    Version 3.0
    Institutional Platform

### 22.11 Roadmap Dependencies

| Proposed Capability | Required Dependency |
|---|---|
| Private Assessment Reports | Authentication and authorisation |
| Long-Term Performance Tracking | Persistent database storage |
| Participant Progress Analytics | Verified participant identity |
| Timed Assessments | Reliable server-side timing |
| Report Export | Verified reporting and access controls |
| Intelligent Evaluation | Validated assessment data and evaluation methods |
| Institutional Platform | Organisation-level access isolation |
| Large-Scale Participation | Validated scalable infrastructure |

### 22.12 Roadmap Governance

Future roadmap decisions should consider:

- Stakeholder priorities.
- User feedback.
- Business value.
- Technical feasibility.
- Security implications.
- Privacy requirements.
- Development effort.
- Infrastructure costs.
- Operational complexity.
- Testing requirements.

No proposed release date or implementation
commitment is established by this roadmap.

---

## 23. Requirements Traceability

### 23.1 Overview

Requirements traceability establishes relationships
between business objectives, product capabilities,
functional requirements, user stories, feature
specifications and validation activities.

Traceability supports requirement coverage,
change impact analysis, testing and product
acceptance.

### 23.2 Traceability Objectives

| Objective ID | Traceability Objective |
|---|---|
| TO-001 | Maintain alignment with business requirements |
| TO-002 | Identify product requirement coverage |
| TO-003 | Connect user stories to functional requirements |
| TO-004 | Associate requirements with product features |
| TO-005 | Support test case development |
| TO-006 | Identify missing requirement coverage |
| TO-007 | Support requirement change analysis |
| TO-008 | Maintain development accountability |
| TO-009 | Support release readiness assessment |
| TO-010 | Provide supporting information for stakeholder review |

### 23.3 Requirement Identification Convention

| Prefix | Description | Example |
|---|---|---|
| BP | Business Problem | BP-001 |
| BO | Business Objective | BO-001 |
| BR | Business Requirement | BR-001 |
| BL | Business Rule | BL-001 |
| CAP | Product Capability | CAP-001 |
| PG | Product Goal | PG-001 |
| KPI | Key Performance Indicator | KPI-001 |
| UP | User Persona | UP-001 |
| UR | User Role | UR-001 |
| EP | Product Epic | EP-001 |
| US | User Story | US-001 |
| FR | Functional Requirement | FR-001 |
| NFR | Non-Functional Requirement | NFR-001 |
| FTR | Feature Specification | FTR-001 |
| UI | User Interface Requirement | UI-001 |
| EL | Evaluation Logic | EL-001 |
| ENT | Data Entity | ENT-001 |
| DR | Data Requirement | DR-001 |
| ERR | Error Scenario | ERR-001 |
| AC | Acceptance Criterion | AC-001 |
| SEC | Security Requirement | SEC-001 |
| PRI | Privacy Requirement | PRI-001 |
| AIR | Assessment Integrity Requirement | AIR-001 |
| AN | Analytics Requirement | AN-001 |
| RM | Roadmap Item | RM-001 |
| TR | Proposed Technical Requirement | TR-001 |
| TC | Proposed Test Case | TC-001 |

Requirement identifiers should be interpreted
within their respective source documents.

Technical requirement and test case identifiers
are proposed conventions pending creation of
the corresponding documentation.

### 23.4 Traceability Hierarchy

    Business Requirements Document
                 |
                 v
        Business Requirements
                 |
                 v
          Product Capabilities
                 |
                 v
            Product Epics
                 |
                 v
             User Stories
                 |
                 v
     Functional and Non-Functional
              Requirements
                 |
                 v
         Feature Specifications
                 |
                 v
         Acceptance Criteria
                 |
                 v
         Technical Requirements
                 |
                 v
            Implementation
                 |
                 v
              Test Cases
                 |
                 v
          Validation Evidence
                 |
                 v
        Stakeholder Acceptance

The hierarchy represents a logical traceability
structure rather than the chronological order
in which the current prototype was developed.

Individual requirements may have multiple
relationships across different documentation
levels.

### 23.5 Business-to-Product Requirement Mapping

| Business Requirement | Product Capability | Related Functional or Non-Functional Requirements |
|---|---|---|
| BR-001 | CAP-001 | FR-007 to FR-018 |
| BR-002 | CAP-002 | FR-019 to FR-025 |
| BR-003 | CAP-003 | FR-026 to FR-033 |
| BR-004 | CAP-007 | FR-048, FR-049, FR-054, FR-055 |
| BR-005 | CAP-008 | FR-050 to FR-055 |
| BR-006 | CAP-009 | FR-056 to FR-058 |
| BR-007 | CAP-010 | FR-059, FR-060 |
| BR-008 | CAP-005 | FR-034 to FR-039 |
| BR-009 | CAP-011 | FR-061, FR-062 |
| BR-010 | CAP-012 | FR-067, FR-069 to FR-074 |
| BR-011 | CAP-014, CAP-015 | FR-075 to FR-082 |
| BR-012 | CAP-013 | FR-061 to FR-068 |
| BR-013 | CAP-018 | FR-001, NFR-068 |
| BR-014 | CAP-017 | FR-009, FR-017, FR-022, FR-030, FR-041, FR-088 |
| BR-015 | CAP-016 | FR-083 to FR-086 |
| BR-016 | CAP-019 | NFR-007, NFR-009, NFR-013 |
| BR-017 | CAP-020 | NFR-062 to NFR-064 |
| BR-018 | CAP-021, CAP-022 | FR-089 to FR-093 |

The above mapping represents preliminary
requirement relationships and should be checked
against the source BRD during formal traceability
review.

### 23.6 Epic-to-Requirement Mapping

| Epic ID | User Stories | Related Requirements |
|---|---|---|
| EP-001 | US-001 to US-003 | FR-001 to FR-006 |
| EP-002 | US-004 to US-012 | FR-007 to FR-033 |
| EP-003 | US-013 to US-017 | FR-034 to FR-039, FR-094, FR-095 |
| EP-004 | US-018 to US-022 | FR-040 to FR-047 |
| EP-005 | US-023 to US-026 | FR-048 to FR-058 |
| EP-006 | US-027 to US-031 | FR-059 to FR-074 |
| EP-007 | US-032 to US-036 | FR-075 to FR-082 |
| EP-008 | US-037 to US-040 | FR-083 to FR-088, NFR-033 to NFR-052 |
| EP-009 | US-041 to US-046 | FR-089 to FR-093, FR-105, NFR-021 to NFR-032, NFR-062 |
| EP-010 | US-047 to US-052 | FR-096 to FR-104 |

### 23.7 Feature-to-Acceptance Mapping

| Feature ID | Feature | Related Acceptance Criteria |
|---|---|---|
| FTR-001 | Home and Navigation | AC-001 to AC-004 |
| FTR-002 | Quiz Creation | AC-005 to AC-010 |
| FTR-003 | Multiple-Choice Questions | AC-011 to AC-013 |
| FTR-004 | Theoretical Questions | AC-016, AC-017 |
| FTR-005 | Quiz Library | AC-003, AC-023 |
| FTR-006 | Assessment Participation | AC-023 to AC-026 |
| FTR-007 | Automated MCQ Evaluation | AC-014, AC-015 |
| FTR-008 | Automated Theoretical Evaluation | AC-018 to AC-022 |
| FTR-009 | Score Calculation | AC-027 to AC-029 |
| FTR-010 | Immediate Results | AC-030 |
| FTR-011 | Attempt Recording | AC-031, AC-032, AC-034 |
| FTR-012 | Detailed Assessment Reports | AC-033 |
| FTR-013 | Teacher Dashboard | AC-035 to AC-039 |
| FTR-014 | Theme Management | AC-040, AC-041 |
| FTR-015 | Input Validation | AC-006, AC-009, AC-012, AC-013, AC-017, AC-024 |

AC-042 through AC-045 provide additional coverage
for responsive behaviour, concurrent participation,
performance and database failure handling.

### 23.8 Example End-to-End Traceability

#### 23.8.1 Automatic Theoretical Evaluation

| Traceability Level | Reference |
|---|---|
| Business Requirement | BR-005 |
| Product Capability | CAP-008 |
| Product Epic | EP-005 |
| User Story | US-024 |
| Functional Requirements | FR-050 to FR-055 |
| Feature Specification | FTR-008 |
| Evaluation Rules | EL-022 to EL-028 |
| Acceptance Criteria | AC-018 to AC-022 |
| Data Entity | ENT-002, ENT-004 |
| Technical Requirement | Pending TRD Mapping |
| Test Case | Pending Test Documentation |
| Validation Evidence | Pending Formal Mapping |

#### 23.8.2 Quiz Creation

| Traceability Level | Reference |
|---|---|
| Business Requirement | BR-001 |
| Product Capability | CAP-001 |
| Product Epic | EP-002 |
| User Stories | US-004 to US-012 |
| Functional Requirements | FR-007 to FR-018 |
| Feature Specification | FTR-002 |
| Acceptance Criteria | AC-005 to AC-010 |
| Data Entities | ENT-001, ENT-002 |
| Technical Requirement | Pending TRD Mapping |
| Test Case | Pending Test Documentation |

#### 23.8.3 Concurrent Participation

| Traceability Level | Reference |
|---|---|
| Business Requirement | BR-016 |
| Product Capability | CAP-019 |
| Non-Functional Requirements | NFR-007, NFR-009, NFR-013 |
| Acceptance Criterion | AC-043 |
| Test Type | Controlled Load Testing |
| Validation Status | Pending Validation |
| Performance Evidence | Not Yet Established |

### 23.9 Requirements Coverage Metrics

The following metrics are proposed for requirement
coverage analysis.

#### Requirement Mapping Coverage

    Mapping Coverage =
    (Requirements With Valid Mappings /
    Total Applicable Requirements) × 100

#### Test Coverage by Requirement

    Requirement Test Coverage =
    (Requirements Linked to Test Cases /
    Total Applicable Requirements) × 100

#### Validated Requirement Coverage

    Validated Coverage =
    (Requirements With Sufficient Passing Evidence /
    Total Applicable Requirements) × 100

#### Acceptance Criteria Pass Rate

    Acceptance Pass Rate =
    (Passed Acceptance Criteria /
    Executed Acceptance Criteria) × 100

Coverage calculations must identify their
applicable release scope and exclusions.

No formal coverage percentage is claimed until
the underlying mappings and evidence have
been verified.

### 23.10 Change Impact Analysis

When a requirement is modified, the following
related items should be reviewed:

1. Business objectives.
2. Business requirements.
3. Product capabilities.
4. User stories.
5. Functional requirements.
6. Non-functional requirements.
7. Technical specifications.
8. Database structure.
9. Application source code.
10. Acceptance criteria.
11. Test cases.
12. User documentation.
13. Deployment configuration.
14. Release documentation.

### 23.11 Requirements Traceability Matrix

A separate Requirements Traceability Matrix
will be prepared to establish detailed mappings
between the relevant project artefacts.

The proposed matrix will contain:

- Business requirement identifier.
- Product requirement identifier.
- User story identifier.
- Functional requirement identifier.
- Non-functional requirement identifier.
- Technical requirement identifier.
- Feature identifier.
- Acceptance criterion identifier.
- Test case identifier.
- Implementation status.
- Test execution status.
- Supporting evidence.
- Defect reference.
- Review status.

The current section provides preliminary
traceability relationships and does not replace
the complete Requirements Traceability Matrix.

---

## 24. Review and Approval

### 24.1 Overview

This section establishes the proposed review,
approval, maintenance and change management
process for the lessyouknow Product Requirements
Document.

The document is intended to provide a common
reference for product functionality, technical
planning, implementation review, testing and
future development.

### 24.2 Document Ownership

| Attribute | Details |
|---|---|
| Document Title | Product Requirements Document |
| Document Identifier | EVALORA-PRD-001 |
| Product Name | lessyouknow |
| Project Title | Online Quiz Platform |
| Document Version | 1.1 |
| Document Author | Prajit D. Sukumar |
| Document Format | Markdown |
| Document Status | Draft – Pending Review |
| Associated BRD | EVALORA-BRD-001 |
| Review Status | Pending |
| Approval Status | Pending |

### 24.3 Proposed Review Responsibilities

| Reviewer Role | Responsibility | Status |
|---|---|---|
| Document Author | Prepare and maintain product requirements | Draft Prepared |
| Project Mentor | Review project scope and requirements | Pending |
| Business Stakeholder | Validate business alignment | Pending |
| Technical Reviewer | Review technical feasibility | Pending |
| Quality Reviewer | Review testability and acceptance criteria | Pending |
| Security Reviewer | Review security and privacy requirements | Pending |

The reviewer roles represent proposed review
responsibilities and do not establish the
appointment of separate individuals or teams.

### 24.4 Document Review Checklist

| Review ID | Review Item | Status |
|---|---|---|
| REV-001 | Document identification and version control | Pending Verification |
| REV-002 | Product overview and objectives | Pending Verification |
| REV-003 | Business requirement alignment | Pending Verification |
| REV-004 | Product scope completeness | Pending Verification |
| REV-005 | User persona assumptions | Pending Verification |
| REV-006 | User story completeness | Pending Verification |
| REV-007 | Functional requirement accuracy | Pending Verification |
| REV-008 | Non-functional requirement feasibility | Pending Verification |
| REV-009 | Feature specification accuracy | Pending Verification |
| REV-010 | User interface requirements | Pending Verification |
| REV-011 | Evaluation logic accuracy | Pending Verification |
| REV-012 | Database requirement accuracy | Pending Verification |
| REV-013 | Error handling coverage | Pending Verification |
| REV-014 | Acceptance criteria testability | Pending Verification |
| REV-015 | Feature prioritisation | Pending Verification |
| REV-016 | Dependency documentation | Pending Verification |
| REV-017 | Security and privacy requirements | Pending Verification |
| REV-018 | Analytics and reporting requirements | Pending Verification |
| REV-019 | Future roadmap feasibility | Pending Verification |
| REV-020 | Requirement traceability | Pending Verification |
| REV-021 | Consistency with implemented application | Pending Verification |
| REV-022 | Markdown formatting and structure | Pending Verification |
| REV-023 | Supporting document references | Pending Verification |
| REV-024 | Stakeholder acceptance | Pending Review |

### 24.5 Document Approval Register

| Role | Name | Decision | Date |
|---|---|---|---|
| Prepared By | Prajit D. Sukumar | Draft Prepared | 23 December 2026 |
| Reviewed By | To Be Confirmed | Pending | — |
| Technical Review | To Be Confirmed | Pending | — |
| Approved By | To Be Confirmed | Pending | — |

No formal stakeholder approval is implied by
the preparation or completion of this document.

### 24.6 Review Decision Classification

| Decision | Description |
|---|---|
| Draft | Document is under preparation or verification |
| Under Review | Document has been submitted for review |
| Changes Requested | Reviewer has identified required modifications |
| Approved with Conditions | Approval is subject to specified conditions |
| Approved | Document has received formal approval |
| Rejected | Document requires reconsideration |
| Superseded | A newer controlled version replaces the document |

### 24.7 Document Change Management

Changes to this document should follow the
following procedure:

1. Identify the required modification.
2. Document the reason for the change.
3. Identify affected requirement identifiers.
4. Evaluate business and technical impact.
5. Update relevant product requirements.
6. Update affected acceptance criteria.
7. Update traceability references.
8. Perform the required review.
9. Update the document version and revision history.
10. Commit the approved documentation changes.
11. Communicate relevant changes to stakeholders.

### 24.8 Proposed Document Versioning Policy

| Version Category | Example | Usage |
|---|---|---|
| Initial Draft | 1.0 | Initial documented requirements |
| Minor Revision | 1.1 | Clarifications and limited requirement changes |
| Minor Revision | 1.2 | Additional validated requirements |
| Major Revision | 2.0 | Significant product scope or requirement changes |

Document version numbers are independent of
application release version numbers.

### 24.9 Documentation Maintenance

The Product Requirements Document should be
reviewed when:

- Product scope changes.
- Business requirements are modified.
- New user stories are introduced.
- Existing features are redesigned.
- Evaluation rules are modified.
- Database requirements change.
- Security requirements are revised.
- Performance targets are updated.
- New technical limitations are discovered.
- Stakeholder feedback is received.
- A significant product release is planned.

### 24.10 Associated Project Documentation

| Document | Filename or Reference | Status |
|---|---|---|
| Business Requirements Document | BRD.md | Draft Prepared |
| Product Requirements Document | PRD.md | Draft Prepared |
| Technical Requirements Document | TRD.md | Draft Prepared |
| Functional Requirements Summary | requirements.md | Available |
| Architecture Documentation | architecture.md | Available |
| Testing Documentation | testing.md | Available |
| Deployment Documentation | deployment.md | Available |
| User Guide | user-guide.md | Available |
| Requirements Traceability Matrix | RTM.md | Draft Prepared |
| Detailed Test Cases | test-cases.md | Draft Prepared |
| Performance Testing Report | performance-testing.md | Draft Prepared |
| System Architecture Diagram | To Be Defined | Planned |
| Entity Relationship Diagram | To Be Defined | Planned |
| Use Case Diagram | To Be Defined | Planned |
| Application Flowcharts | To Be Defined | Planned |

### 24.11 Outstanding Validation Activities

The following activities remain outstanding
for formal product validation:

- Detailed requirement-to-code verification.
- Complete requirement-to-test mapping.
- Controlled concurrent user testing.
- Application performance benchmarking.
- Comprehensive cross-browser testing.
- Mobile compatibility testing.
- Accessibility validation.
- Security assessment.
- Database integrity verification.
- Data persistence validation.
- Stakeholder review.
- Formal acceptance and approval.

### 24.12 Document Conclusion

This Product Requirements Document establishes
a structured description of lessyouknow's product
objectives, user expectations, functional
requirements, non-functional requirements,
assessment rules, data requirements and future
development opportunities.

The current implementation demonstrates the
core digital assessment lifecycle, including
assessment creation, participation, automated
rule-based evaluation, response recording,
result generation and performance reporting.

The document distinguishes between implemented
prototype functionality, proposed enhancements
and requirements pending validation.

The current product should be considered a
functional internship demonstration prototype
rather than a production-certified assessment
platform.

Further development should prioritise security,
data persistence, reliability, scalability and
validated assessment quality.

---

**End of Product Requirements Document**

**lessyouknow — Online Quiz Platform**

**find out how much.**

Prepared by: Prajit D. Sukumar

Document ID: EVALORA-PRD-001

Version: 1.0

Status: Draft – Pending Review

---

## Feature extension — Bulk import and question allocation

FR-106–FR-112 and NFR-076–NFR-077, plus acceptance criteria for the new import and allocation functionality, are in the [feature SDLC change record](bulk-import-allocation.md#1-business-change-and-requirements). The original requirement inventory is the pre-feature baseline.
