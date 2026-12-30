# lessyouknow — Entity Relationship Diagram (ERD)

## Database Overview

- Database Engine: SQLite
- Database File: quiz.db
- Total Tables: 4 application tables
- Total Columns: 30
- Primary Keys: 4
- Foreign Keys: 4 declared

## Entity Relationship Diagram

```mermaid
erDiagram

    quizzes ||--|{ questions : contains
    quizzes ||--o{ attempts : receives
    attempts ||--|{ attempt_answers : contains
    questions ||--o{ attempt_answers : receives

    quizzes {
        INTEGER id PK
        TEXT title
        TEXT question
        TEXT option_a
        TEXT option_b
        TEXT option_c
        TEXT option_d
        TEXT correct_answer
    }

    questions {
        INTEGER id PK
        INTEGER quiz_id FK
        TEXT question
        TEXT option_a
        TEXT option_b
        TEXT option_c
        TEXT option_d
        TEXT correct_answer
        TEXT question_type
        TEXT expected_answer
        TEXT keywords
    }

    attempts {
        INTEGER id PK
        INTEGER quiz_id FK
        TEXT student_name
        TEXT selected_answer
        INTEGER score
        TEXT submitted_at
    }

    attempt_answers {
        INTEGER id PK
        INTEGER attempt_id FK
        INTEGER question_id FK
        TEXT selected_answer
        INTEGER is_correct
    }
```

## Entity Descriptions

| Entity | Purpose |
|---|---|
| quizzes | Stores quiz information and legacy question fields |
| questions | Stores individual MCQ and theoretical questions |
| attempts | Stores participant submissions and scores |
| attempt_answers | Stores individual answers and evaluation outcomes |

## Database Relationships

| Parent | Child | Relationship |
|---|---|---|
| quizzes | questions | One-to-Many |
| quizzes | attempts | One-to-Many |
| attempts | attempt_answers | One-to-Many |
| questions | attempt_answers | One-to-Many |

## Key Definitions

- PK — Primary Key
- FK — Foreign Key

## Technical Notes

The diagram represents the intended application relationships.

Foreign keys are declared in the database schema.
However, foreign key enforcement is not explicitly
enabled by the current application.

The quizzes table retains legacy question fields
for backward compatibility.

## Reference

[Technical Requirements Document](../TRD.md)