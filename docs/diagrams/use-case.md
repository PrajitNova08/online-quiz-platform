# lessyouknow — Use Case Diagram

## 1. Overview

This diagram represents the interactions between
users and the lessyouknow Online Quiz Platform.

## 2. Use Case Diagram

```mermaid
flowchart LR

    T[Teacher]
    S[Student]

    subgraph lessyouknow Online Quiz Platform

        UC1([Create Quiz])
        UC2([Configure MCQ Questions])
        UC3([Configure Theoretical Questions])
        UC4([View Quiz Library])
        UC5([Select Quiz])
        UC6([Enter Student Name])
        UC7([Answer Questions])
        UC8([Submit Quiz])
        UC9([Automatically Evaluate Answers])
        UC10([Calculate Score])
        UC11([View Immediate Results])
        UC12([View All Results])
        UC13([View Detailed Reports])
        UC14([View Analytics Dashboard])
        UC15([Switch Theme])
        UC16([Store Responses])

    end

    T --- UC1
    T --- UC2
    T --- UC3
    T --- UC4
    T --- UC12
    T --- UC13
    T --- UC14
    T --- UC15

    S --- UC4
    S --- UC5
    S --- UC6
    S --- UC7
    S --- UC8
    S --- UC11
    S --- UC15

    UC8 -.->|includes| UC9
    UC9 -.->|includes| UC10
    UC8 -.->|includes| UC16

```

## 3. Actor Definitions

| Actor ID | Actor | Responsibility |
|---|---|---|
| ACT-001 | Teacher | Creates quizzes and reviews performance |
| ACT-002 | Student | Attempts quizzes and views scores |

## 4. Use Case Inventory

| ID | Use Case | Primary Actor |
|---|---|---|
| UC-001 | Create Quiz | Teacher |
| UC-002 | Configure MCQ Questions | Teacher |
| UC-003 | Configure Theoretical Questions | Teacher |
| UC-004 | View Quiz Library | Both |
| UC-005 | Select Quiz | Student |
| UC-006 | Enter Student Name | Student |
| UC-007 | Answer Questions | Student |
| UC-008 | Submit Quiz | Student |
| UC-009 | Automatically Evaluate Answers | System |
| UC-010 | Calculate Score | System |
| UC-011 | View Immediate Results | Student |
| UC-012 | View All Results | Teacher |
| UC-013 | View Detailed Reports | Teacher |
| UC-014 | View Analytics Dashboard | Teacher |
| UC-015 | Switch Theme | Both |
| UC-016 | Store Responses | System |

## 5. Teacher Workflow

1. Access the application.
2. Open the quiz creation page.
3. Enter the quiz title.
4. Configure questions and evaluation criteria.
5. Save the quiz.
6. Review submitted responses.
7. Access individual performance reports.
8. Review dashboard analytics.

## 6. Student Workflow

1. Access the application.
2. Open the quiz library.
3. Select an available quiz.
4. Enter a student name.
5. Answer all questions.
6. Submit the assessment.
7. Receive automatically calculated results.

## 7. Automated System Operations

- Validate submitted information.
- Evaluate multiple-choice answers.
- Evaluate theoretical answers using keyword matching.
- Apply the 60% keyword matching threshold.
- Calculate the final score.
- Store submitted responses.
- Generate assessment results.
- Calculate dashboard statistics.

## 8. Technical Limitations

- Teacher and Student represent logical usage roles.
- Role-based access control is not implemented.
- Quiz creation, dashboard, results history and detailed reports require shared teacher credentials. Students can submit without an account. POST requests require a CSRF token. Individual role-based permissions are not implemented.
- Theoretical evaluation uses keyword matching,
  not semantic artificial intelligence.
- Automated operations are internal system
  behaviours, not independent external actors.

## 9. References

- [Business Requirements Document](../BRD.md)
- [Product Requirements Document](../PRD.md)
- [Technical Requirements Document](../TRD.md)
- [System Architecture](system-architecture.md)
- [Entity Relationship Diagram](erd.md)