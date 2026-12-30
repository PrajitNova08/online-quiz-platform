# lessyouknow — System Architecture Diagram

```mermaid
flowchart TD

    A[Teacher] --> C[Web Browser]
    B[Student] --> C

    C -->|HTTPS| D

    subgraph Render Cloud Hosting
        D[Gunicorn Server] --> E[Flask Application]

        E --> F[Request Validation]
        F --> G[Quiz Management]
        F --> H[Assessment Submission]
        F --> I[Results and Analytics]

        H --> J[MCQ Evaluation]
        H --> K[Keyword Evaluation]

        J --> L[Score Calculation]
        K --> L

        G --> M[(SQLite Database)]
        L --> M
        I --> M

        E --> N[Jinja2 Templates]
    end

    N -->|HTML Response| C
```

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Template Engine | Jinja2 |
| Database | SQLite |
| Application Server | Gunicorn |
| Cloud Hosting | Render |
| Version Control | GitHub |
| Continuous Integration | GitHub Actions |

Teacher and Student represent usage roles, not
authenticated access permissions.