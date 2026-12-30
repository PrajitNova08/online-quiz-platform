# lessyouknow — Application Flowchart

## 1. Overview

This document illustrates the primary application workflows,
including quiz creation, participation, automated evaluation,
result generation and performance analytics.

## 2. Main Application Flowchart

```mermaid
flowchart TD

    A([Start]) --> B[Open lessyouknow]
    B --> C[Home Page]
    C --> D{Select Action}

    D -->|Create Quiz| E[Quiz Creation Page]
    D -->|Take Quiz| F[Quiz Library]
    D -->|Results| G[Results Page]
    D -->|Dashboard| H[Analytics Dashboard]

    E --> I[Enter Quiz Details]
    I --> J[Configure Questions]
    J --> K{Valid Input?}

    K -->|No| L[Display Validation Error]
    L -->|User retries| I
    K -->|Yes| M[(Save Quiz to SQLite)]
    M --> N[Display Success Message]

    F --> O{Quizzes Available?}
    O -->|No| P[Display Empty Library]
    O -->|Yes| Q[Select Quiz]

    Q --> R[Enter Student Name]
    R --> S[Answer Questions]
    S --> T[Submit Quiz]

    T --> U{Valid Submission?}

    U -->|No| V[Display Validation Error]
    V -->|User retries| R

    U -->|Yes| W[Evaluate Answers]
    W --> X[Calculate Score]
    X --> Y[(Store Attempt and Answers)]
    Y --> Z[Display Immediate Result]

    G --> AA[Retrieve Stored Attempts]
    AA --> AB[Display Results]
    AB --> AC{Select Attempt?}
    AC -->|Yes| AD[Display Detailed Report]
    AC -->|No| AE([End])

    H --> AF[Retrieve Assessment Data]
    AF --> AG[Calculate Statistics]
    AG --> AH[Display Analytics]

    N --> AE
    P --> AE
    Z --> AE
    AD --> AE
    AH --> AE
```

## 3. Automated Evaluation Flowchart

```mermaid
flowchart TD

    A([Start Evaluation]) --> B[Initialize Score to Zero]
    B --> C[Read Next Question and Answer]
    C --> D{Question Type?}

    D -->|MCQ| E[Compare Selected and Correct Options]
    E --> F{Correct Answer?}

    D -->|Theory| G[Normalize Answer and Keywords]
    G --> H{Keywords Available?}

    H -->|No| M
    H -->|Yes| I[Count Matching Keywords]

    I --> J[Calculate Keyword Match Ratio]
    J --> K{Match at least 60 percent?}

    F -->|Yes| L[Award One Mark]
    F -->|No| M[Award Zero Marks]

    K -->|Yes| L
    K -->|No| M

    L --> N[Record Evaluation Outcome]
    M --> N

    N --> O{More Questions?}

    O -->|Yes| C
    O -->|No| P[Finalize Total Score]

    P --> Q[(Save Attempt and Individual Answers)]
    Q --> R[Display Final Result]
    R --> S([End Evaluation])
```

## 4. Quiz Creation Flowchart

```mermaid
flowchart TD

    A([Start]) --> B[Enter Quiz Title]
    B --> C[Enter Question]
    C --> D{Question Type?}

    D -->|MCQ| E[Enter Four Distinct Options]
    E --> F[Select Correct Option]

    D -->|Theory| G[Enter Expected Answer]
    G --> H[Enter Evaluation Keywords]

    F --> I{Add Another Question?}
    H --> I

    I -->|Yes| J{Below Five Questions?}
    J -->|Yes| C
    J -->|No| K[Submit Quiz]

    I -->|No| K

    K --> L{Valid Quiz Data?}

    L -->|No| M[Display Validation Error]
    M -->|User retries| B

    L -->|Yes| N[(Insert Quiz Record)]
    N --> O[(Insert Question Records)]
    O --> P[Commit Database Transaction]
    P --> Q[Display Success Message]
    Q --> R([End])
```

## 5. Results and Analytics Flowchart

```mermaid
flowchart TD

    A([Start]) --> B{Select Reporting Feature}

    B -->|Results| C[Retrieve Stored Attempts]
    C --> D[Retrieve Quiz Information]
    D --> E[Calculate Result Percentages]
    E --> F[Format Submission Time in IST]
    F --> G[Display Results List]

    G --> H{View Individual Attempt?}
    H -->|Yes| I[Retrieve Individual Answers]
    I --> J[Display Detailed Evaluation Report]

    B -->|Dashboard| K[Retrieve Database Statistics]
    K --> L[Count Quizzes]
    L --> M[Count Attempts]
    M --> N[Calculate Average Percentage]
    N --> O[Calculate Highest and Lowest Percentages]
    O --> P[Generate Quiz-Level Statistics]
    P --> Q[Display Analytics Dashboard]

    H -->|No| R([End])
    J --> R
    Q --> R
```

## 6. Evaluation Rules

| Rule ID | Description |
|---|---|
| EV-001 | Each correct answer receives one mark |
| EV-002 | Each incorrect answer receives zero marks |
| EV-003 | MCQ evaluation uses exact option matching |
| EV-004 | Theoretical evaluation uses keyword matching |
| EV-005 | Minimum keyword matching threshold is 60% |
| EV-006 | Negative marking is not implemented |
| EV-007 | Partial marking is not implemented |
| EV-008 | Results are displayed after successful storage |

## 7. Validation Rules

| Validation ID | Validation Requirement |
|---|---|
| VAL-001 | Quiz title must not be blank |
| VAL-002 | At least one question is required |
| VAL-003 | The application processes up to five question slots |
| VAL-004 | MCQ options must be distinct |
| VAL-005 | A valid correct option is required |
| VAL-006 | Theoretical questions require an expected answer |
| VAL-007 | Theoretical questions require keywords |
| VAL-008 | Student name must not be blank |
| VAL-009 | All questions must be answered |
| VAL-010 | Invalid resource identifiers must be rejected |

## 8. Flowchart Symbols

| Symbol | Meaning |
|---|---|
| Rounded Terminal | Start or End |
| Rectangle | Processing Activity |
| Diamond | Decision or Condition |
| Cylinder | Database Operation |
| Arrow | Direction of Execution |

## 9. Technical Notes

- These diagrams represent logical application workflows.
- Retry paths represent user-initiated corrections.
- Database failure scenarios are not exhaustively illustrated.
- Quiz creation, dashboard, results history and detailed reports require shared teacher credentials. Students can submit without an account. POST requests require a CSRF token. Individual role-based permissions are not implemented.
- Theoretical evaluation is keyword-based, not semantic AI.
- The legacy sample quiz is excluded from these workflows.
- Validation identifiers are local to this document.

## 10. References

- [Business Requirements Document](../BRD.md)
- [Product Requirements Document](../PRD.md)
- [Technical Requirements Document](../TRD.md)
- [System Architecture Diagram](system-architecture.md)
- [Entity Relationship Diagram](erd.md)
- [Use Case Diagram](use-case.md)