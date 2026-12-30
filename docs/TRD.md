# Technical Requirements Document (TRD)

# lessyouknow — Online Quiz Platform

**find out how much.**

---

## 1. Document Control

| Attribute | Details |
|---|---|
| Document Title | Technical Requirements Document |
| Document ID | EVALORA-TRD-001 |
| Project Name | lessyouknow |
| Project Category | Online Assessment Platform |
| Document Version | 1.1 |
| Document Status | Draft – Pending Review |
| Author | Prajit D. Sukumar |
| Created Date | 23 December 2026 |
| Project Duration | 1 Week |
| Development Methodology | Agile-inspired Iterative Development |
| Engineering Practices | DevOps Practices |
| Documentation Format | Markdown |
| Version Control | Git |
| Repository Hosting | GitHub |
| Deployment Platform | Render |
| Application Baseline | aac7493 |
| Parent Business Document | EVALORA-BRD-001 |
| Parent Product Document | EVALORA-PRD-001 |

---

### 1.1 Version History

| Version | Date | Author | Description | Status |
|---|---|---|---|---|
| 1.0 | 23 December 2026 | Prajit D. Sukumar | Initial technical documentation based on implementation review | Draft |
| 1.1 | 24 December 2026 | Prajit D. Sukumar | Security, deployment, validation and storage limitations | Pending review |

---

### 1.2 Document Purpose

The Technical Requirements Document (TRD) defines the
technical architecture, implementation details, technology
stack, database design, application behaviour, infrastructure
requirements, testing strategy and deployment configuration
of lessyouknow.

This document has been prepared retrospectively using the
existing application source code, database structure,
automated test results, Git commit history and deployment
information.

The document aims to:

- Establish a technical reference for the application.
- Document frontend and backend implementation.
- Define database structures and relationships.
- Explain automated assessment and scoring algorithms.
- Document application security and validation mechanisms.
- Describe testing and deployment procedures.
- Identify technical limitations and improvement opportunities.
- Maintain traceability with business and product requirements.
- Support future maintenance and development.

Implemented functionality, unverified capabilities and
proposed enhancements are documented separately to prevent
unverified capabilities from being represented as completed
features.

---

### 1.3 Intended Audience

| ID | Audience | Purpose |
|---|---|---|
| AUD-001 | Software Developers | Understand application implementation and maintain source code |
| AUD-002 | Technical Architects | Review system architecture and technical decisions |
| AUD-003 | Frontend Developers | Understand interface structure, styling and interactions |
| AUD-004 | Backend Developers | Understand application routes, business logic and data processing |
| AUD-005 | Database Administrators | Review database schema, relationships and integrity requirements |
| AUD-006 | Quality Assurance Engineers | Understand testing architecture and validation requirements |
| AUD-007 | DevOps Engineers | Review continuous integration and deployment configuration |
| AUD-008 | Security Reviewers | Identify security controls and technical vulnerabilities |
| AUD-009 | Project Managers | Monitor technical scope, dependencies and limitations |
| AUD-010 | Internship Mentors | Evaluate technical implementation and development practices |

The audiences listed above represent intended readership
and do not imply that dedicated personnel have been
assigned to each role.

---

### 1.4 Reference Documents

| Reference ID | Document | Location | Status |
|---|---|---|---|
| REF-001 | Business Requirements Document | [BRD.md](BRD.md) | Draft Prepared |
| REF-002 | Product Requirements Document | [PRD.md](PRD.md) | Draft Prepared |
| REF-003 | Initial Requirements | [requirements.md](requirements.md) | Available |
| REF-004 | Architecture Documentation | [architecture.md](architecture.md) | Available |
| REF-005 | Testing Documentation | [testing.md](testing.md) | Available |
| REF-006 | Deployment Documentation | [deployment.md](deployment.md) | Update Required |
| REF-007 | User Guide | [user-guide.md](user-guide.md) | Available |
| REF-008 | Project Overview | [README.md](../README.md) | Available |
| REF-009 | Change History | [CHANGELOG.md](../CHANGELOG.md) | Available |
| REF-010 | Dependency Configuration | [requirements.txt](../requirements.txt) | Available |
| REF-011 | Continuous Integration Workflow | [ci.yml](../.github/workflows/ci.yml) | Available |
| REF-012 | Backend Source Code | [project.py](../app/project.py) | Available |
| REF-013 | Automated Test Suite | [test_app.py](../app/tests/test_app.py) | Available |
| REF-014 | Requirements Traceability Matrix | RTM.md | Draft Prepared |
| REF-015 | Detailed Test Cases | test-cases.md | Draft Prepared |
| REF-016 | Performance Testing Report | performance-testing.md | Draft Prepared |

Where existing documentation differs from the verified
implementation, the discrepancy shall be recorded and
reviewed before documentation approval.

---

### 1.5 Technical Requirement Status Classification

The following classifications are used throughout this
document to distinguish implemented functionality from
proposed and unverified technical capabilities.

| Status ID | Classification | Definition |
|---|---|---|
| TS-001 | Implemented | Functionality exists in the current source code |
| TS-002 | Implemented and Tested | Functionality exists and has supporting successful test evidence |
| TS-003 | Partially Implemented | Some technical requirements are satisfied while others remain incomplete |
| TS-004 | Pending Validation | Additional testing or verification is required |
| TS-005 | Planned | Proposed for future development but not currently implemented |
| TS-006 | Technical Limitation | Identified restriction within the current implementation |
| TS-007 | Out of Scope | Excluded from the current project scope |

---

### 1.6 Technical Documentation Methodology

This document follows a source-code-based documentation
approach supported by the following verification activities.

| ID | Verification Activity | Status |
|---|---|---|
| VA-001 | Repository Structure Inspection | Completed |
| VA-002 | Development Environment Inspection | Completed |
| VA-003 | Dependency Inspection | Completed |
| VA-004 | Application Initialization Review | Completed |
| VA-005 | Backend Source Code Review | Completed |
| VA-006 | Database Schema Inspection | Completed |
| VA-007 | Local Database Integrity Check | Passed |
| VA-008 | Local Foreign Key Violation Check | Passed |
| VA-009 | Frontend Source Code Review | Completed |
| VA-010 | Automated Test Suite Review | Completed |
| VA-011 | Local Automated Test Execution | 22 Tests Passed |
| VA-012 | Continuous Integration Configuration Review | Completed |
| VA-013 | Deployment Documentation Review | Completed – Update Required |
| VA-014 | Git Commit History Review | Completed |
| VA-015 | Concurrent User Load Testing | Completed (Local) |
| VA-016 | Hosted persistence | Records disappeared; durability not established |
| VA-017 | Comprehensive Security Testing | Pending |
| VA-018 | Browser compatibility | Selected workflows tested; Chrome desktop unresolved |

Completion of a source code review does not establish
production readiness or guarantee the absence of defects.

---

## Table of Contents

1. Document Control
2. Technical Overview
3. System Architecture
4. Technology Stack
5. Development Environment
6. Project Directory Structure
7. Frontend Architecture
8. Backend Architecture
9. Database Architecture
10. Database Schema and Data Dictionary
11. Application Routes and HTTP Methods
12. Request and Response Lifecycle
13. Automated Evaluation Algorithm
14. Scoring and Analytics Logic
15. Data Validation and Integrity
16. Error and Exception Handling
17. Security Architecture
18. Performance and Scalability
19. Concurrent User Management
20. Hosting and Deployment Architecture
21. Continuous Integration and Continuous Deployment (CI/CD)
22. Version Control Strategy
23. Testing Architecture
24. Monitoring and Logging
25. Backup and Recovery
26. Technical Limitations
27. Future Technical Enhancements
28. Technical Requirements Traceability
29. Review and Approval

---

## 2. Technical Overview

### 2.1 System Introduction

lessyouknow is a web-based online assessment platform designed
to simplify quiz creation, assessment participation,
automated answer evaluation, result generation and
performance analysis.

The application is implemented using Python and Flask,
with SQLite as the relational database management system.

The frontend uses HTML5, CSS3, JavaScript and Jinja2
templates to deliver a server-rendered user interface.

The application supports multiple-choice questions and
theoretical questions through deterministic rule-based
evaluation algorithms.

The system is deployed on Render using Gunicorn as its
WSGI application server.

---

### 2.2 Technical Objectives

| Objective ID | Technical Objective | Status |
|---|---|---|
| TO-001 | Develop a browser-accessible assessment platform | Implemented |
| TO-002 | Support dynamic quiz creation | Implemented and Tested |
| TO-003 | Support multiple-choice assessments | Implemented and Tested |
| TO-004 | Support theoretical assessments | Implemented and Tested |
| TO-005 | Support mixed-question assessments | Implemented |
| TO-006 | Automate answer evaluation | Implemented and Tested |
| TO-007 | Calculate and display assessment scores | Implemented and Tested |
| TO-008 | Store assessment responses in a relational database | Implemented and Tested |
| TO-009 | Generate individual assessment reports | Implemented |
| TO-010 | Provide a performance analytics dashboard | Implemented |
| TO-011 | Implement server-side input validation | Implemented and Tested |
| TO-012 | Implement application error handling | Partially Implemented |
| TO-013 | Support light and dark interface themes | Implemented |
| TO-014 | Maintain source code using version control | Implemented |
| TO-015 | Configure automated continuous integration | Implemented |
| TO-016 | Deploy the application to a cloud hosting platform | Implemented |
| TO-017 | Validate simultaneous submissions | Validated locally up to 50 before security changes |
| TO-018 | Ensure durable hosted data storage | Planned |
| TO-019 | Implement authentication and role-based authorization | Partially Implemented |
| TO-020 | Establish backup and disaster recovery mechanisms | Planned |

---

### 2.3 System Classification

| Attribute | Description |
|---|---|
| Application Name | lessyouknow |
| Application Type | Web Application |
| Application Domain | Educational Technology |
| Product Category | Online Assessment System |
| Architecture Style | Monolithic Web Application |
| Rendering Approach | Server-Side Rendering |
| Communication Protocol | HTTP / HTTPS |
| Backend Language | Python |
| Backend Framework | Flask |
| Template Engine | Jinja2 |
| Database Type | Relational Database |
| Database Engine | SQLite |
| Evaluation Approach | Deterministic Rule-Based Evaluation |
| Deployment Model | Cloud-Hosted Web Application |
| Hosting Provider | Render |
| Application Server | Gunicorn |
| Version Control System | Git |
| Repository Platform | GitHub |
| Continuous Integration | GitHub Actions |
| Testing Framework | Python unittest |
| Current Maturity | Functional Prototype |

---

### 2.4 Core System Capabilities

| Capability ID | Capability | Technical Implementation |
|---|---|---|
| CAP-001 | Quiz Creation | Flask routes and HTML forms |
| CAP-002 | Multiple-Choice Questions | Four-option question structure |
| CAP-003 | Theoretical Questions | Text-based answer input |
| CAP-004 | Mixed Assessments | Question-type-based processing |
| CAP-005 | Quiz Library | SQLite retrieval and aggregation |
| CAP-006 | Quiz Participation | Dynamic form rendering |
| CAP-007 | MCQ Evaluation | Exact answer comparison |
| CAP-008 | Theoretical Evaluation | Regular expression keyword matching |
| CAP-009 | Score Calculation | Integer-based scoring |
| CAP-010 | Immediate Results | Server-rendered result templates |
| CAP-011 | Response Recording | SQLite insert operations |
| CAP-012 | Detailed Reports | Relational database joins |
| CAP-013 | Results Management | SQL retrieval and formatting |
| CAP-014 | Teacher Dashboard | SQL aggregate functions |
| CAP-015 | Performance Analytics | Percentage-based statistical calculations |
| CAP-016 | Theme Management | JavaScript and browser localStorage |
| CAP-017 | Input Validation | Client-side and server-side validation |
| CAP-018 | Cloud Accessibility | Render hosting and Gunicorn |

---

### 2.5 Technical Boundaries

The current implementation operates within the following
technical boundaries.

| Boundary ID | Technical Parameter | Current Implementation |
|---|---|---|
| TB-001 | Minimum Questions per Quiz | 1 |
| TB-002 | Maximum Processed Questions per Quiz | 5 |
| TB-003 | Options per MCQ | 4 |
| TB-004 | Correct Options per MCQ | 1 |
| TB-005 | Marks per Correct Answer | 1 |
| TB-006 | Marks per Incorrect Answer | 0 |
| TB-007 | Negative Marking | Not Supported |
| TB-008 | Partial Marking | Not Supported |
| TB-009 | Theoretical Answer Threshold | 60% Keyword Match |
| TB-010 | Maximum Request Size | 1 MiB |
| TB-011 | Database Storage | SQLite File |
| TB-012 | User Authentication | Partially Implemented |
| TB-013 | Role-Based Authorization | Partially Implemented |
| TB-014 | Concurrent submissions | 50 locally; maximum unknown |
| TB-015 | Hosted Data Persistence | Not Guaranteed |
| TB-016 | Semantic Answer Evaluation | Not Implemented |
| TB-017 | Automated Database Backup | Not Implemented |
| TB-018 | Server-Side Duplicate Submission Prevention | Not Implemented |

---

### 2.6 Technical Scope Statement

The current implementation demonstrates the feasibility
of developing an automated online assessment platform
using freely available development tools and technologies.

The application is intended for prototype demonstration,
functional evaluation and educational purposes.

Production deployment would require additional security
controls, persistent database infrastructure, performance
validation, monitoring and recovery mechanisms.

The theoretical evaluation mechanism uses predefined
keyword matching and does not perform artificial
intelligence-based semantic understanding.

---

## 3. System Architecture

### 3.1 Architectural Overview

lessyouknow follows a monolithic, client-server web application
architecture with server-side rendering.

The application is logically divided into three layers:

1. Presentation Layer
2. Application and Business Logic Layer
3. Data Access and Storage Layer

These layers represent logical responsibilities rather
than independently deployed services.

The Flask application manages HTTP requests, input
validation, assessment processing, database operations
and HTML response generation.

---

### 3.2 Architectural Characteristics

| Architecture ID | Characteristic | Implementation |
|---|---|---|
| ARC-001 | Architectural Style | Monolithic |
| ARC-002 | Communication Model | Client-Server |
| ARC-003 | Logical Architecture | Three-Layer Architecture |
| ARC-004 | Rendering Model | Server-Side Rendering |
| ARC-005 | Request Processing | Synchronous |
| ARC-006 | Communication Protocol | HTTP / HTTPS |
| ARC-007 | Data Storage Model | Relational |
| ARC-008 | Database Access | Direct SQL using sqlite3 |
| ARC-009 | User Interface | Browser-Based |
| ARC-010 | Application Gateway | WSGI |
| ARC-011 | Deployment Model | Cloud-Hosted |
| ARC-012 | Application Structure | Single Flask Application |

---

### 3.3 Logical Architecture Layers

#### 3.3.1 Presentation Layer

The presentation layer provides the interface through
which users interact with lessyouknow.

Responsibilities include:

- Rendering application pages.
- Displaying quiz creation forms.
- Collecting assessment responses.
- Displaying assessment results.
- Presenting performance analytics.
- Managing light and dark themes.
- Providing client-side validation and interactions.
- Supporting responsive interface layouts.

| Component | Technology |
|---|---|
| Page Structure | HTML5 |
| Visual Styling | CSS3 |
| Client-Side Interaction | JavaScript |
| Dynamic Template Rendering | Jinja2 |
| Interface Icons | Lucide |
| Typography | Google Fonts |
| Theme Preference Storage | Browser localStorage |

---

#### 3.3.2 Application and Business Logic Layer

The application layer processes incoming requests and
executes the business rules of the assessment platform.

Responsibilities include:

- HTTP request routing.
- Server-side input validation.
- Quiz creation and retrieval.
- Question processing.
- Multiple-choice answer evaluation.
- Theoretical answer evaluation.
- Score calculation.
- Assessment submission processing.
- Report generation.
- Dashboard data processing.
- Error handling.

| Component | Implementation |
|---|---|
| Programming Language | Python |
| Web Framework | Flask |
| Application Initialization | app/__init__.py |
| Routing and Business Logic | app/project.py |
| Pattern Matching | Python re Module |
| Local Application Entry Point | run.py |

---

#### 3.3.3 Data Access and Storage Layer

The data access and storage layer manages the storage,
retrieval and organization of assessment information.

Responsibilities include:

- Database initialization.
- Database connection management.
- Table creation.
- Quiz information storage.
- Question information storage.
- Assessment attempt recording.
- Individual answer recording.
- Relational data retrieval.
- Statistical aggregation.
- Basic schema migration.

| Component | Implementation |
|---|---|
| Database Engine | SQLite |
| Database File | quiz.db |
| Database Interface | Python sqlite3 |
| Query Language | SQL |
| Application Tables | 4 |
| Data Retrieval Format | sqlite3.Row |
| Database Access Location | app/project.py |
| Query Parameterization | Parameterized SQL for user-supplied values |

Database operations and business logic currently reside
within the same Python module. A dedicated data access
module has not been implemented.

---

### 3.4 High-Level System Architecture Diagram

```mermaid
flowchart TD

    A[Teacher / Quiz Creator]
    B[Student / Quiz Participant]

    A --> C[Web Browser]
    B --> C

    subgraph Presentation["Presentation Layer"]
        C --> D[HTML5]
        C --> E[CSS3]
        C --> F[JavaScript]
        F <--> G[Browser Local Storage]
    end

    C <-->|HTTPS Requests and Responses| H

    subgraph Hosting["Render Cloud Hosting"]

        H[Gunicorn WSGI Server]

        subgraph Application["Application Layer"]

            H <--> I[Flask Application]
            I --> J[Request Routing]
            J --> SEC[Teacher and POST token checks as applicable]
            SEC --> K[Input Validation]
            K --> L[Business Logic]

            L --> M[Quiz Management]
            L --> N[Assessment Processing]
            L --> O[Automated Evaluation]
            L --> P[Score Calculation]
            L --> Q[Reports and Analytics]

            I --> R[Jinja2 Template Engine]
            R --> S[Rendered HTML Response]
            S --> H

        end

        subgraph Data["Data Access and Storage Layer"]

            T[Python sqlite3]
            U[(SQLite Database - quiz.db)]

            T <--> U

            U --- V[quizzes]
            U --- W[questions]
            U --- X[attempts]
            U --- Y[attempt_answers]

        end

        M <--> T
        N <--> T
        Q <--> T

    end
```

**Figure 3.1 — lessyouknow High-Level System Architecture**

The diagram represents the logical relationships between
the browser, application components, hosting environment
and database.

Application components represent logical responsibilities
within the existing Flask application rather than
independently deployed services.

The SQLite database resides within the hosting environment.
Durable storage across service restarts and redeployments
is not guaranteed.

---

### 3.5 System Component Architecture

The application consists of the following logical
components, each responsible for specific system operations.

| Component ID | Component | Responsibility | Implementation |
|---|---|---|---|
| CMP-001 | Web Client | User interaction | Web Browser |
| CMP-002 | Application Server | WSGI request handling | Gunicorn |
| CMP-003 | Application Initializer | Flask application initialization | app/__init__.py |
| CMP-004 | Request Router | URL mapping and request processing | Flask Routes |
| CMP-005 | Validation Engine | Input validation and request restrictions | validate_fields() and route-level validation |
| CMP-006 | Quiz Management | Quiz creation and retrieval | create(), quiz_list() |
| CMP-007 | Assessment Engine | Assessment delivery and submission | take_quiz(), submit_created_quiz() |
| CMP-008 | MCQ Evaluation Engine | Correct option comparison | submit_created_quiz() |
| CMP-009 | Theoretical Evaluation Engine | Keyword-based evaluation | grade_theory() |
| CMP-010 | Scoring Engine | Assessment score calculation | submit_created_quiz() |
| CMP-011 | Results Management | Assessment result retrieval | view_results() |
| CMP-012 | Reporting Engine | Individual assessment reporting | attempt_detail() |
| CMP-013 | Analytics Engine | Performance statistics | teacher_dashboard() |
| CMP-014 | Database Initializer | Schema creation and migration | init_db() |
| CMP-015 | Database Connection Manager | Database connectivity | get_connection() |
| CMP-016 | Template Engine | Dynamic HTML generation | Jinja2 |
| CMP-017 | Theme Manager | Interface theme preferences | script.js |
| CMP-018 | Styling Component | Visual presentation | style.css |
| CMP-019 | Error Management | HTTP error responses | Flask error handlers |
| CMP-020 | Data Storage | Assessment data storage | SQLite |

---

### 3.6 Component Interaction Matrix

| Interaction ID | Source Component | Destination Component | Interaction Method |
|---|---|---|---|
| INT-001 | Web Browser | Hosted Application | HTTPS |
| INT-002 | Gunicorn | Flask Application | WSGI |
| INT-003 | Flask Application | Request Router | URL Dispatching |
| INT-004 | Request Router | Validation Logic | Python Function Calls |
| INT-005 | Quiz Management | Database | SQL Queries |
| INT-006 | Assessment Engine | Database | SQL Queries |
| INT-007 | Assessment Engine | Evaluation Logic | Python Processing |
| INT-008 | Evaluation Logic | Scoring Logic | Evaluation Outcomes |
| INT-009 | Scoring Logic | Database | SQL Insert Operations |
| INT-010 | Reporting Engine | Database | SQL Joins |
| INT-011 | Analytics Engine | Database | SQL Aggregation |
| INT-012 | Flask Application | Jinja2 | Template Rendering |
| INT-013 | JavaScript | Browser Storage | localStorage API |
| INT-014 | Hosted Application | Web Browser | HTTP Response over HTTPS |

---

### 3.7 Architectural Design Decisions

| Decision ID | Design Decision | Rationale | Trade-Off |
|---|---|---|---|
| ADR-001 | Monolithic Architecture | Simplifies development and deployment | Limited independent component scaling |
| ADR-002 | Flask Framework | Lightweight web application development | Additional features require explicit implementation |
| ADR-003 | SQLite Database | Minimal configuration and infrastructure cost | Limited concurrent write scalability |
| ADR-004 | Server-Side Rendering | Simplifies dynamic page generation | Most navigation requires server requests |
| ADR-005 | Rule-Based Evaluation | Predictable and reproducible grading | Limited semantic understanding |
| ADR-006 | Direct SQL Queries | Explicit database operations | Increased manual query maintenance |
| ADR-007 | Browser Local Storage | Simple theme preference persistence | Preferences remain browser-specific |
| ADR-008 | Gunicorn WSGI Server | Supports hosted Flask execution | Requires appropriate worker configuration |
| ADR-009 | GitHub Actions | Automated testing integration | Dependent on external CI infrastructure |
| ADR-010 | Render Hosting | Simplifies cloud deployment | Free-tier infrastructure restrictions |

The architectural rationale represents a retrospective
technical assessment of the implementation and does not
constitute formally approved architectural decisions.

---

### 3.8 Architectural Constraints

| Constraint ID | Constraint | Technical Impact |
|---|---|---|
| ARC-CON-001 | Monolithic application structure | Components cannot be deployed independently |
| ARC-CON-002 | Single backend module | Increased maintenance complexity as functionality grows |
| ARC-CON-003 | SQLite file-based storage | Concurrent write operations are serialized |
| ARC-CON-004 | Free-tier hosting | Infrastructure resources are limited |
| ARC-CON-005 | Non-persistent hosted filesystem | Potential data loss during restarts and redeployments |
| ARC-CON-006 | Synchronous request processing | Long-running operations occupy request workers |
| ARC-CON-007 | Shared teacher identity | No individual attribution |
| ARC-CON-008 | Route-level checks | No ownership enforcement |
| ARC-CON-009 | External frontend dependencies | Some visual resources depend on external availability |
| ARC-CON-010 | No dedicated caching layer | Repeated requests may require repeated database queries |
| ARC-CON-011 | No background task processing | Evaluation occurs within the submission request |
| ARC-CON-012 | Unverified concurrent capacity | Maximum supported simultaneous users remains unknown |

---

### 3.9 Architectural Improvement Opportunities

| Improvement ID | Proposed Enhancement | Expected Benefit | Priority |
|---|---|---|---|
| ARC-IMP-001 | Modular Flask Blueprints | Improved maintainability | High |
| ARC-IMP-002 | Dedicated Data Access Layer | Separation of responsibilities | Medium |
| ARC-IMP-003 | PostgreSQL Migration | Improved concurrent write handling | High |
| ARC-IMP-004 | Persistent Database Hosting | Improved data durability | High |
| ARC-IMP-005 | Authentication Architecture | Verified user identity | High |
| ARC-IMP-006 | Role-Based Access Control | Restricted resource access | High |
| ARC-IMP-007 | Database Connection Pooling | Efficient database connection reuse after migration | Medium |
| ARC-IMP-008 | Application Caching | Reduced repeated processing | Medium |
| ARC-IMP-009 | Background Task Processing | Support computationally intensive operations | Low |
| ARC-IMP-010 | Centralized Logging | Improved troubleshooting | Medium |
| ARC-IMP-011 | Performance Monitoring | Improved operational visibility | Medium |
| ARC-IMP-012 | Automated Backup Architecture | Improved disaster recovery | High |

The listed improvements and priorities are proposed
recommendations and have not been formally approved
or implemented.

---

### 3.10 Architectural Summary

lessyouknow uses a lightweight monolithic architecture that
supports the functional requirements of the current
assessment platform prototype.

The architecture combines browser-based interaction,
server-side application processing and relational
database storage within a single deployment environment.

The existing architecture provides a foundation for
future development. However, production readiness
requires further improvements in security, scalability,
data durability, monitoring and operational reliability.

---

## 4. Technology Stack

### 4.1 Technology Stack Overview

lessyouknow is developed using a combination of open-source
technologies and freely available development services.

The technology stack supports frontend development,
backend processing, database management, automated
testing, version control and cloud deployment.

---

### 4.2 Technology Stack Inventory

| Technology ID | Technology | Category | Purpose |
|---|---|---|---|
| TECH-001 | Python | Programming Language | Backend development |
| TECH-002 | Flask | Web Framework | Application routing and processing |
| TECH-003 | Jinja2 | Template Engine | Dynamic HTML generation |
| TECH-004 | Werkzeug | WSGI Utility Library | HTTP request and response handling |
| TECH-005 | SQLite | Database Engine | Relational data storage |
| TECH-006 | sqlite3 | Database Interface | Python database connectivity |
| TECH-007 | HTML5 | Markup Language | Webpage structure |
| TECH-008 | CSS3 | Stylesheet Language | Interface styling |
| TECH-009 | JavaScript | Scripting Language | Client-side interactions |
| TECH-010 | Lucide | Icon Library | Interface iconography |
| TECH-011 | Google Fonts | Typography Service | Interface typography |
| TECH-012 | Gunicorn | WSGI Server | Hosted application execution |
| TECH-013 | Git | Version Control | Source code management |
| TECH-014 | GitHub | Repository Hosting | Remote repository management |
| TECH-015 | GitHub Actions | CI Automation | Automated test execution |
| TECH-016 | Render | Cloud Hosting | Application deployment |
| TECH-017 | unittest | Testing Framework | Automated application testing |
| TECH-018 | Visual Studio Code | Code Editor | Application development |
| TECH-019 | PowerShell | Command-Line Interface | Development operations |
| TECH-020 | pip | Package Manager | Python dependency installation |
| TECH-021 | Markdown | Documentation Language | Technical documentation |
| TECH-022 | Mermaid | Diagramming Language | Architecture visualization |

---

### 4.3 Verified Technology Versions

| Technology | Version | Verification Environment |
|---|---|---|
| Python | 3.11.9 | Local Development |
| Flask | 3.1.3 | Local Development |
| Jinja2 | 3.1.6 | Local Development |
| Werkzeug | 3.1.9 | Local Development |
| SQLite | 3.45.1 | Local Development |
| Git | 2.56.1.windows.2 | Local Development |
| Gunicorn | 27.0.1 | Observed Render Deployment Logs |
| Lucide | 0.468.0 | Frontend Source Configuration |
| Python | 3.11 | GitHub Actions Configuration |
| Flask | 3.1.3 | GitHub Actions Configuration |

The recorded versions represent the observed development
environment, deployment logs and configuration files.

Identical dependency versions across all environments
have not been independently verified.

---

### 4.4 Backend Technologies

#### 4.4.1 Python

Python serves as the primary backend programming language
for lessyouknow.

Its responsibilities include:

- Application initialization.
- HTTP request processing.
- Business logic execution.
- Input validation.
- Automated answer evaluation.
- Database interaction.
- Score calculation.
- Report generation.

#### 4.4.2 Flask

Flask provides the web application framework responsible
for managing application routes, HTTP requests and
responses.

| Feature | Implementation |
|---|---|
| Application Initialization | Flask(__name__) |
| URL Routing | @app.route() |
| Request Processing | request |
| Template Rendering | render_template() |
| Inline Template Rendering | render_template_string() |
| Error Handling | @app.errorhandler() |
| Request Preprocessing | @app.before_request |
| Request Termination | abort() |

#### 4.4.3 Python Standard Libraries

| Library | Purpose |
|---|---|
| sqlite3 | Database connectivity and SQL execution |
| os | Filesystem path management |
| re | Regular expression keyword matching |
| unittest | Automated testing |
| tempfile | Temporary testing environments |
| contextlib | Resource management during testing |
| unittest.mock | Temporary configuration replacement during testing |

---

### 4.5 Frontend Technologies

#### 4.5.1 HTML5

HTML5 defines the structural components of the
application interface.

Responsibilities include:

- Navigation components.
- Quiz creation forms.
- Assessment submission forms.
- Result presentation.
- Dashboard structures.
- Report presentation.

#### 4.5.2 CSS3

CSS3 manages the visual appearance and responsive
behaviour of the application.

| Feature | Implementation |
|---|---|
| Theme Variables | CSS Custom Properties |
| Responsive Layouts | Media Queries |
| Dark Mode | CSS Class-Based Styling |
| Visual Effects | Glassmorphism |
| Animations | CSS Keyframes |
| Motion Accessibility | Reduced Motion Preferences |
| Responsive Breakpoints | 900px and 600px |

#### 4.5.3 JavaScript

JavaScript provides client-side interaction and
interface behaviour.

| Feature | Implementation |
|---|---|
| Theme Switching | DOM Class Manipulation |
| Theme Persistence | localStorage API |
| System Theme Detection | matchMedia API |
| Scroll Animations | IntersectionObserver API |
| Icon Rendering | Lucide Library |
| Form Submission Guard | Submit Event Listener |
| Button Animations | Web Animations API |
| Page Restoration | pageshow Event |

Client-side submission protection reduces accidental
repeated submissions but does not guarantee server-side
duplicate prevention.

#### 4.5.4 Jinja2

Jinja2 provides server-side template rendering and
dynamic content generation.

Responsibilities include:

- Template inheritance.
- Dynamic variable substitution.
- Conditional rendering.
- Iterative content generation.
- Dynamic URL generation.
- Backend data presentation.
- HTML autoescaping for supported templates.

---

### 4.6 Database Technologies

#### 4.6.1 SQLite

SQLite serves as the relational database engine for
lessyouknow. It provides file-based data storage without
requiring a separate database server.

| Attribute | Implementation |
|---|---|
| Database Engine | SQLite |
| Database Filename | quiz.db |
| Database Type | Relational |
| Storage Architecture | File-Based |
| Application Tables | 4 |
| Query Language | SQL |
| Primary Key Strategy | INTEGER PRIMARY KEY AUTOINCREMENT |
| Database Initialization | init_db() |
| Connection Management | get_connection() |
| Row Representation | sqlite3.Row |

#### 4.6.2 Python sqlite3 Module

The sqlite3 module provides the interface between
the Flask application and SQLite database.

Responsibilities include:

- Establishing database connections.
- Executing SQL statements.
- Retrieving database records.
- Executing parameterized queries.
- Managing transaction commits.
- Initializing database tables.
- Performing conditional schema updates.

Foreign key relationships are declared in the schema.
However, explicit foreign key enforcement is not
enabled by the application connection function.

---

### 4.7 Deployment Technologies

#### 4.7.1 Gunicorn

Gunicorn serves as the WSGI application server for
the hosted deployment of lessyouknow.

| Attribute | Implementation |
|---|---|
| Server Name | Gunicorn |
| Server Interface | WSGI |
| Application Module | app |
| Flask Application Object | app |
| Deployment Entry Point | app:app |
| Hosting Environment | Render |
| Dependency Version | Unpinned in requirements.txt |

#### 4.7.2 Render

Render provides the cloud hosting environment for
the deployed application.

| Attribute | Implementation |
|---|---|
| Hosting Provider | Render |
| Service Type | Web Service |
| Deployment Source | GitHub Repository |
| Deployment Branch | main |
| Application Server | Gunicorn |
| Database | SQLite |
| Public Accessibility | HTTPS |
| Persistent Storage | Not Guaranteed |

---

### 4.8 Version Control and DevOps Technologies

#### 4.8.1 Git

Git provides distributed version control for managing
application source code and documentation.

Responsibilities include:

- Source code version management.
- Change tracking.
- Branch management.
- Commit history maintenance.
- Previous version recovery.
- Documentation version control.

#### 4.8.2 GitHub

GitHub provides remote repository hosting and
integration with development services.

| Attribute | Details |
|---|---|
| Repository Name | online-quiz-platform |
| Repository Owner | PrajitNova08 |
| Primary Branch | main |
| Documentation Branch | docs/final-project-closure |
| Version Control | Git |
| CI Integration | GitHub Actions |
| Deployment Integration | Render |

#### 4.8.3 GitHub Actions

GitHub Actions provides continuous integration
through automated test execution.

| Attribute | Configuration |
|---|---|
| Workflow Name | Online Quiz Platform CI |
| Workflow File | .github/workflows/ci.yml |
| Trigger 1 | Push to main |
| Trigger 2 | Pull Request targeting main |
| Execution Environment | ubuntu-latest |
| Python Version | 3.11 |
| Flask Version | 3.1.3 |
| Testing Framework | unittest |
| Repository Permissions | Contents: Read |
| Checkout Action | actions/checkout@v6 |
| Python Setup Action | actions/setup-python@v6 |

The current GitHub Actions workflow performs automated
testing but does not directly execute deployment.

Deployment is managed separately through Render.

---

### 4.9 Dependency Management

Python application dependencies are maintained through
the requirements.txt file located in the repository root.

#### 4.9.1 Direct Dependencies

| Dependency ID | Package | Version Specification | Purpose |
|---|---|---|---|
| PKG-001 | Flask | 3.1.3 | Web Application Framework |
| PKG-002 | gunicorn | Unpinned | WSGI Application Server |

#### 4.9.2 Transitive Dependencies

The following dependencies are installed through Flask
and its associated dependency chain.

| Dependency ID | Package | Purpose |
|---|---|---|
| PKG-003 | Jinja2 | Template Rendering |
| PKG-004 | Werkzeug | WSGI and HTTP Utilities |
| PKG-005 | MarkupSafe | HTML Escaping |
| PKG-006 | itsdangerous | Data Signing Utilities |
| PKG-007 | Click | Command-Line Utilities |
| PKG-008 | Blinker | Signal Handling |

#### 4.9.3 External Frontend Dependencies

| Dependency ID | Resource | Delivery Method |
|---|---|---|
| PKG-009 | Lucide Icons | UNPKG CDN |
| PKG-010 | Inter Font | Google Fonts |
| PKG-011 | Plus Jakarta Sans Font | Google Fonts |

#### 4.9.4 Dependency Management Limitations

- Gunicorn does not have a fixed dependency version.
- Transitive dependencies are not individually pinned.
- No dependency lock file is maintained.
- Automated dependency vulnerability scanning has not
  been verified.
- External frontend resources require network availability.
- The CI workflow installs Flask directly rather than
  installing the complete requirements.txt file.

---

### 4.10 Technology Selection Rationale

| Technology | Selection Rationale | Limitation |
|---|---|---|
| Python | Readability and rapid development | Runtime performance considerations |
| Flask | Lightweight application development | Additional functionality requires implementation |
| SQLite | Minimal setup and infrastructure cost | Concurrent write limitations |
| Jinja2 | Integrated server-side rendering | Server-dependent page generation |
| JavaScript | Native browser interaction | Browser compatibility considerations |
| Git | Reliable version management | Requires disciplined workflow |
| GitHub | Repository hosting and integration | External service dependency |
| GitHub Actions | Automated testing capabilities | Hosted execution restrictions |
| Gunicorn | WSGI application serving | Worker configuration requirements |
| Render | Simplified cloud deployment | Free-tier resource limitations |
| unittest | Built-in Python testing support | Test coverage depends on authored cases |
| Markdown | Version-controlled documentation | Rendering depends on platform support |
| Mermaid | Text-based architecture diagrams | Renderer compatibility requirements |

The selection rationale represents a retrospective
technical assessment rather than formally documented
pre-development decisions.

---

### 4.11 Technology Stack Summary

The selected technology stack supports the development,
testing, deployment and documentation of lessyouknow using
freely available development resources.

The existing stack satisfies the fundamental requirements
of the functional prototype.

Future improvements should address dependency version
consistency, persistent storage, security, performance
monitoring and scalability.

---

## 5. Development Environment

### 5.1 Overview

lessyouknow was developed using a Windows-based local development
environment with Visual Studio Code, Python, Flask, SQLite,
Git and GitHub.

The following configurations were verified through local
terminal commands and source code inspection.

### 5.2 Hardware Configuration

| ID | Component | Verified Configuration |
|---|---|---|
| HW-001 | Processor | Intel Core i3-1005G1 |
| HW-002 | Base Clock Speed | 1.20 GHz |
| HW-003 | Installed RAM | 8 GB |
| HW-004 | System Architecture | 64-bit |

These specifications represent the actual development machine
and do not constitute minimum hardware requirements.

### 5.3 Software Configuration

| ID | Software | Version |
|---|---|---|
| SW-001 | Windows 11 Home Single Language | 10.0.26300 |
| SW-002 | Visual Studio Code | 1.151.1 |
| SW-003 | Windows PowerShell | 5.1.26100.9818 |
| SW-004 | Python | 3.11.9 |
| SW-005 | pip | 24.0 |
| SW-006 | Git | 2.56.1.windows.2 |
| SW-007 | Flask | 3.1.3 |
| SW-008 | Jinja2 | 3.1.6 |
| SW-009 | Werkzeug | 3.1.9 |
| SW-010 | SQLite | 3.45.1 |

### 5.4 Development Workspace

| Property | Configuration |
|---|---|
| Project Name | lessyouknow |
| Repository Name | online-quiz-platform |
| Working Directory | `E:\online-quiz-platform` |
| Code Editor | Visual Studio Code |
| Integrated Terminal | Windows PowerShell |
| Programming Language | Python |
| Version Control | Git |
| Repository Hosting | GitHub |
| Default Branch | main |
| Documentation Branch | docs/final-project-closure |
| Dependency File | requirements.txt |
| Application Entry Point | run.py |
| Database File | quiz.db |

### 5.5 Python Environment

| Property | Configuration |
|---|---|
| Python Version | 3.11.9 |
| Package Manager | pip |
| Package Manager Version | 24.0 |
| Active Python Virtual Environment | No |
| Dependency Isolation | Not currently active |

The verified local Python interpreter operates outside a
standard Python virtual environment.

#### 5.5.1 Identified Limitations

- Potential dependency conflicts between projects.
- Reduced dependency isolation.
- Possible differences between development environments.
- Reduced reproducibility of installed package versions.

#### 5.5.2 Recommended Improvement

A dedicated Python virtual environment should be introduced
in future development iterations to improve dependency
isolation, maintainability and environment reproducibility.

This recommendation has not yet been implemented or verified.

---

### 5.6 Local Development Setup

The following procedure describes how to reproduce the
local development environment on a compatible Windows system.

#### 5.6.1 Prerequisites

| ID | Requirement | Purpose |
|---|---|---|
| PRE-001 | Python 3.11 | Application execution |
| PRE-002 | pip | Dependency installation |
| PRE-003 | Git | Repository management |
| PRE-004 | Visual Studio Code | Source code editing |
| PRE-005 | Web Browser | Application access |
| PRE-006 | Internet Connection | Repository cloning and dependency installation |

#### 5.6.2 Repository Cloning

```powershell
git clone https://github.com/PrajitNova08/online-quiz-platform.git
```

#### 5.6.3 Project Directory Navigation

```powershell
cd online-quiz-platform
```

#### 5.6.4 Opening the Development Workspace

```powershell
code .
```

#### 5.6.5 Dependency Installation

```powershell
python -m pip install -r requirements.txt
```

The dependency file specifies Flask and Gunicorn.
Gunicorn is intended for the Linux-based deployment
environment rather than native Windows execution.

### 5.7 Local Application Execution

#### 5.7.1 Application Startup

```powershell
$env:EVALORA_PASSWORD = [System.Net.NetworkCredential]::new("", (Read-Host "Teacher password" -AsSecureString)).Password
$env:EVALORA_SECRET = python -c "import secrets; print(secrets.token_hex(32))"
python run.py
```

#### 5.7.2 Local Server Configuration

| Property | Configuration |
|---|---|
| Server Type | Flask Development Server |
| Host Address | 127.0.0.1 |
| Port Number | 5000 |
| Protocol | HTTP |
| Debug Mode | Enabled |
| Automatic Reloading | Enabled by default in debug mode |
| Execution Environment | Local Development |
| Entry Point | run.py |

#### 5.7.3 Application Access

Local application URL:

http://127.0.0.1:5000/

#### 5.7.4 Application Termination

The local development server can be terminated using
the following keyboard shortcut:

`Ctrl + C`

#### 5.7.5 Development Server Restrictions

- Intended exclusively for development and debugging.
- Not suitable for production deployment.
- Debug mode must not be exposed publicly.
- Production execution uses Gunicorn instead.

### 5.8 Database Initialization

The SQLite database is initialized automatically during
the application module import process.

| Property | Configuration |
|---|---|
| Database Engine | SQLite |
| Database Filename | quiz.db |
| Database Location | Project Root Directory |
| Initialization Function | init_db() |
| Connection Function | get_connection() |
| Initialization Method | Automatic |
| Application Tables | 4 |
| Manual Database Server | Not Required |

The initialization process creates missing tables,
performs supported schema updates and backfills
legacy quiz records where applicable.

The database file is excluded from Git version control.

---

### 5.9 Local Testing Environment

The application uses Python's built-in unittest framework
and Flask's test client for automated functional testing.

| Property | Configuration |
|---|---|
| Testing Framework | unittest |
| Test Client | Flask Test Client |
| Test Directory | app/tests/ |
| Test File | test_app.py |
| Test Database | Temporary SQLite Database |
| Test Discovery | Automatic |
| Total Automated Tests | 22 |
| Passed Tests | 22 |
| Failed Tests | 0 |
| Execution Time | 1.758 seconds |
| Test Status | Passed |

#### 5.9.1 Test Execution Command

```powershell
python -m unittest discover -s app/tests -v
```

#### 5.9.2 Test Environment Isolation

- Temporary database creation for individual tests.
- Database path replacement during test setup.
- Flask testing mode activation.
- Automatic temporary resource cleanup.
- Restoration of modified testing configurations.

The application initializes its default database during
module import before test database replacement.
Complete database isolation is therefore not guaranteed.

### 5.10 Environment Classification

| ID | Environment | Platform | Purpose |
|---|---|---|---|
| ENV-001 | Development | Windows 11 | Application development |
| ENV-002 | Local Testing | Windows 11 | Automated functional testing |
| ENV-003 | Continuous Integration | GitHub Actions - Ubuntu | Automated test execution |
| ENV-004 | Hosted Deployment | Render | Public prototype demonstration |
| ENV-005 | Staging | Not Configured | Future pre-production validation |
| ENV-006 | Production | Not Established | Future operational deployment |

### 5.11 Development Environment Limitations

| ID | Limitation | Potential Impact |
|---|---|---|
| ENV-L01 | No active virtual environment | Dependency conflicts |
| ENV-L02 | Unpinned Gunicorn version | Deployment inconsistencies |
| ENV-L03 | No dependency lock file | Reduced reproducibility |
| ENV-L04 | Windows and Linux environment differences | Platform compatibility issues |
| ENV-L05 | No dedicated staging environment | Limited deployment validation |
| ENV-L06 | Development server debug mode | Security risk if publicly exposed |
| ENV-L07 | Incomplete test database isolation | Possible unintended database initialization |
| ENV-L08 | Unverified hardware minimums | Unknown minimum system requirements |

### 5.12 Recommended Environment Improvements

| ID | Recommendation | Priority |
|---|---|---|
| ENV-R01 | Introduce Python virtual environment | High |
| ENV-R02 | Pin deployment dependency versions | High |
| ENV-R03 | Introduce dependency locking | Medium |
| ENV-R04 | Establish staging environment | Medium |
| ENV-R05 | Improve test database isolation | High |
| ENV-R06 | Validate cross-platform compatibility | Medium |
| ENV-R07 | Introduce environment-specific configuration | High |
| ENV-R08 | Establish reproducible environment setup | Medium |

The priorities represent proposed technical recommendations
and have not received formal stakeholder approval.

### 5.13 Section Summary

The development environment supports local application
execution, database initialization, automated testing,
version control and technical documentation.

The verified environment successfully executed all
22 reported automated tests.

Further improvements are required in dependency isolation,
environment reproducibility, staging infrastructure and
production readiness.

---


## 6. Project Directory Structure

### 6.1 Overview

lessyouknow follows a modular Flask project directory structure
that separates application logic, presentation templates,
static resources, automated tests, technical documentation
and continuous integration configurations.

### 6.2 Current Project Directory Tree

The following directory structure represents the inspected
repository and the technical documentation currently
under development.

```text
online-quiz-platform/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app/
│   ├── __init__.py
│   ├── project.py
│   ├── security.py
│   │
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── script.js
│   │
│   ├── templates/
│   │   ├── .gitignore
│   │   ├── attempt_detail.html
│   │   ├── base.html
│   │   ├── create.html
│   │   ├── dashboard.html
│   │   ├── index.html
│   │   ├── quiz.html
│   │   ├── quiz_list.html
│   │   ├── result.html
│   │   ├── results.html
│   │   └── take_quiz.html
│   │
│   └── tests/
│       └── test_app.py
│
├── docs/
│   ├── BRD.md
│   ├── PRD.md
│   ├── TRD.md
│   ├── architecture.md
│   ├── deployment.md
│   ├── requirements.md
│   ├── testing.md
│   └── user-guide.md
│
├── .gitignore
├── CHANGELOG.md
├── README.md
├── requirements.txt
├── run.py
└── quiz.db
```

The `quiz.db` file is generated locally and excluded from
version control. The `TRD.md` file is currently under
development. Generated Python cache directories are omitted.

### 6.3 Directory Classification

| ID | Directory | Responsibility |
|---|---|---|
| DIR-001 | `/` | Project root and execution configuration |
| DIR-002 | `.github/` | GitHub-specific configurations |
| DIR-003 | `.github/workflows/` | Continuous integration workflows |
| DIR-004 | `app/` | Flask application implementation |
| DIR-005 | `app/static/` | Frontend static resources |
| DIR-006 | `app/static/css/` | Stylesheets and visual presentation |
| DIR-007 | `app/static/js/` | Client-side scripting |
| DIR-008 | `app/templates/` | HTML and Jinja2 templates |
| DIR-009 | `app/tests/` | Automated application tests |
| DIR-010 | `docs/` | Project and technical documentation |

### 6.4 Root-Level File Responsibilities

| File ID | Filename | Responsibility |
|---|---|---|
| FILE-001 | `.gitignore` | Excludes generated and unnecessary files from version control |
| FILE-002 | `CHANGELOG.md` | Records project changes |
| FILE-003 | `README.md` | Provides project overview and usage information |
| FILE-004 | `requirements.txt` | Defines direct Python package dependencies |
| FILE-005 | `run.py` | Starts the local Flask development server |
| FILE-006 | `quiz.db` | Stores application data locally using SQLite |

### 6.5 Application Package Responsibilities

| File ID | Filename | Responsibility |
|---|---|---|
| FILE-007 | `app/__init__.py` | Creates the Flask application instance and imports application routes |
| FILE-008 | `app/project.py` | Implements routing, validation, database operations, evaluation, scoring and reporting |
| FILE-009 | `app/static/css/style.css` | Defines shared application styling |
| FILE-010 | `app/static/js/script.js` | Implements theme management, animations and client-side submission protection |

---

### 6.6 Frontend Template Responsibilities

| File ID | Filename | Responsibility |
|---|---|---|
| FILE-011 | `base.html` | Provides shared layout, navigation, theme controls and footer |
| FILE-012 | `index.html` | Displays the application landing page |
| FILE-013 | `create.html` | Provides the quiz creation interface |
| FILE-014 | `quiz_list.html` | Displays available quizzes and question counts |
| FILE-015 | `take_quiz.html` | Provides the assessment participation interface |
| FILE-016 | `result.html` | Displays immediate assessment results |
| FILE-017 | `results.html` | Displays recorded assessment attempts |
| FILE-018 | `attempt_detail.html` | Displays detailed question-level assessment reports |
| FILE-019 | `dashboard.html` | Displays assessment statistics and analytics |
| FILE-020 | `quiz.html` | Provides the legacy predefined quiz interface |
| FILE-021 | `app/templates/.gitignore` | Contains additional Git exclusion rules |

### 6.7 Testing and Automation Files

| File ID | File Path | Responsibility |
|---|---|---|
| FILE-022 | `app/tests/test_app.py` | Implements automated functional tests and test fixtures |
| FILE-023 | `.github/workflows/ci.yml` | Configures automated testing through GitHub Actions |

### 6.8 Documentation File Responsibilities

| File ID | Filename | Responsibility |
|---|---|---|
| FILE-024 | `BRD.md` | Defines business objectives, requirements and constraints |
| FILE-025 | `PRD.md` | Defines product requirements and acceptance criteria |
| FILE-026 | `TRD.md` | Defines technical architecture, implementation and limitations |
| FILE-027 | `architecture.md` | Provides existing architectural documentation |
| FILE-028 | `deployment.md` | Provides deployment guidance and verification checklist |
| FILE-029 | `requirements.md` | Defines initial application requirements |
| FILE-030 | `testing.md` | Documents testing procedures |
| FILE-031 | `user-guide.md` | Provides application usage instructions |

### 6.9 File Classification Summary

| Category | File Count |
|---|---:|
| Root-Level Files | 6 |
| Application Python Files | 2 |
| CSS Files | 1 |
| JavaScript Files | 1 |
| HTML Templates | 10 |
| Template-Level Git Configuration | 1 |
| Automated Testing Files | 1 |
| Continuous Integration Files | 1 |
| Documentation Files | 8 |
| **Total Documented Files** | **31** |

The inventory includes 29 previously tracked repository
files, one locally generated SQLite database and one
technical requirements document under development.

Generated cache files are excluded from this inventory.

### 6.10 Version Control Exclusions

The root-level `.gitignore` contains the following
exclusion patterns:

| Pattern | Purpose |
|---|---|
| `__pycache__/` | Excludes generated Python cache directories |
| `*.pyc` | Excludes compiled Python bytecode |
| `quiz.db` | Excludes the local SQLite database |

A secondary `.gitignore` file exists inside the templates
directory with equivalent exclusion patterns.

This duplication is unnecessary under the current directory
structure and may be consolidated during future maintenance.

---

### 6.11 Directory Structure Evaluation

| ID | Evaluation Parameter | Assessment |
|---|---|---|
| DSE-001 | Frontend and backend separation | Implemented |
| DSE-002 | Static resource organization | Implemented |
| DSE-003 | Template organization | Implemented |
| DSE-004 | Testing directory separation | Implemented |
| DSE-005 | Documentation organization | Implemented |
| DSE-006 | CI workflow separation | Implemented |
| DSE-007 | Database file exclusion | Implemented |
| DSE-008 | Backend modularization | Partially Implemented |
| DSE-009 | Configuration separation | Limited |
| DSE-010 | Dedicated database migration directory | Not Implemented |

### 6.12 Identified Structural Limitations

| ID | Limitation | Potential Impact |
|---|---|---|
| DSL-001 | Multiple backend responsibilities within project.py | Increased maintenance complexity |
| DSL-002 | Duplicate Git exclusion files | Unnecessary configuration duplication |
| DSL-003 | Legacy quiz template and routes | Increased maintenance overhead |
| DSL-004 | Database initialization within application module | Increased component coupling |
| DSL-005 | Absence of dedicated configuration module | Limited environment flexibility |
| DSL-006 | Absence of versioned migration directory | Increased schema management complexity |

### 6.13 Recommended Structural Improvements

| ID | Recommendation | Priority |
|---|---|---|
| DSI-001 | Separate application routes into dedicated modules | High |
| DSI-002 | Introduce a dedicated database module | High |
| DSI-003 | Separate evaluation and scoring logic | High |
| DSI-004 | Introduce a configuration module | High |
| DSI-005 | Establish versioned database migrations | Medium |
| DSI-006 | Organize tests by functional category | Medium |
| DSI-007 | Consolidate duplicate Git exclusion files | Low |
| DSI-008 | Review and retire unnecessary legacy components | Low |
| DSI-009 | Separate analytics and reporting services | Medium |
| DSI-010 | Introduce reusable validation utilities | Medium |

These improvements and priorities are proposed for future
development and have not been implemented or formally approved.

### 6.14 Section Summary

The existing directory structure provides logical separation
between frontend resources, backend implementation, automated
testing, documentation and continuous integration workflows.

The current structure is suitable for the functional prototype.

Further backend modularization and configuration separation
are recommended to improve maintainability, testability,
scalability and long-term development efficiency.

---

## 7. Frontend Architecture

### 7.1 Overview

lessyouknow uses a server-side rendered frontend architecture
built using HTML5, CSS, JavaScript and the Jinja2
templating engine.

The frontend provides interfaces for quiz creation,
assessment participation, result visualization,
performance analytics and navigation.

### 7.2 Frontend Architecture Classification

| Property | Implementation |
|---|---|
| Architecture Type | Server-Side Rendering (SSR) |
| Application Type | Multi-Page Application (MPA) |
| Markup Language | HTML5 |
| Styling Technology | CSS |
| Client-Side Scripting | JavaScript |
| Template Engine | Jinja2 |
| Backend Integration | Flask |
| Icon Library | Lucide |
| Primary Font | Inter |
| Additional Font | Plus Jakarta Sans |
| Theme Support | Light and Dark Mode |
| Theme Persistence | Browser Local Storage |
| Responsive Design | CSS Media Queries |
| Form Submission | HTTP POST |
| Navigation | URL-Based Navigation |

### 7.3 Frontend Architecture Objectives

| ID | Objective |
|---|---|
| FAO-001 | Maintain visual consistency across application pages |
| FAO-002 | Provide intuitive application navigation |
| FAO-003 | Support reusable interface components |
| FAO-004 | Minimize duplicate HTML implementation |
| FAO-005 | Support multiple screen sizes |
| FAO-006 | Provide light and dark appearance modes |
| FAO-007 | Improve accessibility and readability |
| FAO-008 | Provide immediate user interaction feedback |
| FAO-009 | Reduce accidental duplicate form submissions |
| FAO-010 | Maintain separation between presentation and business logic |
| FAO-011 | Support dynamic server-rendered content |
| FAO-012 | Minimize unnecessary frontend dependencies |
| FAO-013 | Support maintainable interface development |
| FAO-014 | Respect reduced-motion preferences |
| FAO-015 | Maintain consistent application branding |

These objectives represent frontend design intentions.
Complete accessibility and cross-device compatibility
validation remains pending.

### 7.4 Frontend Technology Responsibilities

| ID | Technology | Responsibility |
|---|---|---|
| FET-001 | HTML5 | Page structure and form elements |
| FET-002 | CSS | Styling, layout and responsive presentation |
| FET-003 | JavaScript | Interactive behavior and browser-side controls |
| FET-004 | Jinja2 | Dynamic content rendering and template inheritance |
| FET-005 | Flask | Template delivery and HTTP request processing |
| FET-006 | Lucide | Interface icons |
| FET-007 | Google Fonts | External typography resources |
| FET-008 | Local Storage | Theme preference persistence |
| FET-009 | Intersection Observer API | Viewport-triggered animations |
| FET-010 | Media Queries | Responsive layouts and user preference detection |

---

### 7.5 Frontend Component Architecture

The frontend is organized into reusable presentation
components and page-specific templates.

| Component ID | Component | Responsibility |
|---|---|---|
| FEC-001 | Base Layout | Provides shared HTML document structure |
| FEC-002 | Navigation Bar | Provides application navigation |
| FEC-003 | Brand Identity | Displays lessyouknow branding |
| FEC-004 | Theme Controller | Manages light and dark appearance |
| FEC-005 | Landing Page | Introduces application functionality |
| FEC-006 | Quiz Builder | Collects quiz creation inputs |
| FEC-007 | Quiz Library | Displays available assessments |
| FEC-008 | Assessment Form | Collects participant responses |
| FEC-009 | Result Display | Presents immediate assessment scores |
| FEC-010 | Results Management | Displays historical assessment attempts |
| FEC-011 | Detailed Report | Presents question-level evaluation |
| FEC-012 | Analytics Dashboard | Displays aggregated assessment statistics |
| FEC-013 | Animation Controller | Manages interface animations |
| FEC-014 | Submission Controller | Reduces accidental duplicate submissions |
| FEC-015 | Footer | Provides shared footer content |

### 7.6 Template Inheritance Architecture

lessyouknow uses Jinja2 template inheritance to maintain
a consistent application layout and reduce duplicated
HTML implementation.

The `base.html` template acts as the parent template
for the primary application interfaces.

#### 7.6.1 Template Inheritance Diagram

```mermaid
flowchart TD
    A[base.html]

    A --> B[index.html]
    A --> C[create.html]
    A --> D[quiz_list.html]
    A --> E[take_quiz.html]
    A --> F[result.html]
    A --> G[results.html]
    A --> H[attempt_detail.html]
    A --> I[dashboard.html]

    J[quiz.html - Standalone Legacy Template]
```

**Figure 7.1 — Jinja2 Template Inheritance Architecture**

The legacy `quiz.html` template operates independently
of the shared base template.

#### 7.6.2 Template Block Definitions

| Block ID | Block Name | Responsibility |
|---|---|---|
| TBL-001 | `title` | Defines page-specific browser titles |
| TBL-002 | `extra_css` | Supports page-specific styling |
| TBL-003 | `content` | Provides page-specific HTML content |
| TBL-004 | `extra_js` | Supports page-specific JavaScript |

#### 7.6.3 Template Inheritance Benefits

- Centralized layout management.
- Reduced HTML duplication.
- Consistent navigation across application pages.
- Shared styling and scripting resources.
- Simplified interface maintenance.
- Improved reusability of presentation components.
- Consistent theme integration.

---

### 7.7 Base Template Architecture

The `base.html` template establishes the shared document
structure and common interface elements across the primary
application pages.

#### 7.7.1 Document Configuration

| ID | Property | Implementation |
|---|---|---|
| BTC-001 | Document Type | HTML5 |
| BTC-002 | Document Language | English (`en`) |
| BTC-003 | Character Encoding | UTF-8 |
| BTC-004 | Viewport Configuration | Responsive viewport |
| BTC-005 | Page Title | Dynamic Jinja2 title block |
| BTC-006 | Meta Description | Application description |
| BTC-007 | Theme Color | `#6C5CE7` |
| BTC-008 | Stylesheet | `static/css/style.css` |
| BTC-009 | JavaScript | `static/js/script.js` |
| BTC-010 | Icon Library | Lucide 0.468.0 |

#### 7.7.2 Shared Layout Components

| ID | Component | Implementation |
|---|---|---|
| SLC-001 | Document Head | Metadata and external resources |
| SLC-002 | Application Logo | lessyouknow brand identity |
| SLC-003 | Navigation Bar | Shared navigation links |
| SLC-004 | Active Page Indicator | Flask request endpoint comparison |
| SLC-005 | Theme Toggle | Light and dark mode control |
| SLC-006 | Create Quiz Button | Direct access to quiz creation |
| SLC-007 | Main Content | Dynamic Jinja2 content block |
| SLC-008 | Footer | Application copyright information |
| SLC-009 | Shared Scripts | Deferred JavaScript resources |

### 7.8 Navigation Architecture

lessyouknow implements URL-based navigation using Flask
routing and Jinja2 URL generation.

#### 7.8.1 Primary Navigation Mapping

| Navigation ID | Navigation Label | Flask Endpoint | URL |
|---|---|---|---|
| NAV-001 | Home | `home` | `/` |
| NAV-002 | Quizzes | `quiz_list` | `/quizzes` |
| NAV-003 | Dashboard | `teacher_dashboard` | `/dashboard` |
| NAV-004 | Results | `view_results` | `/results` |
| NAV-005 | Create Quiz | `create` | `/create` |

#### 7.8.2 Navigation Behavior

- Generates navigation URLs using Flask's `url_for()` function.
- Identifies the current page using `request.endpoint`.
- Applies active navigation styling where configured.
- Provides shared navigation through template inheritance.
- Provides direct access to quiz creation.
- Supports responsive navigation styling.

#### 7.8.3 Navigation Limitations

Navigation visibility is not restricted by authenticated
user roles.

Teacher links may be visible, but the server checks credentials before serving protected pages. Individual role-based navigation remains planned.

---

### 7.9 CSS Architecture

lessyouknow uses a shared CSS stylesheet to maintain visual
consistency across application pages.

The primary stylesheet is located at:

`app/static/css/style.css`

#### 7.9.1 Styling Architecture

| ID | Styling Component | Responsibility |
|---|---|---|
| CSS-001 | Root Variables | Centralized design properties |
| CSS-002 | Typography | Font families and text presentation |
| CSS-003 | Color System | Application color consistency |
| CSS-004 | Layout Styling | Page structure and alignment |
| CSS-005 | Navigation Styling | Navigation presentation |
| CSS-006 | Button Styling | Interactive action elements |
| CSS-007 | Form Styling | User input presentation |
| CSS-008 | Card Styling | Visual grouping of information |
| CSS-009 | Animation Styling | Interface transitions and animations |
| CSS-010 | Dark Mode Styling | Alternative appearance |
| CSS-011 | Media Queries | Responsive interface adaptation |
| CSS-012 | Reduced Motion Styling | Motion preference accommodation |

#### 7.9.2 Typography Configuration

| Property | Implementation |
|---|---|
| Font Provider | Google Fonts |
| Font Family 1 | Inter |
| Inter Font Weights | 400, 500, 600, 700 |
| Font Family 2 | Plus Jakarta Sans |
| Plus Jakarta Sans Font Weights | 400, 500, 600, 700, 800 |
| Font Display Strategy | swap |

#### 7.9.3 CSS Custom Properties

CSS custom properties are defined using the `:root`
selector to support centralized styling.

The dark appearance is implemented through the
`dark-mode` class applied to the document body.

This approach supports:

- Centralized visual configuration.
- Consistent theme management.
- Reduced styling duplication.
- Simplified visual maintenance.
- Reusable design properties.

### 7.10 Responsive Design Architecture

lessyouknow incorporates CSS media queries to adapt
interface presentation across different viewport sizes.

#### 7.10.1 Responsive Breakpoints

| ID | Breakpoint | Intended Purpose |
|---|---|---|
| RWD-001 | Above 900px | Wider desktop layouts |
| RWD-002 | 900px and below | Intermediate and tablet layouts |
| RWD-003 | 600px and below | Smaller mobile layouts |

#### 7.10.2 Responsive Design Objectives

- Maintain readable text across screen sizes.
- Reduce unnecessary horizontal scrolling.
- Preserve navigation accessibility.
- Maintain usable form controls.
- Adapt content containers to available space.
- Preserve visual hierarchy.
- Support touch-based interaction.
- Maintain assessment interface usability.

#### 7.10.3 Responsive Validation Status

| Device Category | Validation Status |
|---|---|
| Desktop | Comprehensive validation pending |
| Laptop | Comprehensive validation pending |
| Tablet | Pending Validation |
| Mobile Phone | Pending Validation |
| Large Display | Pending Validation |
| Landscape Orientation | Pending Validation |
| Portrait Orientation | Pending Validation |

Responsive styling has been identified through source
code inspection. Complete physical device testing and
cross-browser compatibility verification remain pending.

---

### 7.11 JavaScript Architecture

lessyouknow uses native JavaScript to implement client-side
interactivity without a dedicated JavaScript framework.

The primary JavaScript file is located at:

`app/static/js/script.js`

#### 7.11.1 JavaScript Configuration

| Property | Implementation |
|---|---|
| Programming Language | JavaScript |
| Execution Mode | Strict Mode |
| Script Loading | Deferred |
| Initialization Event | DOMContentLoaded |
| External Icon Library | Lucide |
| Browser Storage | localStorage |
| Animation Detection | Intersection Observer API |
| Preference Detection | matchMedia |
| Event Handling | DOM Event Listeners |

#### 7.11.2 JavaScript Functional Components

| ID | Component | Responsibility |
|---|---|---|
| JS-001 | Application Initialization | Initializes client-side functionality |
| JS-002 | Theme Initialization | Determines initial appearance |
| JS-003 | Theme Switching | Changes between light and dark modes |
| JS-004 | Preference Storage | Saves selected appearance |
| JS-005 | System Preference Detection | Detects operating system appearance |
| JS-006 | Icon Initialization | Renders interface icons |
| JS-007 | Animation Controller | Manages viewport-triggered animations |
| JS-008 | Button Interaction | Provides animated interaction feedback |
| JS-009 | Submission Protection | Reduces repeated form submissions |
| JS-010 | Submission State Recovery | Restores form submission availability |
| JS-011 | Reduced Motion Detection | Respects user motion preferences |
| JS-012 | Accessibility State Management | Updates relevant ARIA attributes |

### 7.12 Theme Management Architecture

lessyouknow provides light and dark appearance modes with
browser-based preference persistence.

#### 7.12.1 Theme Configuration

| Property | Implementation |
|---|---|
| Supported Themes | Light and Dark |
| Storage Mechanism | Browser localStorage |
| Storage Key | `lessyouknow-theme` (legacy `evalora-theme` read fallback) |
| Theme Class | `dark-mode` |
| Target Element | Document Body |
| System Preference | prefers-color-scheme |
| Switching Mechanism | Theme Toggle Button |
| Icon Rendering | Lucide |
| Storage Exception Handling | Try/Catch |

#### 7.12.2 Theme Initialization Logic

1. Initialize the theme management functionality.
2. Attempt to retrieve the stored theme preference.
3. Apply the stored preference when available.
4. Otherwise, detect the system appearance preference.
5. Apply the appropriate theme class.
6. Update the theme toggle icon.
7. Update accessibility attributes.
8. Register theme interaction event listeners.

#### 7.12.3 Theme Preference Priority

| Priority | Preference Source |
|---|---|
| 1 | Explicit user-selected theme |
| 2 | Previously stored browser preference |
| 3 | Operating system appearance preference |
| 4 | Default light appearance when dark mode is not selected |

#### 7.12.4 Theme Accessibility

The theme controller updates the following interface
attributes to communicate its current state:

- `aria-label`
- `aria-pressed`
- `title`

Fallback icon representation is supported when the
external icon library is unavailable.

#### 7.12.5 Theme Management Limitations

- Preferences are specific to the browser storage context.
- Clearing browser storage removes saved preferences.
- Browser storage restrictions may prevent persistence.
- Theme preferences are not synchronized across devices.
- Account-based theme synchronization is not implemented.

---

### 7.13 Animation Architecture

lessyouknow uses CSS animations and native JavaScript APIs
to provide visual feedback and interface transitions.

#### 7.13.1 Animation Configuration

| ID | Property | Implementation |
|---|---|---|
| ANI-001 | Animation Detection | Intersection Observer API |
| ANI-002 | Observation Threshold | 0.1 (10%) |
| ANI-003 | Target Selector | `[data-animate]` |
| ANI-004 | Entry Animation | fade-up |
| ANI-005 | CSS Keyframe | fadeUp |
| ANI-006 | Additional Keyframe | float |
| ANI-007 | Button Selector | `.btn` |
| ANI-008 | Button Animation Duration | 200 milliseconds |
| ANI-009 | Button Animation Easing | ease-out |
| ANI-010 | Motion Preference | prefers-reduced-motion |

#### 7.13.2 Animation Execution Logic

1. Detect the user's reduced-motion preference.
2. Identify eligible interface elements.
3. Initialize the Intersection Observer.
4. Monitor element visibility within the viewport.
5. Trigger the configured animation.
6. Stop observing elements after animation activation.

#### 7.13.3 Reduced Motion Support

The application checks the browser's reduced-motion
preference before initializing supported animations.

This reduces unnecessary motion for users who prefer
limited visual transitions.

Complete accessibility compliance remains unverified.

### 7.14 Form Submission Architecture

lessyouknow uses standard HTML forms and HTTP POST requests
to transmit assessment and quiz creation data.

#### 7.14.1 Form Configuration

| Form ID | Interface | Method | Destination |
|---|---|---|---|
| FORM-001 | Quiz Creation | POST | `/create` |
| FORM-002 | Assessment Submission | POST | `/submit-created/<int:quiz_id>` |
| FORM-003 | Legacy Quiz Submission | POST | `/submit` |

#### 7.14.2 Client-Side Submission Protection

| ID | Property | Implementation |
|---|---|---|
| SUB-001 | Target Forms | HTTP POST forms |
| SUB-002 | Submission Detection | Submit event listener |
| SUB-003 | Submission State | `dataset.submitting` |
| SUB-004 | Duplicate Prevention | Prevent repeated submission events |
| SUB-005 | Processing Indicator | `aria-busy` |
| SUB-006 | Button Accessibility State | `aria-disabled` |
| SUB-007 | Automatic Reset Duration | 10,000 milliseconds |
| SUB-008 | Page Restoration Event | `pageshow` |

#### 7.14.3 Submission Protection Workflow

1. Detect a form submission event.
2. Check whether submission is already in progress.
3. Prevent repeated submission when the guard is active.
4. Mark the form as being submitted.
5. Update visual and accessibility states.
6. Allow the original request to proceed.
7. Restore the submission state after the configured
   timeout or page restoration event.

#### 7.14.4 Submission Protection Limitations

- Protection depends on JavaScript execution.
- The submission guard operates only within the browser.
- The automatic reset occurs after ten seconds.
- Server-side submission idempotency is not implemented.
- Duplicate database records cannot be fully prevented
  through client-side protection alone.

Server-side duplicate submission protection is recommended
for future implementation.

---

### 7.15 Frontend Resource Management

lessyouknow uses locally hosted static resources and
externally hosted frontend dependencies.

#### 7.15.1 Resource Inventory

| Resource ID | Resource | Source | Purpose |
|---|---|---|---|
| RES-001 | style.css | Local | Application styling |
| RES-002 | script.js | Local | Client-side functionality |
| RES-003 | Lucide 0.468.0 | unpkg CDN | Interface icons |
| RES-004 | Inter | Google Fonts | Typography |
| RES-005 | Plus Jakarta Sans | Google Fonts | Typography |
| RES-006 | HTML Templates | Local | Interface rendering |

#### 7.15.2 Resource Loading Strategy

| ID | Strategy | Implementation |
|---|---|---|
| RLS-001 | Static URL Generation | Flask url_for() |
| RLS-002 | JavaScript Loading | Deferred execution |
| RLS-003 | Font Loading | Font display swap |
| RLS-004 | Icon Loading | External CDN |
| RLS-005 | Template Rendering | Server-side rendering |
| RLS-006 | Shared Resource Loading | Base template inheritance |

#### 7.15.3 External Resource Limitations

- External resources depend on internet connectivity.
- CDN interruptions may affect icon availability.
- Font service interruptions may affect typography.
- External requests may introduce additional latency.
- Complete offline functionality is not guaranteed.

### 7.16 Frontend Accessibility Architecture

lessyouknow incorporates selected accessibility features
to improve interface usability.

#### 7.16.1 Accessibility Feature Inventory

| ID | Accessibility Feature | Status |
|---|---|---|
| ACC-001 | HTML document language declaration | Implemented |
| ACC-002 | UTF-8 character encoding | Implemented |
| ACC-003 | Responsive viewport configuration | Implemented |
| ACC-004 | Theme toggle accessible label | Implemented |
| ACC-005 | Theme toggle pressed state | Implemented |
| ACC-006 | Reduced-motion preference detection | Implemented |
| ACC-007 | Form processing state indication | Implemented |
| ACC-008 | Light and dark appearance support | Implemented |
| ACC-009 | Keyboard navigation validation | Pending Validation |
| ACC-010 | Screen reader compatibility | Pending Validation |
| ACC-011 | Color contrast verification | Pending Validation |
| ACC-012 | Focus visibility verification | Pending Validation |
| ACC-013 | Browser zoom compatibility | Pending Validation |
| ACC-014 | WCAG 2.2 compliance assessment | Pending Validation |

#### 7.16.2 Accessibility Improvement Recommendations

- Conduct keyboard-only navigation testing.
- Validate screen reader compatibility.
- Verify color contrast across both themes.
- Review form labels and error associations.
- Validate visible keyboard focus indicators.
- Test browser zoom and text resizing.
- Conduct a formal WCAG 2.2 Level AA assessment.

WCAG 2.2 Level AA is a proposed accessibility target
and does not represent verified compliance.

---

### 7.17 Frontend Technical Limitations

| ID | Limitation | Potential Impact |
|---|---|---|
| FEL-001 | External font dependency | Typography inconsistency during service interruptions |
| FEL-002 | External icon dependency | Reduced visual consistency |
| FEL-003 | Browser-dependent local storage | Theme preference persistence limitations |
| FEL-004 | Client-side submission protection | Potential duplicate submissions |
| FEL-005 | Unverified cross-browser compatibility | Inconsistent browser behavior |
| FEL-006 | Unverified physical device compatibility | Potential responsive layout issues |
| FEL-007 | Incomplete accessibility validation | Potential accessibility barriers |
| FEL-008 | Legacy standalone template | Interface inconsistency |
| FEL-009 | Visible teacher links | Server checks remain necessary |
| FEL-010 | Unmeasured frontend performance | Unknown rendering and loading efficiency |

### 7.18 Recommended Frontend Improvements

| ID | Recommendation | Proposed Priority |
|---|---|---|
| FEI-001 | Implement role-based navigation with backend authorization | High |
| FEI-002 | Introduce server-side duplicate submission protection | High |
| FEI-003 | Conduct comprehensive accessibility testing | High |
| FEI-004 | Perform cross-browser compatibility testing | High |
| FEI-005 | Validate responsive layouts on physical devices | High |
| FEI-006 | Conduct frontend performance profiling | Medium |
| FEI-007 | Evaluate locally hosted external resources | Medium |
| FEI-008 | Introduce automated browser testing | Medium |
| FEI-009 | Optimize static resource delivery | Medium |
| FEI-010 | Consolidate legacy interface templates | Low |
| FEI-011 | Introduce reusable Jinja2 macros | Low |
| FEI-012 | Evaluate account-based theme synchronization | Low |

These recommendations represent proposed future improvements
and have not been formally approved.

### 7.19 Frontend Architecture Summary

| Architectural Property | Current Status |
|---|---|
| Server-Side Rendering | Implemented |
| Template Inheritance | Implemented |
| Shared Navigation | Implemented |
| Centralized Styling | Implemented |
| JavaScript Interactivity | Implemented |
| Light and Dark Themes | Implemented |
| Theme Preference Persistence | Implemented |
| Responsive Styling | Implemented |
| Animation Management | Implemented |
| Client-Side Submission Protection | Implemented |
| Accessibility Support | Partially Implemented |
| Role-Based Navigation | Not Implemented |
| Cross-Browser Validation | Pending Validation |
| Device Compatibility Validation | Pending Validation |
| Frontend Performance Benchmarking | Pending Validation |
| Automated Browser Testing | Not Established |

The frontend architecture supports the functional
requirements of the current lessyouknow prototype.

The combination of Flask, Jinja2, HTML5, CSS and
JavaScript provides a lightweight application interface
without additional frontend framework dependencies.

Further accessibility, security, compatibility and
performance validation is required before production use.

---

## 8. Backend Architecture

### 8.1 Overview

lessyouknow uses a Python-based backend architecture built
using the Flask web framework.

The backend manages HTTP requests, application routing,
input validation, database operations, automated answer
evaluation, score calculation, result generation and
assessment analytics.

The current implementation follows a monolithic application
architecture with centralized backend logic.

### 8.2 Backend Architecture Classification

| Property | Implementation |
|---|---|
| Architectural Style | Monolithic |
| Programming Language | Python |
| Web Framework | Flask |
| Framework Version | 3.1.3 |
| Template Engine | Jinja2 |
| Database Engine | SQLite |
| Database Access Library | sqlite3 |
| Database Access Method | Direct SQL Queries |
| Request Protocol | HTTP |
| Application Interface | WSGI |
| Development Server | Flask Development Server |
| Hosted Application Server | Gunicorn |
| Application Entry Point | run.py |
| Hosted Entry Point | app:app |
| Primary Backend Module | app/project.py |
| Application Initialization | app/__init__.py |
| Application Routes | 10 |
| Backend Functions in project.py | 17 |

### 8.3 Backend Architecture Objectives

| ID | Objective |
|---|---|
| BAO-001 | Process incoming HTTP requests |
| BAO-002 | Manage application routing |
| BAO-003 | Validate submitted user data |
| BAO-004 | Manage database connectivity |
| BAO-005 | Initialize required database structures |
| BAO-006 | Support dynamic quiz creation |
| BAO-007 | Retrieve available assessments |
| BAO-008 | Process participant submissions |
| BAO-009 | Evaluate multiple-choice answers |
| BAO-010 | Evaluate theoretical answers using keywords |
| BAO-011 | Calculate assessment scores |
| BAO-012 | Record assessment attempts |
| BAO-013 | Store individual question responses |
| BAO-014 | Generate immediate assessment results |
| BAO-015 | Generate detailed assessment reports |
| BAO-016 | Calculate dashboard statistics |
| BAO-017 | Handle supported application errors |
| BAO-018 | Render dynamic HTML responses |
| BAO-019 | Maintain data integrity |
| BAO-020 | Support maintainable application development |

### 8.4 Backend Module Inventory

| Module ID | Module | Responsibility |
|---|---|---|
| BEM-001 | `run.py` | Local application execution |
| BEM-002 | `app/__init__.py` | Flask application initialization |
| BEM-003 | `app/project.py` | Core application and business logic |
| BEM-004 | `sqlite3` | Database connectivity and SQL execution |
| BEM-005 | `os` | File and directory path management |
| BEM-006 | `re` | Regular expression-based keyword matching |
| BEM-007 | `flask` | Request processing, routing and response generation |

The backend responsibilities are logically separated
through Python functions. They are not yet fully separated
into independent application modules or services.

---

### 8.5 Application Initialization Architecture

The application initialization process establishes the
Flask application instance, registers application routes
and initializes the required database structures.

#### 8.5.1 Application Entry Point

**File:** `run.py`

```python
from app import app

if __name__ == "__main__":
    app.run(debug=True)
```

#### 8.5.2 Entry Point Responsibilities

| ID | Responsibility |
|---|---|
| AEP-001 | Import the Flask application instance |
| AEP-002 | Identify direct script execution |
| AEP-003 | Start the local development server |
| AEP-004 | Enable development debugging functionality |

#### 8.5.3 Flask Application Initialization

**File:** `app/__init__.py`

```python
from flask import Flask

app = Flask(__name__)

from app import project
```

#### 8.5.4 Initialization Responsibilities

| ID | Responsibility |
|---|---|
| AIN-001 | Import the Flask framework |
| AIN-002 | Create the Flask application instance |
| AIN-003 | Establish the application package context |
| AIN-004 | Import the primary backend module |
| AIN-005 | Trigger route registration |
| AIN-006 | Trigger database initialization through module import |
| AIN-007 | Register application error handlers |
| AIN-008 | Register request validation hooks |

### 8.6 Application Startup Workflow

#### 8.6.1 Local Development Startup

```mermaid
flowchart TD
    A[Execute run.py] --> B[Import Application Package]
    B --> C[Create Flask Application Instance]
    C --> D[Import project.py]
    D --> E[Apply Application Configuration]
    E --> F[Register Error Handlers]
    F --> G[Register Request Validation]
    G --> H[Initialize Database]
    H --> I[Register Application Routes]
    I --> J[Complete Application Import]
    J --> K[Start Flask Development Server]
    K --> L[Accept HTTP Requests]
```

**Figure 8.1 — Local Application Startup Workflow**

#### 8.6.2 Hosted Application Startup

```mermaid
flowchart TD
    A[Render Service Startup] --> B[Start Gunicorn]
    B --> C[Load app:app]
    C --> D[Import Application Package]
    D --> E[Create Flask Application Instance]
    E --> F[Import Backend Module]
    F --> G[Initialize Configuration and Database]
    G --> H[Register Application Routes]
    H --> I[Application Ready]
    I --> J[Process Incoming Requests]
```

**Figure 8.2 — Hosted Application Startup Workflow**

### 8.7 Execution Environment Comparison

| Property | Local Development | Hosted Deployment |
|---|---|---|
| Entry Point | run.py | app:app |
| Server | Flask Development Server | Gunicorn |
| Operating Environment | Windows | Linux |
| Debug Mode | Explicitly Enabled | Not enabled through run.py |
| Database Engine | SQLite | SQLite |
| Database Initialization | Automatic | Automatic |
| Access Scope | Localhost | Public URL |
| Storage Persistence | Local filesystem | Not guaranteed |
| Concurrent Capacity | Unverified | Unverified |
| Intended Purpose | Development | Prototype Demonstration |

The hosted deployment imports the Flask application
directly through Gunicorn without executing the
development server startup block in run.py.

The startup diagrams represent logical execution flow
and do not constitute verified runtime execution traces.

---

### 8.8 Backend Function Inventory

The primary backend module `app/project.py` contains
17 Python functions responsible for application processing,
database management, validation and response generation.

#### 8.8.1 Complete Function Inventory

| Function ID | Function Name | Source Line | Responsibility |
|---|---|---:|---|
| FN-001 | `problem()` | 13 | Generate application error responses |
| FN-002 | `missing_page()` | 28 | Handle HTTP 404 errors |
| FN-003 | `oversized()` | 33 | Handle HTTP 413 errors |
| FN-004 | `validate_fields()` | 38 | Validate incoming request fields |
| FN-005 | `get_connection()` | 60 | Establish SQLite database connections |
| FN-006 | `init_db()` | 66 | Initialize database structures |
| FN-007 | `home()` | 170 | Render the application homepage |
| FN-008 | `quiz()` | 175 | Render the legacy quiz interface |
| FN-009 | `submit()` | 180 | Evaluate legacy quiz submissions |
| FN-010 | `create()` | 193 | Create and store assessments |
| FN-011 | `quiz_list()` | 308 | Retrieve available quizzes |
| FN-012 | `take_quiz()` | 325 | Retrieve assessment questions |
| FN-013 | `grade_theory()` | 350 | Evaluate theoretical responses |
| FN-014 | `submit_created_quiz()` | 374 | Process and evaluate assessment submissions |
| FN-015 | `view_results()` | 474 | Retrieve assessment results |
| FN-016 | `attempt_detail()` | 507 | Retrieve detailed assessment reports |
| FN-017 | `teacher_dashboard()` | 556 | Calculate and display assessment analytics |

Source line references correspond to the inspected
application baseline and may change in future revisions.

### 8.9 Functional Classification

| Category ID | Functional Category | Function References | Count |
|---|---|---|---:|
| BFC-001 | Error Handling | FN-001 to FN-003 | 3 |
| BFC-002 | Request Validation | FN-004 | 1 |
| BFC-003 | Database Management | FN-005 to FN-006 | 2 |
| BFC-004 | Homepage Rendering | FN-007 | 1 |
| BFC-005 | Legacy Assessment Processing | FN-008 to FN-009 | 2 |
| BFC-006 | Quiz Management | FN-010 to FN-012 | 3 |
| BFC-007 | Automated Evaluation | FN-013 to FN-014 | 2 |
| BFC-008 | Results and Reporting | FN-015 to FN-016 | 2 |
| BFC-009 | Analytics | FN-017 | 1 |
| | **Total Functions** | | **17** |

### 8.10 Function Type Distribution

| Function Type | Count |
|---|---:|
| HTTP Route Handlers | 10 |
| Registered Error Handlers | 2 |
| Request Validation Hooks | 1 |
| Database Utility Functions | 2 |
| Evaluation Utility Functions | 1 |
| Error Response Utility Functions | 1 |
| **Total** | **17** |

The classification is based on each function's primary
responsibility. Some functions perform multiple operations
within a single implementation.

---

### 8.11 Backend Request Processing Architecture

lessyouknow processes incoming HTTP requests through Flask's
request handling mechanism.

The application uses a centralized validation hook,
route-specific business logic, database operations
and response generation.

#### 8.11.1 Request Processing Components

| ID | Component | Responsibility |
|---|---|---|
| RPC-001 | HTTP Request Receiver | Receive incoming browser requests |
| RPC-002 | Flask Router | Identify the requested endpoint |
| RPC-003 | Request Validation Hook | Perform common request validation |
| RPC-004 | Route Handler | Execute endpoint-specific operations |
| RPC-005 | Business Logic | Process application rules |
| RPC-006 | Database Access | Retrieve and store application data |
| RPC-007 | Evaluation Engine | Evaluate assessment responses |
| RPC-008 | Template Engine | Generate dynamic HTML content |
| RPC-009 | Error Handler | Generate supported error responses |
| RPC-010 | HTTP Response | Return the processed response |

#### 8.11.2 Request Processing Diagram

```mermaid
flowchart TD
    A[Client Request] --> B[Flask Application]
    B --> C[URL Matching]
    C --> D[Request Validation]
    D --> E{Valid Request?}
    E -->|No| F[Error Response]
    E -->|Yes| G{Route Matched?}
    G -->|No| F
    G -->|Yes| H[Execute Route Handler]
    H --> I[Process Business Logic]
    I --> J{Database Required?}
    J -->|Yes| K[Execute Database Operations]
    J -->|No| L[Generate Response]
    K --> L
    L --> M[Return HTTP Response]
    F --> M
```

**Figure 8.3 — Logical Backend Request Processing Workflow**

The diagram represents a simplified logical workflow.
Route-specific validation and exception handling may
introduce additional processing paths.

### 8.12 Centralized Request Validation

The application uses Flask's `before_request` mechanism
to perform common validation before route execution.

#### 8.12.1 Request Validation Configuration

| Property | Implementation |
|---|---|
| Validation Function | `validate_fields()` |
| Function Reference | FN-004 |
| Registration Mechanism | `@app.before_request` |
| Maximum Request Size | 1 MiB |
| Maximum Request Size in Bytes | 1,048,576 |
| Minimum Accepted Integer URL Identifier | 1 |
| Maximum Accepted Integer URL Identifier | 9,223,372,036,854,775,807 |
| Duplicate Form Field Detection | Implemented |
| Individual Field Length Validation | Implemented for configured fields |

#### 8.12.2 Request Validation Responsibilities

- Validate integer route parameters.
- Reject invalid identifier ranges.
- Examine submitted POST form fields.
- Detect multiple values submitted under the same field key.
- Enforce configured field length restrictions.
- Prevent invalid requests from reaching route handlers
  when centralized validation fails.

#### 8.12.3 Application-Level Request Size Restriction

```python
app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024
```

The application configures a maximum request body size
of 1 MiB.

Requests exceeding the configured limit can trigger
an HTTP 413 response during request body processing.

#### 8.12.4 Validation Limitations

- Individual field restrictions depend on configured
  field names and prefix matching.
- Not every possible form field has an explicit limit.
- Duplicate field detection does not prevent repeated
  independent HTTP submissions.
- Centralized validation does not replace route-specific
  business rule validation.

Detailed field restrictions and validation rules are
documented in Section 15.

---

### 8.11 Backend Request Processing Architecture

lessyouknow processes incoming HTTP requests through Flask's
request handling mechanism.

The application uses a centralized validation hook,
route-specific business logic, database operations
and response generation.

#### 8.11.1 Request Processing Components

| ID | Component | Responsibility |
|---|---|---|
| RPC-001 | HTTP Request Receiver | Receive incoming browser requests |
| RPC-002 | Flask Router | Identify the requested endpoint |
| RPC-003 | Request Validation Hook | Perform common request validation |
| RPC-004 | Route Handler | Execute endpoint-specific operations |
| RPC-005 | Business Logic | Process application rules |
| RPC-006 | Database Access | Retrieve and store application data |
| RPC-007 | Evaluation Engine | Evaluate assessment responses |
| RPC-008 | Template Engine | Generate dynamic HTML content |
| RPC-009 | Error Handler | Generate supported error responses |
| RPC-010 | HTTP Response | Return the processed response |

#### 8.11.2 Request Processing Diagram

```mermaid
flowchart TD
    A[Client Request] --> B[Flask Application]
    B --> C[URL Matching]
    C --> D[Request Validation]
    D --> E{Valid Request?}
    E -->|No| F[Error Response]
    E -->|Yes| G{Route Matched?}
    G -->|No| F
    G -->|Yes| H[Execute Route Handler]
    H --> I[Process Business Logic]
    I --> J{Database Required?}
    J -->|Yes| K[Execute Database Operations]
    J -->|No| L[Generate Response]
    K --> L
    L --> M[Return HTTP Response]
    F --> M
```

**Figure 8.3 — Logical Backend Request Processing Workflow**

The diagram represents a simplified logical workflow.
Route-specific validation and exception handling may
introduce additional processing paths.

### 8.12 Centralized Request Validation

The application uses Flask's `before_request` mechanism
to perform common validation before route execution.

#### 8.12.1 Request Validation Configuration

| Property | Implementation |
|---|---|
| Validation Function | `validate_fields()` |
| Function Reference | FN-004 |
| Registration Mechanism | `@app.before_request` |
| Maximum Request Size | 1 MiB |
| Maximum Request Size in Bytes | 1,048,576 |
| Minimum Accepted Integer URL Identifier | 1 |
| Maximum Accepted Integer URL Identifier | 9,223,372,036,854,775,807 |
| Duplicate Form Field Detection | Implemented |
| Individual Field Length Validation | Implemented for configured fields |

#### 8.12.2 Request Validation Responsibilities

- Validate integer route parameters.
- Reject invalid identifier ranges.
- Examine submitted POST form fields.
- Detect multiple values submitted under the same field key.
- Enforce configured field length restrictions.
- Prevent invalid requests from reaching route handlers
  when centralized validation fails.

#### 8.12.3 Application-Level Request Size Restriction

```python
app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024
```

The application configures a maximum request body size
of 1 MiB.

Requests exceeding the configured limit can trigger
an HTTP 413 response during request body processing.

#### 8.12.4 Validation Limitations

- Individual field restrictions depend on configured
  field names and prefix matching.
- Not every possible form field has an explicit limit.
- Duplicate field detection does not prevent repeated
  independent HTTP submissions.
- Centralized validation does not replace route-specific
  business rule validation.

Detailed field restrictions and validation rules are
documented in Section 15.

---

### 8.13 Backend Database Interaction Architecture

lessyouknow uses Python's built-in sqlite3 module to
communicate with the SQLite database.

Database operations are performed through direct SQL
queries without an Object-Relational Mapping (ORM) framework.

#### 8.13.1 Database Access Configuration

| Property | Implementation |
|---|---|
| Database Engine | SQLite |
| Python Database Library | sqlite3 |
| Database Filename | quiz.db |
| Connection Function | get_connection() |
| Initialization Function | init_db() |
| Connection Model | Function-scoped connections |
| Row Factory | sqlite3.Row |
| Query Execution | Direct SQL |
| Parameterized Queries | Implemented for user-supplied query values |
| Transaction Commit | Explicit commit operations |
| Connection Closure | Explicit close operations |
| ORM Framework | Not Used |
| Connection Pooling | Not Implemented |

#### 8.13.2 Database Connection Implementation

```python
def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection
```

The connection function establishes a database connection
and configures row-based access to retrieved records.

#### 8.13.3 Database Operation Classification

| ID | Operation | Purpose |
|---|---|---|
| DBO-001 | CREATE TABLE | Initialize application tables |
| DBO-002 | ALTER TABLE | Add supported schema columns |
| DBO-003 | INSERT | Store quizzes, questions and responses |
| DBO-004 | SELECT | Retrieve application records |
| DBO-005 | JOIN | Combine related database records |
| DBO-006 | LEFT JOIN | Include records without matching related data |
| DBO-007 | COUNT | Calculate record totals |
| DBO-008 | AVG | Calculate average performance |
| DBO-009 | MAX | Retrieve highest performance |
| DBO-010 | MIN | Retrieve lowest performance |
| DBO-011 | GROUP BY | Aggregate related records |
| DBO-012 | ORDER BY | Organize retrieved records |
| DBO-013 | PRAGMA | Inspect database schema information |

#### 8.13.4 Database Interaction Workflow

```mermaid
flowchart TD
    A[Backend Function] --> B[Open Database Connection]
    B --> C[Prepare SQL Statement]
    C --> D[Execute SQL Query]
    D --> E{Operation Type}
    E -->|Read| F[Retrieve Records]
    E -->|Write| G[Commit Transaction]
    F --> H[Close Connection]
    G --> H
    H --> I[Continue Application Processing]
```

**Figure 8.4 — Database Interaction Workflow**

The diagram represents the normal successful execution
path. Exception recovery paths are not represented.

#### 8.13.5 Database Interaction Limitations

- Database connections are managed manually.
- Connection pooling is not implemented.
- Explicit transaction rollback handling is limited.
- Connection cleanup is not guaranteed for every exception.
- Foreign key enforcement is not explicitly enabled.
- Concurrent write performance remains unverified.

Detailed database architecture and schema specifications
are documented in Sections 9 and 10.

---

### 8.14 Backend Business Logic Architecture

lessyouknow implements its business logic through Python
functions within the primary backend module.

The business logic governs quiz creation, assessment
participation, automated evaluation, scoring, response
recording and analytical reporting.

#### 8.14.1 Business Logic Components

| ID | Component | Function Reference | Responsibility |
|---|---|---|---|
| BLC-001 | Quiz Creation | FN-010 | Validate and store new quizzes |
| BLC-002 | Quiz Retrieval | FN-011 | Retrieve available assessments |
| BLC-003 | Assessment Preparation | FN-012 | Retrieve questions for participation |
| BLC-004 | Theoretical Evaluation | FN-013 | Evaluate keyword matching |
| BLC-005 | MCQ Evaluation | FN-014 | Compare selected and correct answers |
| BLC-006 | Score Calculation | FN-014 | Calculate total assessment scores |
| BLC-007 | Response Recording | FN-014 | Store participant submissions |
| BLC-008 | Result Retrieval | FN-015 | Retrieve historical results |
| BLC-009 | Detailed Reporting | FN-016 | Retrieve question-level responses |
| BLC-010 | Performance Analytics | FN-017 | Calculate assessment statistics |

### 8.15 Quiz Creation Business Logic

#### 8.15.1 Quiz Creation Rules

| ID | Business Logic Rule | Implementation |
|---|---|---|
| BQL-001 | Quiz title required | Implemented |
| BQL-002 | Minimum one valid question | Implemented |
| BQL-003 | Process up to five question slots | Implemented |
| BQL-004 | Support multiple-choice questions | Implemented |
| BQL-005 | Support theoretical questions | Implemented |
| BQL-006 | Support mixed question types | Implemented |
| BQL-007 | Require four MCQ options | Implemented |
| BQL-008 | Reject duplicate MCQ options | Implemented |
| BQL-009 | Require a valid correct MCQ option | Implemented |
| BQL-010 | Require theoretical expected answers | Implemented |
| BQL-011 | Require theoretical evaluation keywords | Implemented |
| BQL-012 | Remove duplicate evaluation keywords | Implemented |
| BQL-013 | Explicitly reject additional question slots beyond five | Not Implemented |

#### 8.15.2 Quiz Creation Processing Sequence

1. Receive the submitted quiz creation form.
2. Retrieve and normalize the quiz title.
3. Validate the quiz title.
4. Iterate through the five supported question slots.
5. Identify the submitted question type.
6. Validate question-specific input fields.
7. Normalize and prepare valid question data.
8. Verify that at least one valid question exists.
9. Establish a database connection.
10. Insert the quiz record.
11. Retrieve the generated quiz identifier.
12. Insert associated question records.
13. Commit the database transaction.
14. Close the database connection.
15. Return the quiz creation success response.

#### 8.15.3 Question Type Classification

| Type ID | Question Type | Internal Value | Evaluation Method |
|---|---|---|---|
| QT-001 | Multiple Choice | `mcq` | Exact option comparison |
| QT-002 | Theoretical | `theory` | Keyword-based evaluation |

#### 8.15.4 Identified Implementation Limitation

The current implementation processes question slots
numbered one through five.

Additional question slots submitted through modified
requests are not explicitly rejected by the quiz creation
loop.

Explicit server-side question count enforcement is
recommended to achieve complete alignment with the
product acceptance criteria.

---

### 8.16 Assessment Submission Business Logic

The assessment submission process validates participant
information, retrieves assessment questions, evaluates
submitted answers and records assessment results.

#### 8.16.1 Assessment Submission Rules

| ID | Business Logic Rule | Status |
|---|---|---|
| ASL-001 | Require participant name | Implemented |
| ASL-002 | Reject whitespace-only participant names | Implemented |
| ASL-003 | Verify quiz existence | Implemented |
| ASL-004 | Verify associated question availability | Implemented |
| ASL-005 | Require responses for all questions | Implemented |
| ASL-006 | Validate submitted MCQ options | Implemented |
| ASL-007 | Reject blank theoretical responses | Implemented |
| ASL-008 | Evaluate each submitted response | Implemented |
| ASL-009 | Calculate total assessment score | Implemented |
| ASL-010 | Record assessment attempt | Implemented |
| ASL-011 | Record individual question responses | Implemented |
| ASL-012 | Display immediate assessment results | Implemented |
| ASL-013 | Prevent duplicate independent submissions | Not Implemented |

#### 8.16.2 Assessment Submission Processing Sequence

1. Receive the participant's submitted assessment.
2. Retrieve and normalize the participant name.
3. Validate participant information.
4. Establish a database connection.
5. Retrieve the requested quiz.
6. Retrieve associated assessment questions.
7. Verify quiz and question availability.
8. Iterate through each assessment question.
9. Retrieve the corresponding submitted answer.
10. Validate the submitted answer.
11. Identify the question type.
12. Execute the appropriate evaluation logic.
13. Record the individual evaluation outcome in memory.
14. Calculate the total assessment score.
15. Insert the assessment attempt.
16. Retrieve the generated attempt identifier.
17. Insert individual question responses.
18. Commit the database transaction.
19. Close the database connection.
20. Render the assessment result interface.

### 8.17 Automated Evaluation Business Logic

lessyouknow implements deterministic rule-based evaluation
for multiple-choice and theoretical questions.

#### 8.17.1 Evaluation Configuration

| Property | Implementation |
|---|---|
| Evaluation Approach | Rule-Based |
| MCQ Evaluation | Exact Option Matching |
| Theoretical Evaluation | Keyword Matching |
| Keyword Matching Library | Python re |
| Keyword Matching Threshold | 60% |
| Case-Sensitive Theory Matching | No |
| Maximum Marks Per Question | 1 |
| Minimum Marks Per Question | 0 |
| Negative Marking | Not Implemented |
| Partial Marking | Not Implemented |
| Semantic Evaluation | Not Implemented |
| External AI API | Not Used |
| Evaluation Timing | During Assessment Submission |

#### 8.17.2 Evaluation Decision Rules

| Rule ID | Condition | Awarded Marks |
|---|---|---:|
| EDR-001 | MCQ answer matches correct option | 1 |
| EDR-002 | Valid MCQ answer differs from correct option | 0 |
| EDR-003 | Theoretical keyword match exceeds 60% | 1 |
| EDR-004 | Theoretical keyword match equals 60% | 1 |
| EDR-005 | Theoretical keyword match falls below 60% | 0 |
| EDR-006 | No usable reference keywords available | 0 |

Missing or invalid participant responses are rejected
during validation rather than automatically awarded
zero marks.

#### 8.17.3 Evaluation Limitations

- Keyword matching does not establish conceptual accuracy.
- Synonyms are not automatically recognized.
- Grammatical correctness is not evaluated.
- Contextual meaning is not evaluated.
- Negated statements may produce false-positive matches.
- Keywords containing special punctuation may introduce
  matching limitations.
- Evaluation quality depends on configured keywords.

Detailed evaluation algorithms and mathematical
specifications are documented in Sections 13 and 14.

---

### 8.18 Results and Reporting Architecture

lessyouknow provides immediate assessment results,
historical attempt records and detailed question-level
evaluation reports.

#### 8.18.1 Reporting Components

| ID | Component | Function Reference | Responsibility |
|---|---|---|---|
| RPA-001 | Immediate Results | FN-014 | Display calculated assessment scores |
| RPA-002 | Attempt Recording | FN-014 | Store participant assessment records |
| RPA-003 | Response Recording | FN-014 | Store question-level responses |
| RPA-004 | Historical Results | FN-015 | Retrieve recorded assessment attempts |
| RPA-005 | Detailed Reports | FN-016 | Retrieve individual assessment details |
| RPA-006 | Performance Analytics | FN-017 | Calculate aggregated assessment statistics |

#### 8.18.2 Historical Results Processing

1. Establish a database connection.
2. Retrieve recorded assessment attempts.
3. Associate attempts with their respective quizzes.
4. Calculate recorded question counts per attempt.
5. Calculate assessment percentages where possible.
6. Convert supported timestamps to Indian Standard Time.
7. Arrange attempts in descending identifier order.
8. Retrieve the processed records.
9. Close the database connection.
10. Render the results interface.

#### 8.18.3 Detailed Report Processing

The detailed reporting component retrieves the following
information for an individual assessment attempt.

| ID | Information |
|---|---|
| RDI-001 | Assessment identifier |
| RDI-002 | Assessment title |
| RDI-003 | Participant name |
| RDI-004 | Assessment score |
| RDI-005 | Submission timestamp |
| RDI-006 | Question content |
| RDI-007 | Question type |
| RDI-008 | Submitted answer |
| RDI-009 | Correct MCQ option |
| RDI-010 | Expected theoretical answer |
| RDI-011 | Evaluation keywords |
| RDI-012 | Individual correctness status |

### 8.19 Dashboard Analytics Architecture

The dashboard processes stored assessment information
using SQL aggregation functions.

#### 8.19.1 Dashboard Metrics

| Metric ID | Metric | Calculation Method |
|---|---|---|
| DAM-001 | Total Quizzes | COUNT |
| DAM-002 | Total Assessment Attempts | COUNT |
| DAM-003 | Average Performance | AVG of attempt percentages |
| DAM-004 | Highest Performance | MAX of attempt percentages |
| DAM-005 | Lowest Performance | MIN of attempt percentages |
| DAM-006 | Quiz-Specific Attempts | Grouped COUNT |
| DAM-007 | Quiz-Specific Average | Grouped AVG |

#### 8.19.2 Analytics Processing Sequence

1. Establish a database connection.
2. Retrieve the total quiz count.
3. Determine question counts for individual quizzes.
4. Associate assessment attempts with question counts.
5. Calculate assessment performance percentages.
6. Calculate aggregate performance statistics.
7. Retrieve quiz-specific analytics.
8. Close the database connection.
9. Render the dashboard interface.

The sequence represents logical processing rather than
the exact SQL execution order.

#### 8.19.3 Reporting and Analytics Limitations

- Historical results are retrieved without pagination.
- Dashboard calculations depend on current quiz question counts.
- Historical result percentages depend on recorded answer counts.
- Changes to question counts may introduce reporting discrepancies.
- Role-based report restrictions are not implemented.
- Large dataset performance remains unverified.
- Empty dataset presentation requires further validation.

Detailed scoring formulas and analytics calculations
are documented in Section 14.

---

### 8.20 Backend Error Handling Architecture

lessyouknow implements centralized error response generation,
custom HTTP error handlers and route-specific validation
to manage supported application errors.

#### 8.20.1 Error Handling Components

| ID | Function | Responsibility |
|---|---|---|
| EHC-001 | `problem()` | Generate formatted HTML error responses |
| EHC-002 | `missing_page()` | Handle HTTP 404 errors |
| EHC-003 | `oversized()` | Handle HTTP 413 errors |
| EHC-004 | `validate_fields()` | Detect invalid incoming request data |
| EHC-005 | Route-specific validation | Enforce application business rules |

#### 8.20.2 HTTP Response Classification

| Response ID | HTTP Status | Description | Application Usage |
|---|---|---|---|
| HRC-001 | 200 | OK | Successful request processing |
| HRC-002 | 400 | Bad Request | Invalid submitted information |
| HRC-003 | 404 | Not Found | Missing routes, quizzes or attempts |
| HRC-004 | 405 | Method Not Allowed | Unsupported HTTP method |
| HRC-005 | 413 | Content Too Large | Request exceeds configured size |
| HRC-006 | 500 | Internal Server Error | Unhandled server-side exception |

HTTP 405 and HTTP 500 responses rely on framework-level
behavior rather than dedicated custom error handlers.

### 8.21 Backend Response Management

The backend primarily generates server-rendered HTML
responses for browser-based interaction.

#### 8.21.1 Response Generation Methods

| ID | Method | Purpose |
|---|---|---|
| RGM-001 | `render_template()` | Render stored HTML templates |
| RGM-002 | `render_template_string()` | Generate inline HTML error responses |
| RGM-003 | `abort()` | Trigger HTTP error processing |
| RGM-004 | Direct HTML Response | Return quiz creation confirmation |
| RGM-005 | HTTP Status Codes | Communicate request processing outcomes |

#### 8.21.2 Response Characteristics

| Property | Implementation |
|---|---|
| Primary Response Format | HTML |
| Template Engine | Jinja2 |
| Dynamic Content Rendering | Server-Side |
| Custom Error Responses | Implemented for selected errors |
| Immediate Assessment Results | Implemented |
| JSON REST API | Not Implemented |
| WebSocket Communication | Not Implemented |
| Real-Time Push Notifications | Not Implemented |

### 8.22 Error Handling Limitations

| ID | Limitation | Potential Impact |
|---|---|---|
| EHL-001 | Limited custom HTTP error coverage | Inconsistent error presentation |
| EHL-002 | Limited database exception handling | Interrupted request processing |
| EHL-003 | Limited explicit transaction rollback | Reduced failure recovery control |
| EHL-004 | Inconsistent error page branding | Reduced interface consistency |
| EHL-005 | Limited error heading mappings | Unsupported status handling failures |
| EHL-006 | No dedicated centralized exception monitoring identified | Reduced operational visibility |
| EHL-007 | No custom HTTP 500 handler | Framework-dependent error presentation |

Detailed error scenarios, exception handling requirements
and recovery recommendations are documented in Section 16.

---

### 8.23 Backend Technical Limitations

| ID | Limitation | Potential Impact |
|---|---|---|
| BEL-001 | Centralized backend implementation | Increased maintenance complexity |
| BEL-002 | Shared teacher access | No individual accounts |
| BEL-003 | Absence of role-based authorization | Unauthorized access to assessment information |
| BEL-004 | Limited database exception handling | Reduced application reliability |
| BEL-005 | Unverified concurrent processing capacity | Unknown performance under simultaneous requests |
| BEL-006 | File-based database architecture | Potential concurrent write limitations |
| BEL-007 | Keyword-based theoretical evaluation | Limited contextual accuracy |
| BEL-008 | Absence of server-side submission idempotency | Potential duplicate assessment records |
| BEL-009 | Unpaginated result retrieval | Increased resource consumption |
| BEL-010 | Limited configuration separation | Reduced deployment flexibility |
| BEL-011 | Automatic database initialization during import | Potential startup and migration conflicts |
| BEL-012 | No dedicated background task processing | Request-dependent processing |

### 8.24 Recommended Backend Improvements

| ID | Recommendation | Proposed Priority |
|---|---|---|
| BEI-001 | Implement user authentication | High |
| BEI-002 | Implement role-based authorization | High |
| BEI-003 | Introduce centralized exception handling | High |
| BEI-004 | Improve database transaction management | High |
| BEI-005 | Implement server-side submission idempotency | High |
| BEI-006 | Conduct controlled concurrency testing | High |
| BEI-007 | Separate backend responsibilities into modules | Medium |
| BEI-008 | Introduce version-controlled database migrations | Medium |
| BEI-009 | Implement result pagination | Medium |
| BEI-010 | Introduce environment-specific configuration | Medium |
| BEI-011 | Evaluate migration to PostgreSQL | Medium |
| BEI-012 | Introduce structured application logging | Medium |
| BEI-013 | Evaluate background task processing | Low |
| BEI-014 | Develop REST API interfaces where required | Low |
| BEI-015 | Evaluate semantic answer assessment with human oversight | Low |

These improvements represent proposed technical
recommendations and are not approved implementation
commitments.

### 8.25 Backend Architecture Summary

| Architectural Property | Current Status |
|---|---|
| Flask Application Initialization | Implemented |
| HTTP Request Processing | Implemented |
| Application Routing | Implemented |
| Database Connectivity | Implemented |
| Automatic Database Initialization | Implemented |
| Centralized Input Validation | Partially Implemented |
| Quiz Creation | Implemented |
| Assessment Participation | Implemented |
| MCQ Evaluation | Implemented |
| Keyword-Based Evaluation | Implemented |
| Automated Scoring | Implemented |
| Assessment Recording | Implemented |
| Detailed Reporting | Implemented |
| Dashboard Analytics | Implemented |
| Custom Error Handling | Partially Implemented |
| Backend Modularization | Partially Implemented |
| Authentication | Partially Implemented |
| Role-Based Authorization | Partially Implemented |
| Concurrent User Capacity | Validated (Local - up to 50 concurrent users) |
| Production Readiness | Not Established |

The backend architecture supports the primary functional
requirements of the lessyouknow prototype through Flask,
Python and SQLite.

The existing implementation provides a foundation for
assessment management, automated evaluation, response
recording and performance reporting.

Further improvements in security, modularity, database
reliability, exception handling and scalability are
required before production use.

---

## 9. Database Architecture

### 9.1 Overview

lessyouknow uses SQLite as its relational database management
system to store quizzes, questions, participant attempts
and individual assessment responses.

The database is accessed through Python's built-in sqlite3
module without requiring a separate database server.

The current database architecture is designed to support
the functional requirements of the assessment prototype.

### 9.2 Database Architecture Classification

| Property | Implementation |
|---|---|
| Database Name | quiz.db |
| Database Management System | SQLite |
| Verified Local SQLite Version | 3.45.1 |
| Database Model | Relational |
| Database Architecture | Embedded |
| Storage Model | File-Based |
| Database Location | Project Root Directory |
| Database Access Language | SQL |
| Python Database Interface | sqlite3 |
| ORM Framework | Not Used |
| Database Initialization | Automatic |
| Application Tables | 4 |
| Application Table Columns | 30 |
| Primary Keys | 4 |
| Declared Foreign Keys | 4 |
| Explicit Application Indexes | 0 |
| Connection Pooling | Not Implemented |
| Database Replication | Not Implemented |
| Automated Backup | Not Established |
| Hosted Storage Persistence | Not Guaranteed |

### 9.3 Database Architecture Objectives

| ID | Objective |
|---|---|
| DAO-001 | Store assessment information |
| DAO-002 | Maintain quiz and question relationships |
| DAO-003 | Support multiple question types |
| DAO-004 | Store correct MCQ answers |
| DAO-005 | Store expected theoretical answers |
| DAO-006 | Store theoretical evaluation keywords |
| DAO-007 | Record participant information |
| DAO-008 | Maintain assessment attempt history |
| DAO-009 | Store individual participant responses |
| DAO-010 | Record question-level evaluation outcomes |
| DAO-011 | Maintain assessment submission timestamps |
| DAO-012 | Support automated score retrieval |
| DAO-013 | Enable detailed assessment reporting |
| DAO-014 | Support statistical aggregation |
| DAO-015 | Maintain relational data integrity |
| DAO-016 | Support automatic database initialization |
| DAO-017 | Support backward-compatible schema updates |
| DAO-018 | Minimize external infrastructure dependencies |
| DAO-019 | Support efficient data retrieval |
| DAO-020 | Provide a foundation for future database migration |

These objectives represent database design intentions.
Complete integrity enforcement, performance and scalability
have not yet been established.

### 9.4 Database Table Inventory

| Table ID | Table Name | Columns | Primary Responsibility |
|---|---|---:|---|
| DB-001 | `quizzes` | 8 | Store quiz information and legacy question data |
| DB-002 | `questions` | 11 | Store individual questions and evaluation criteria |
| DB-003 | `attempts` | 6 | Store participant attempts and assessment scores |
| DB-004 | `attempt_answers` | 5 | Store individual responses and evaluation outcomes |
| | **Total** | **30** | |

SQLite also maintains the internal `sqlite_sequence`
table to support AUTOINCREMENT identifier management.

This internal table is excluded from the application
table and column counts.

---

### 9.5 Logical Database Architecture

The lessyouknow database consists of four application tables
connected through primary and foreign key relationships.

The logical database architecture separates assessment
definitions, individual questions, participant attempts
and submitted responses.

#### 9.5.1 Database Architecture Diagram

```mermaid
erDiagram
    QUIZZES ||--o{ QUESTIONS : contains
    QUIZZES ||--o{ ATTEMPTS : receives
    ATTEMPTS ||--o{ ATTEMPT_ANSWERS : records
    QUESTIONS ||--o{ ATTEMPT_ANSWERS : references

    QUIZZES {
        INTEGER id PK
        TEXT title
        TEXT question
        TEXT option_a
        TEXT option_b
        TEXT option_c
        TEXT option_d
        TEXT correct_answer
    }

    QUESTIONS {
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

    ATTEMPTS {
        INTEGER id PK
        INTEGER quiz_id FK
        TEXT student_name
        TEXT selected_answer
        INTEGER score
        TEXT submitted_at
    }

    ATTEMPT_ANSWERS {
        INTEGER id PK
        INTEGER attempt_id FK
        INTEGER question_id FK
        TEXT selected_answer
        INTEGER is_correct
    }
```

**Figure 9.1 — lessyouknow Logical Database Architecture**

The diagram represents declared database relationships.
Foreign key enforcement is not explicitly enabled by
the current application connection function.

### 9.6 Database Relationship Mapping

| Relationship ID | Parent Table | Child Table | Foreign Key | Cardinality |
|---|---|---|---|---|
| REL-001 | quizzes | questions | quiz_id | One-to-Many |
| REL-002 | quizzes | attempts | quiz_id | One-to-Many |
| REL-003 | attempts | attempt_answers | attempt_id | One-to-Many |
| REL-004 | questions | attempt_answers | question_id | One-to-Many |

#### 9.6.1 Quiz-to-Question Relationship

- Each quiz can contain multiple questions.
- Each question is intended to belong to one quiz.
- The relationship uses `questions.quiz_id`.
- The referenced primary key is `quizzes.id`.
- The application supports up to five question slots.

#### 9.6.2 Quiz-to-Attempt Relationship

- Each quiz can receive multiple assessment attempts.
- Each attempt is intended to reference one quiz.
- The relationship uses `attempts.quiz_id`.
- The referenced primary key is `quizzes.id`.

#### 9.6.3 Attempt-to-Answer Relationship

- Each assessment attempt can contain multiple responses.
- Each response is intended to belong to one attempt.
- The relationship uses `attempt_answers.attempt_id`.
- The referenced primary key is `attempts.id`.

#### 9.6.4 Question-to-Answer Relationship

- Each question can receive responses across multiple attempts.
- Each response is intended to reference one question.
- The relationship uses `attempt_answers.question_id`.
- The referenced primary key is `questions.id`.

### 9.7 Database Relationship Constraints

| ID | Constraint | Implementation Status |
|---|---|---|
| DRC-001 | Unique primary identifiers | Implemented |
| DRC-002 | Automatic identifier generation | Implemented |
| DRC-003 | Foreign key declarations | Implemented |
| DRC-004 | Explicit foreign key enforcement | Not Enabled by Application |
| DRC-005 | Mandatory relationship identifiers | Implemented |
| DRC-006 | Unique attempt and question combination | Not Implemented |
| DRC-007 | Cascading record deletion | Not Implemented |
| DRC-008 | Cascading identifier updates | Not Implemented |
| DRC-009 | Database-level question count restriction | Not Implemented |
| DRC-010 | Database-level correctness value restriction | Not Implemented |

The current application relies partially on backend logic
to maintain relational consistency.

Additional database-level constraints are recommended
to strengthen referential integrity.

---

### 9.8 Database Initialization Architecture

lessyouknow initializes the database automatically through
the `init_db()` function defined in `app/project.py`.

Database initialization occurs during application
module import.

#### 9.8.1 Initialization Configuration

| Property | Implementation |
|---|---|
| Initialization Function | init_db() |
| Function Reference | FN-006 |
| Source Module | app/project.py |
| Initialization Trigger | Application module import |
| Database Connection | get_connection() |
| Table Creation Strategy | CREATE TABLE IF NOT EXISTS |
| Schema Inspection | PRAGMA table_info |
| Schema Modification | ALTER TABLE |
| Legacy Data Migration | INSERT INTO SELECT |
| Transaction Completion | Explicit Commit |
| Connection Termination | Explicit Close |

#### 9.8.2 Database Initialization Workflow

```mermaid
flowchart TD
    A[Application Module Import] --> B[Execute init_db]
    B --> C[Open Database Connection]
    C --> D[Create Missing Quizzes Table]
    D --> E[Create Missing Questions Table]
    E --> F[Create Missing Attempts Table]
    F --> G[Create Missing Attempt Answers Table]
    G --> H[Inspect Questions Table Schema]
    H --> I{Required Columns Present?}
    I -->|No| J[Add Missing Columns]
    I -->|Yes| K[Check Legacy Quiz Records]
    J --> K
    K --> L[Backfill Missing Question Records]
    L --> M[Commit Database Changes]
    M --> N[Close Database Connection]
    N --> O[Initialization Complete]
```

**Figure 9.2 — Database Initialization Workflow**

The diagram represents the normal successful initialization
path. Exception recovery paths are not represented.

### 9.9 Database Schema Migration

lessyouknow implements conditional schema modification to
support compatibility with earlier database structures.

The application inspects existing columns before adding
supported missing fields.

#### 9.9.1 Schema Migration Inventory

| Migration ID | Table | Column | Data Type | Default Value |
|---|---|---|---|---|
| MIG-001 | questions | question_type | TEXT | mcq |
| MIG-002 | questions | expected_answer | TEXT | Empty String |
| MIG-003 | questions | keywords | TEXT | Empty String |

#### 9.9.2 Schema Migration Process

1. Establish a database connection.
2. Inspect the existing questions table structure.
3. Retrieve available column names.
4. Identify missing supported columns.
5. Execute the required ALTER TABLE statements.
6. Preserve existing question records.
7. Continue legacy data migration.
8. Commit database changes.
9. Close the database connection.

#### 9.9.3 Legacy Data Migration

Earlier quiz records store question information directly
within the quizzes table.

The initialization process transfers legacy question
information into the questions table when no associated
question record exists.

| ID | Migration Property | Implementation |
|---|---|---|
| LDM-001 | Source Table | quizzes |
| LDM-002 | Destination Table | questions |
| LDM-003 | Relationship Identifier | quiz_id |
| LDM-004 | Migration Method | INSERT INTO SELECT |
| LDM-005 | Duplicate Avoidance | NOT EXISTS condition |
| LDM-006 | Default Question Type | mcq |
| LDM-007 | Migration Trigger | Database Initialization |
| LDM-008 | Original Record Preservation | Retained |

#### 9.9.4 Schema Migration Limitations

- No dedicated migration framework is implemented.
- Migration version history is not maintained in the database.
- Automated downgrade procedures are not implemented.
- Concurrent migration execution has not been validated.
- Partial legacy record recovery is not explicitly supported.
- Automated migration rollback is not established.

A version-controlled database migration mechanism is
recommended for future development.

---

### 9.10 Database Integrity Architecture

Database integrity is maintained through a combination
of database constraints, application-level validation
and relational data management.

#### 9.10.1 Database Integrity Mechanisms

| ID | Integrity Mechanism | Implementation Status |
|---|---|---|
| DIM-001 | Primary Key Constraints | Implemented |
| DIM-002 | NOT NULL Constraints | Implemented |
| DIM-003 | Foreign Key Declarations | Implemented |
| DIM-004 | Default Column Values | Implemented |
| DIM-005 | Automatic Identifier Generation | Implemented |
| DIM-006 | Application-Level Validation | Implemented |
| DIM-007 | Parameterized SQL Queries | Implemented for user-supplied values |
| DIM-008 | Explicit Foreign Key Enforcement | Not Enabled by Application |
| DIM-009 | Boolean CHECK Constraints | Not Implemented |
| DIM-010 | Score Range Constraints | Not Implemented |
| DIM-011 | Composite Uniqueness Constraints | Not Implemented |
| DIM-012 | Automatic Transaction Recovery | Not Established |

### 9.11 Database Integrity Verification

A read-only inspection of the local SQLite database
was performed using SQLite PRAGMA commands.

#### 9.11.1 Verification Results

| Verification ID | Inspection Command | Observed Result | Assessment |
|---|---|---|---|
| DIV-001 | PRAGMA integrity_check | ok | Passed |
| DIV-002 | PRAGMA foreign_key_check | No violations | Passed |
| DIV-003 | PRAGMA foreign_keys | 0 | Disabled on inspected connection |
| DIV-004 | sqlite_master inspection | Four application tables | Verified |
| DIV-005 | Explicit index inspection | No explicit indexes | Verified |

#### 9.11.2 Verification Interpretation

- The inspected local database passed SQLite's integrity check.
- No existing foreign key violations were detected.
- Foreign key enforcement was disabled on the inspected connection.
- The expected application tables were identified.
- No explicit application-defined indexes were identified.

These results represent the inspected local database
at the time of verification.

They do not establish permanent data integrity or
confirm the hosted database configuration.

### 9.12 Database Normalization Assessment

Database normalization is evaluated to identify data
redundancy, dependency issues and opportunities for
improved relational design.

#### 9.12.1 Normalization Assessment Matrix

| ID | Normalization Level | Assessment |
|---|---|---|
| DNM-001 | First Normal Form (1NF) | Atomicity concerns identified |
| DNM-002 | Second Normal Form (2NF) | Full compliance not established |
| DNM-003 | Third Normal Form (3NF) | Full compliance not established |
| DNM-004 | Boyce-Codd Normal Form (BCNF) | Not formally evaluated |

#### 9.12.2 Identified Data Redundancy

| ID | Table | Redundancy Description |
|---|---|---|
| RED-001 | quizzes | First question information duplicated from questions |
| RED-002 | quizzes | MCQ options duplicated from questions |
| RED-003 | quizzes | Correct answer duplicated from questions |
| RED-004 | attempts | Combined response summary duplicates individual answers |
| RED-005 | questions | Multiple evaluation keywords stored in one text field |

#### 9.12.3 Recommended Normalization Improvements

- Retain quiz-level metadata within the quizzes table.
- Store question-specific information exclusively in questions.
- Evaluate removal of redundant response summaries.
- Introduce a separate question options table.
- Introduce a separate evaluation keywords table.
- Introduce participant identifiers when authentication is added.
- Establish database-level relationship enforcement.
- Validate existing records before structural migration.

These recommendations are proposed architectural
improvements and have not been implemented.

---

### 9.13 Database Transaction Management

lessyouknow uses SQLite transactions to group related database
write operations and commit changes upon successful processing.

#### 9.13.1 Transaction Management Configuration

| Property | Implementation |
|---|---|
| Transaction Engine | SQLite |
| Transaction Interface | Python sqlite3 |
| Commit Mechanism | Explicit commit() |
| Connection Termination | Explicit close() |
| Explicit Rollback Handling | Not Implemented |
| Transaction Retry Mechanism | Not Implemented |
| Application-Level Connection Pooling | Not Implemented |
| Custom Database Lock Timeout | Not Configured |
| Concurrent Write Validation | Validated (Local - up to 50 concurrent users) |

#### 9.13.2 Transaction Inventory

| Transaction ID | Operation | Tables Involved |
|---|---|---|
| TXN-001 | Database Initialization | All application tables |
| TXN-002 | Schema Migration | questions |
| TXN-003 | Legacy Question Migration | quizzes, questions |
| TXN-004 | Quiz Creation | quizzes, questions |
| TXN-005 | Assessment Submission | attempts, attempt_answers |

These identifiers classify logical database operations.
They do not represent independently configured transaction
boundaries for every operation.

#### 9.13.3 Quiz Creation Transaction

1. Establish a database connection.
2. Insert the quiz record.
3. Retrieve the generated quiz identifier.
4. Insert associated question records.
5. Commit the related database changes.
6. Close the database connection.

#### 9.13.4 Assessment Submission Transaction

1. Establish a database connection.
2. Retrieve assessment information.
3. Validate and evaluate submitted responses.
4. Insert the assessment attempt.
5. Retrieve the generated attempt identifier.
6. Insert individual answer records.
7. Commit the related database changes.
8. Close the database connection.

#### 9.13.5 Transaction Management Limitations

- Explicit exception-based rollback is not implemented.
- Connection cleanup is not guaranteed during exceptions.
- Database lock recovery has not been independently tested.
- Concurrent transaction performance remains unverified.
- Automated transaction retry logic is not implemented.

### 9.14 Database Indexing Architecture

Database indexing supports efficient record retrieval,
relationship matching and query execution.

The inspected database contains integer primary keys
but no explicitly defined application indexes.

#### 9.14.1 Existing Primary Key Inventory

| ID | Table | Indexed Identifier | Implementation |
|---|---|---|---|
| PK-001 | quizzes | id | INTEGER PRIMARY KEY AUTOINCREMENT |
| PK-002 | questions | id | INTEGER PRIMARY KEY AUTOINCREMENT |
| PK-003 | attempts | id | INTEGER PRIMARY KEY AUTOINCREMENT |
| PK-004 | attempt_answers | id | INTEGER PRIMARY KEY AUTOINCREMENT |

SQLite uses these integer primary keys as aliases
for the internal row identifier (ROWID).

Separate primary key indexes are not required for
these integer primary key declarations.

#### 9.14.2 Proposed Database Indexes

| Index ID | Proposed Index Name | Table | Column |
|---|---|---|---|
| IDX-001 | idx_questions_quiz_id | questions | quiz_id |
| IDX-002 | idx_attempts_quiz_id | attempts | quiz_id |
| IDX-003 | idx_answers_attempt_id | attempt_answers | attempt_id |
| IDX-004 | idx_answers_question_id | attempt_answers | question_id |
| IDX-005 | idx_attempts_submitted_at | attempts | submitted_at |

#### 9.14.3 Expected Indexing Benefits

- Improved question retrieval efficiency.
- Faster assessment attempt lookups.
- Improved relational join performance.
- Reduced full-table scans for suitable queries.
- Improved time-based filtering capabilities.

#### 9.14.4 Indexing Considerations

Additional indexes may increase database storage
requirements and write operation overhead.

The proposed indexes have not been implemented.
Their effectiveness must be established through query
execution plan analysis and performance benchmarking.

---

### 9.15 Database Storage Architecture

lessyouknow stores application data within a file-based
SQLite database named `quiz.db`.

The database file is located in the project root directory
and is accessed using an absolute filesystem path.

#### 9.15.1 Storage Configuration

| Property | Current Implementation |
|---|---|
| Database Filename | quiz.db |
| Storage Format | SQLite Database File |
| Storage Location | Project Root Directory |
| Path Resolution | Absolute Filesystem Path |
| Local Storage | Local Filesystem |
| Hosted Storage | Render Ephemeral Filesystem |
| Git Version Control | Excluded |
| Dedicated Database Server | Not Required |
| Persistent Cloud Disk | Not Established |
| Automated Backup | Not Established |
| Database Replication | Not Implemented |
| Application-Level Database Encryption | Not Implemented |

### 9.16 Database Concurrency Architecture

SQLite supports multiple simultaneous readers while
allowing only one active write transaction at a time
for a database file.

lessyouknow establishes database connections as required
by individual application operations.

#### 9.16.1 Concurrency Configuration

| ID | Property | Current Status |
|---|---|---|
| DCC-001 | Multiple Database Connections | Supported |
| DCC-002 | Multiple Concurrent Readers | Supported by SQLite |
| DCC-003 | Simultaneous Active Writers | Limited to One |
| DCC-004 | Application-Level Connection Pooling | Not Implemented |
| DCC-005 | Custom Lock Timeout | Not Configured |
| DCC-006 | Explicit Write Retry Logic | Not Implemented |
| DCC-007 | Explicit WAL Mode Configuration | Not Implemented |
| DCC-008 | Concurrent Submission Testing | Validated (Local - up to 50 concurrent users) |
| DCC-009 | Maximum Concurrent User Capacity | Not Established |
| DCC-010 | Peak Database Throughput | Not Measured |

#### 9.16.2 Potential Concurrency Risks

- Database write contention.
- Increased assessment submission latency.
- Database locking errors.
- Delayed transaction completion.
- Increased response times during peak usage.
- Reduced application responsiveness under heavy workloads.

These represent potential technical risks rather than
confirmed production failures.

#### 9.16.3 Proposed Concurrency Improvements

- Conduct controlled simultaneous submission testing.
- Evaluate SQLite Write-Ahead Logging (WAL) mode.
- Evaluate configurable database busy timeouts.
- Introduce bounded transaction retry mechanisms.
- Minimize write transaction duration.
- Evaluate migration to PostgreSQL for larger workloads.

Detailed concurrency requirements are documented
in Section 19.

### 9.17 Database Persistence Assessment

#### 9.17.1 Environment-Based Persistence

| Environment | Storage Type | Persistence Status |
|---|---|---|
| Local Development | Local Filesystem | Retained while database file exists |
| Automated Testing | Temporary Filesystem | Removed during test cleanup |
| Continuous Integration | Temporary Runner Filesystem | Not retained by default |
| Hosted Deployment | Ephemeral Filesystem | Not Guaranteed |
| Proposed Production | Persistent Database Service | Planned |

#### 9.17.2 Hosted Storage Limitations

The current hosted prototype uses SQLite within the
Render service filesystem.

Application data may be lost during:

- Service restarts.
- Application redeployments.
- Service instance replacements.
- Service spin-down and subsequent startup.
- Filesystem replacement events.

#### 9.17.3 Recommended Persistence Strategy

A production-ready implementation should provide:

- Persistent database storage.
- Scheduled database backups.
- Verified database restoration procedures.
- Controlled database migration.
- Data retention policies.
- Restricted database access.
- Database availability monitoring.

The current hosted deployment is intended for prototype
demonstration and should not be treated as permanent
storage for real assessment records.

---

### 9.18 Database Technical Limitations

| ID | Limitation | Potential Impact |
|---|---|---|
| DBL-001 | Ephemeral hosted storage | Potential loss of assessment records |
| DBL-002 | Single-writer database architecture | Write contention during simultaneous submissions |
| DBL-003 | Foreign key enforcement not explicitly enabled | Potential orphan records |
| DBL-004 | Absence of explicit secondary indexes | Reduced query efficiency at scale |
| DBL-005 | Redundant question information | Potential data inconsistency |
| DBL-006 | Combined response summaries | Increased data redundancy |
| DBL-007 | Unversioned schema migrations | Increased migration complexity |
| DBL-008 | Limited transaction recovery | Reduced failure recovery capability |
| DBL-009 | Absence of automated backups | Potential unrecoverable data loss |
| DBL-010 | Absence of database replication | Limited fault tolerance |
| DBL-011 | Unverified concurrent performance | Unknown operational capacity |
| DBL-012 | Limited database-level constraints | Increased dependency on application validation |
| DBL-013 | Unverified restoration procedures | Unknown recovery readiness |
| DBL-014 | Absence of database performance monitoring | Reduced operational visibility |

### 9.19 Recommended Database Improvements

| ID | Recommendation | Proposed Priority |
|---|---|---|
| DBI-001 | Establish persistent database storage | Critical |
| DBI-002 | Implement automated database backups | Critical |
| DBI-003 | Enable foreign key enforcement | High |
| DBI-004 | Implement explicit transaction rollback | High |
| DBI-005 | Establish reliable connection cleanup | High |
| DBI-006 | Conduct concurrent database testing | High |
| DBI-007 | Validate database restoration procedures | High |
| DBI-008 | Introduce database CHECK constraints | High |
| DBI-009 | Introduce composite uniqueness constraints | High |
| DBI-010 | Establish version-controlled schema migrations | Medium |
| DBI-011 | Evaluate secondary database indexes | Medium |
| DBI-012 | Improve database normalization | Medium |
| DBI-013 | Evaluate PostgreSQL migration | Medium |
| DBI-014 | Introduce database performance monitoring | Medium |
| DBI-015 | Establish data retention policies | Medium |

These recommendations and priorities represent proposed
technical improvements and have not received formal approval.

### 9.20 Database Architecture Summary

| Architectural Property | Current Status |
|---|---|
| Relational Database Architecture | Implemented |
| Automatic Database Initialization | Implemented |
| Application Tables | 4 |
| Application Table Columns | 30 |
| Primary Keys | 4 |
| Declared Foreign Keys | 4 |
| Explicit Secondary Indexes | 0 |
| Parameterized SQL Operations | Implemented for user-supplied values |
| Conditional Schema Migration | Implemented |
| Legacy Data Migration | Implemented |
| Local Database Integrity Check | Passed |
| Local Foreign Key Violation Check | Passed |
| Explicit Foreign Key Enforcement | Not Implemented |
| Database Normalization | Further Improvement Required |
| Transaction Management | Partially Implemented |
| Persistent Hosted Storage | Not Established |
| Automated Backup | Not Established |
| Concurrent Performance | Validated (Local - up to 50 concurrent users) |
| Production Readiness | Not Established |

The SQLite database architecture supports the primary
functional requirements of the lessyouknow prototype.

The database provides structured storage for quizzes,
questions, assessment attempts and individual responses.

Further improvements in persistence, referential integrity,
transaction recovery, normalization, indexing and concurrent
performance are required before production deployment.

---

## 10. Database Schema and Data Dictionary

### 10.1 Overview

This section documents the physical database schema,
table definitions, column properties, data types,
constraints, default values and relationships implemented
within the lessyouknow application.

The schema specifications are based on the inspected
backend source code and local SQLite database structure.

### 10.2 Database Schema Inventory

| Table ID | Table Name | Columns | Primary Keys | Foreign Keys |
|---|---|---:|---:|---:|
| DB-001 | quizzes | 8 | 1 | 0 |
| DB-002 | questions | 11 | 1 | 1 |
| DB-003 | attempts | 6 | 1 | 1 |
| DB-004 | attempt_answers | 5 | 1 | 2 |
| | **Total** | **30** | **4** | **4** |

### 10.3 Data Dictionary Conventions

#### 10.3.1 Constraint Abbreviations

| Abbreviation | Definition |
|---|---|
| PK | Primary Key |
| FK | Foreign Key |
| NN | NOT NULL |
| AI | AUTOINCREMENT |
| UQ | UNIQUE |
| DF | DEFAULT |
| CK | CHECK |
| NULL | Absence of a stored value |

#### 10.3.2 Database Data Types

| Type ID | Data Type | Purpose |
|---|---|---|
| DT-001 | INTEGER | Identifiers, scores and correctness indicators |
| DT-002 | TEXT | Questions, answers, titles, names and timestamps |

SQLite uses a dynamic typing system with column type
affinity. The declared data types do not independently
enforce every application-level validation requirement.

#### 10.3.3 Data Dictionary Attributes

| Attribute | Description |
|---|---|
| Column ID | Unique documentation reference |
| Column Name | Physical database column name |
| Data Type | Declared SQLite column type |
| Constraint | Database-level restriction |
| Nullable | Whether NULL values are permitted |
| Default Value | Value assigned when omitted during insertion |
| Description | Functional purpose of the column |

#### 10.3.4 Naming Conventions

| Property | Convention |
|---|---|
| Table Naming | Lowercase plural names |
| Column Naming | Lowercase snake_case |
| Primary Key Naming | id |
| Foreign Key Naming | Referenced entity followed by _id |
| Boolean Representation | Integer values 0 and 1 by application convention |
| Timestamp Storage | TEXT using SQLite CURRENT_TIMESTAMP |
| Identifier Generation | INTEGER PRIMARY KEY AUTOINCREMENT |

#### 10.3.5 Schema Reference Classification

The following principles apply throughout this section:

- Physical column names match the inspected implementation.
- Database constraints are distinguished from application rules.
- Default values reflect declared schema definitions.
- Proposed enhancements are identified separately.
- Application-level field limits are not represented as
  database-enforced restrictions unless explicitly declared.
- Foreign key declarations do not independently establish
  active foreign key enforcement in SQLite.

---

### 10.4 Table DB-001 — quizzes

#### 10.4.1 Table Overview

| Property | Specification |
|---|---|
| Table ID | DB-001 |
| Table Name | quizzes |
| Entity Type | Assessment Master |
| Total Columns | 8 |
| Primary Key | id |
| Foreign Keys | None |
| Referencing Tables | questions, attempts |
| Identifier Generation | AUTOINCREMENT |
| Primary Responsibility | Store quiz titles and legacy question information |

#### 10.4.2 SQL Schema Definition

```sql
CREATE TABLE IF NOT EXISTS quizzes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    question TEXT NOT NULL,
    option_a TEXT NOT NULL,
    option_b TEXT NOT NULL,
    option_c TEXT NOT NULL,
    option_d TEXT NOT NULL,
    correct_answer TEXT NOT NULL
);
```

#### 10.4.3 Column Data Dictionary

| Column ID | Column Name | Data Type | Constraints | Nullable | Default |
|---|---|---|---|---|---|
| COL-001 | id | INTEGER | PK, AI | No | Auto-generated |
| COL-002 | title | TEXT | NN | No | None |
| COL-003 | question | TEXT | NN | No | None |
| COL-004 | option_a | TEXT | NN | No | None |
| COL-005 | option_b | TEXT | NN | No | None |
| COL-006 | option_c | TEXT | NN | No | None |
| COL-007 | option_d | TEXT | NN | No | None |
| COL-008 | correct_answer | TEXT | NN | No | None |

#### 10.4.4 Column Functional Descriptions

| Column ID | Description |
|---|---|
| COL-001 | Unique identifier assigned to each quiz |
| COL-002 | User-defined assessment title |
| COL-003 | First question retained for legacy compatibility |
| COL-004 | First question's option A |
| COL-005 | First question's option B |
| COL-006 | First question's option C |
| COL-007 | First question's option D |
| COL-008 | Correct option identifier for the first MCQ |

#### 10.4.5 Application-Level Validation Rules

| Rule ID | Field | Validation Rule |
|---|---|---|
| QVR-001 | title | Mandatory and non-blank |
| QVR-002 | title | Maximum 120 characters |
| QVR-003 | question | Maximum 1,000 characters |
| QVR-004 | option_a | Maximum 300 characters |
| QVR-005 | option_b | Maximum 300 characters |
| QVR-006 | option_c | Maximum 300 characters |
| QVR-007 | option_d | Maximum 300 characters |
| QVR-008 | correct_answer | A, B, C or D for MCQs |

For theoretical questions, the associated option fields
and correct answer field are populated with empty strings.

These validation rules are implemented primarily through
application logic rather than database CHECK constraints.

#### 10.4.6 Illustrative Record

| Column | Example Value |
|---|---|
| id | 1 |
| title | Python Basics |
| question | Which keyword defines a function in Python? |
| option_a | def |
| option_b | function |
| option_c | define |
| option_d | func |
| correct_answer | A |

The above record is illustrative and does not represent
a verified database record.

#### 10.4.7 Table Relationships

| Relationship ID | Referencing Table | Referencing Column | Referenced Column |
|---|---|---|---|
| REL-001 | questions | quiz_id | quizzes.id |
| REL-002 | attempts | quiz_id | quizzes.id |

#### 10.4.8 Identified Schema Limitation

The quizzes table retains first-question information
for compatibility with the earlier database structure.

The same question information is also stored within
the questions table, introducing data redundancy.

Future normalization should separate quiz-level metadata
from question-level information after validating legacy
data migration requirements.

---

### 10.5 Table DB-002 — questions

#### 10.5.1 Table Overview

| Property | Specification |
|---|---|
| Table ID | DB-002 |
| Table Name | questions |
| Entity Type | Assessment Question |
| Total Columns | 11 |
| Primary Key | id |
| Foreign Key | quiz_id |
| Referenced Table | quizzes |
| Referencing Table | attempt_answers |
| Identifier Generation | AUTOINCREMENT |
| Primary Responsibility | Store assessment questions and evaluation criteria |

#### 10.5.2 SQL Schema Definition

```sql
CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    quiz_id INTEGER NOT NULL,
    question TEXT NOT NULL,
    option_a TEXT NOT NULL,
    option_b TEXT NOT NULL,
    option_c TEXT NOT NULL,
    option_d TEXT NOT NULL,
    correct_answer TEXT NOT NULL,
    question_type TEXT NOT NULL DEFAULT 'mcq',
    expected_answer TEXT DEFAULT '',
    keywords TEXT DEFAULT '',
    FOREIGN KEY (quiz_id) REFERENCES quizzes(id)
);
```

#### 10.5.3 Column Data Dictionary

| Column ID | Column Name | Data Type | Constraints | Nullable | Default |
|---|---|---|---|---|---|
| COL-009 | id | INTEGER | PK, AI | No | Auto-generated |
| COL-010 | quiz_id | INTEGER | FK, NN | No | None |
| COL-011 | question | TEXT | NN | No | None |
| COL-012 | option_a | TEXT | NN | No | None |
| COL-013 | option_b | TEXT | NN | No | None |
| COL-014 | option_c | TEXT | NN | No | None |
| COL-015 | option_d | TEXT | NN | No | None |
| COL-016 | correct_answer | TEXT | NN | No | None |
| COL-017 | question_type | TEXT | NN, DF | No | mcq |
| COL-018 | expected_answer | TEXT | DF | Yes | Empty String |
| COL-019 | keywords | TEXT | DF | Yes | Empty String |

#### 10.5.4 Column Functional Descriptions

| Column ID | Description |
|---|---|
| COL-009 | Unique identifier assigned to each question |
| COL-010 | Identifier of the associated quiz |
| COL-011 | Assessment question content |
| COL-012 | First multiple-choice option |
| COL-013 | Second multiple-choice option |
| COL-014 | Third multiple-choice option |
| COL-015 | Fourth multiple-choice option |
| COL-016 | Correct MCQ option identifier |
| COL-017 | Classification of the question type |
| COL-018 | Reference answer for theoretical questions |
| COL-019 | Comma-separated keywords used for theoretical evaluation |

#### 10.5.5 Application-Level Validation Rules

| Rule ID | Field | Validation Rule |
|---|---|---|
| QSV-001 | quiz_id | Associated with a created quiz |
| QSV-002 | question | Non-blank for stored questions |
| QSV-003 | question | Maximum 1,000 characters |
| QSV-004 | option_a | Maximum 300 characters |
| QSV-005 | option_b | Maximum 300 characters |
| QSV-006 | option_c | Maximum 300 characters |
| QSV-007 | option_d | Maximum 300 characters |
| QSV-008 | MCQ Options | Four non-blank distinct options |
| QSV-009 | correct_answer | A, B, C or D for MCQs |
| QSV-010 | question_type | mcq or theory |
| QSV-011 | expected_answer | Mandatory for theoretical questions |
| QSV-012 | expected_answer | Maximum 5,000 characters |
| QSV-013 | keywords | Mandatory for theoretical questions |
| QSV-014 | keywords | Maximum 500 characters |
| QSV-015 | keywords | Duplicate keywords removed during creation |

#### 10.5.6 Question Type Field Applicability

| Field | Multiple Choice | Theoretical |
|---|---|---|
| quiz_id | Required | Required |
| question | Required | Required |
| option_a | Required | Empty String |
| option_b | Required | Empty String |
| option_c | Required | Empty String |
| option_d | Required | Empty String |
| correct_answer | Required | Empty String |
| question_type | mcq | theory |
| expected_answer | Not Required | Required |
| keywords | Not Required | Required |

#### 10.5.7 Illustrative Records

| Column | MCQ Example | Theoretical Example |
|---|---|---|
| id | 1 | 2 |
| quiz_id | 1 | 1 |
| question | Which keyword defines a function in Python? | Explain Python. |
| option_a | def | Empty String |
| option_b | function | Empty String |
| option_c | define | Empty String |
| option_d | func | Empty String |
| correct_answer | A | Empty String |
| question_type | mcq | theory |
| expected_answer | Empty String | Python is a high-level interpreted programming language. |
| keywords | Empty String | python, high-level, interpreted, programming language |

These records are illustrative and do not represent
verified database records.

#### 10.5.8 Table Relationships

| Relationship ID | Related Table | Relationship | Foreign Key |
|---|---|---|---|
| REL-001 | quizzes | Many-to-One | questions.quiz_id |
| REL-004 | attempt_answers | One-to-Many | attempt_answers.question_id |

#### 10.5.9 Identified Schema Limitations

- Question types are not restricted through CHECK constraints.
- MCQ option uniqueness is enforced through application logic.
- Evaluation keywords are stored as comma-separated text.
- Question-specific marks cannot be configured independently.
- Explicit question ordering columns are not implemented.
- Foreign key enforcement is not explicitly enabled.
- Question type-specific mandatory fields are not enforced
  through database-level constraints.

Future schema improvements should strengthen database-level
validation and support more flexible assessment structures.

---

### 10.6 Table DB-003 — attempts

#### 10.6.1 Table Overview

| Property | Specification |
|---|---|
| Table ID | DB-003 |
| Table Name | attempts |
| Entity Type | Assessment Attempt |
| Total Columns | 6 |
| Primary Key | id |
| Foreign Key | quiz_id |
| Referenced Table | quizzes |
| Referencing Table | attempt_answers |
| Identifier Generation | AUTOINCREMENT |
| Primary Responsibility | Store participant submissions and assessment scores |

#### 10.6.2 SQL Schema Definition

```sql
CREATE TABLE IF NOT EXISTS attempts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    quiz_id INTEGER NOT NULL,
    student_name TEXT NOT NULL,
    selected_answer TEXT NOT NULL,
    score INTEGER NOT NULL,
    submitted_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (quiz_id) REFERENCES quizzes(id)
);
```

#### 10.6.3 Column Data Dictionary

| Column ID | Column Name | Data Type | Constraints | Nullable | Default |
|---|---|---|---|---|---|
| COL-020 | id | INTEGER | PK, AI | No | Auto-generated |
| COL-021 | quiz_id | INTEGER | FK, NN | No | None |
| COL-022 | student_name | TEXT | NN | No | None |
| COL-023 | selected_answer | TEXT | NN | No | None |
| COL-024 | score | INTEGER | NN | No | None |
| COL-025 | submitted_at | TEXT | DF | Yes | CURRENT_TIMESTAMP |

#### 10.6.4 Column Functional Descriptions

| Column ID | Description |
|---|---|
| COL-020 | Unique identifier assigned to each assessment attempt |
| COL-021 | Identifier of the associated quiz |
| COL-022 | Name entered by the assessment participant |
| COL-023 | Combined textual summary of submitted responses |
| COL-024 | Total marks obtained by the participant |
| COL-025 | Automatically generated assessment submission timestamp |

#### 10.6.5 Application-Level Validation Rules

| Rule ID | Field | Validation Rule |
|---|---|---|
| ATV-001 | quiz_id | Must reference an available quiz |
| ATV-002 | student_name | Mandatory and non-blank |
| ATV-003 | student_name | Maximum 100 characters |
| ATV-004 | student_name | Leading and trailing whitespace removed |
| ATV-005 | selected_answer | Generated from validated participant responses |
| ATV-006 | score | Calculated automatically by the backend |
| ATV-007 | score | Minimum calculated value of zero |
| ATV-008 | score | Maximum calculated value equals question count |
| ATV-009 | submitted_at | Generated automatically during insertion |

#### 10.6.6 Timestamp Management

| Property | Implementation |
|---|---|
| Timestamp Field | submitted_at |
| Storage Data Type | TEXT |
| Default Value | CURRENT_TIMESTAMP |
| Default Storage Time Zone | UTC |
| Reporting Time Zone | Indian Standard Time |
| Time Zone Offset | UTC +05:30 |
| Conversion Offset | 330 minutes |
| Display Format | DD/MM/YYYY HH:MM IST |
| Conversion Method | SQLite date and time functions |

The original submission timestamp is retained in UTC.
The reporting queries convert supported timestamps into
Indian Standard Time during retrieval.

#### 10.6.7 Illustrative Record

| Column | Example Value |
|---|---|
| id | 1 |
| quiz_id | 1 |
| student_name | Sample Student |
| selected_answer | A \| Python is an interpreted programming language. |
| score | 2 |
| submitted_at | 2026-12-23 05:30:00 |

The corresponding IST display timestamp would be
23/12/2026 11:00 IST.

The above record is illustrative and does not represent
a verified participant submission.

#### 10.6.8 Table Relationships

| Relationship ID | Related Table | Relationship | Foreign Key |
|---|---|---|---|
| REL-002 | quizzes | Many-to-One | attempts.quiz_id |
| REL-003 | attempt_answers | One-to-Many | attempt_answers.attempt_id |

#### 10.6.9 Identified Schema Limitations

- Participant identity is represented through names only.
- Authenticated participant identifiers are not implemented.
- Duplicate independent submissions are not restricted.
- Score range restrictions are not enforced through CHECK constraints.
- Maximum obtainable marks are not stored independently.
- Combined response summaries introduce data redundancy.
- Submission timestamps permit explicit NULL values.
- Assessment completion duration is not recorded.

Future schema improvements should support authenticated
participant identities, submission integrity and independent
historical score preservation.

---

### 10.7 Table DB-004 — attempt_answers

#### 10.7.1 Table Overview

| Property | Specification |
|---|---|
| Table ID | DB-004 |
| Table Name | attempt_answers |
| Entity Type | Individual Assessment Response |
| Total Columns | 5 |
| Primary Key | id |
| Foreign Keys | attempt_id, question_id |
| Referenced Tables | attempts, questions |
| Referencing Tables | None |
| Identifier Generation | AUTOINCREMENT |
| Primary Responsibility | Store individual responses and evaluation outcomes |

#### 10.7.2 SQL Schema Definition

```sql
CREATE TABLE IF NOT EXISTS attempt_answers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    attempt_id INTEGER NOT NULL,
    question_id INTEGER NOT NULL,
    selected_answer TEXT NOT NULL,
    is_correct INTEGER NOT NULL,
    FOREIGN KEY (attempt_id) REFERENCES attempts(id),
    FOREIGN KEY (question_id) REFERENCES questions(id)
);
```

#### 10.7.3 Column Data Dictionary

| Column ID | Column Name | Data Type | Constraints | Nullable | Default |
|---|---|---|---|---|---|
| COL-026 | id | INTEGER | PK, AI | No | Auto-generated |
| COL-027 | attempt_id | INTEGER | FK, NN | No | None |
| COL-028 | question_id | INTEGER | FK, NN | No | None |
| COL-029 | selected_answer | TEXT | NN | No | None |
| COL-030 | is_correct | INTEGER | NN | No | None |

#### 10.7.4 Column Functional Descriptions

| Column ID | Description |
|---|---|
| COL-026 | Unique identifier assigned to each recorded response |
| COL-027 | Identifier of the associated assessment attempt |
| COL-028 | Identifier of the corresponding assessment question |
| COL-029 | Individual answer submitted by the participant |
| COL-030 | Integer representation of the evaluation outcome |

#### 10.7.5 Application-Level Validation Rules

| Rule ID | Field | Validation Rule |
|---|---|---|
| AAV-001 | attempt_id | Generated from the associated assessment attempt |
| AAV-002 | question_id | Retrieved from the associated quiz questions |
| AAV-003 | selected_answer | Mandatory for every assessment question |
| AAV-004 | selected_answer | Valid option identifier for MCQs |
| AAV-005 | selected_answer | Non-blank response for theoretical questions |
| AAV-006 | selected_answer | Maximum 5,000 characters per submitted answer |
| AAV-007 | is_correct | Automatically calculated by the evaluation logic |
| AAV-008 | is_correct | Application-generated value of zero or one |

#### 10.7.6 Correctness Indicator Classification

| Stored Value | Interpretation | Awarded Marks |
|---|---|---:|
| 0 | Incorrect Response | 0 |
| 1 | Correct Response | 1 |

The application uses integer values to represent
Boolean evaluation outcomes.

The database does not currently enforce these values
through a CHECK constraint.

#### 10.7.7 Illustrative Records

| Column | MCQ Response | Theoretical Response |
|---|---|---|
| id | 1 | 2 |
| attempt_id | 1 | 1 |
| question_id | 1 | 2 |
| selected_answer | A | Python is an interpreted programming language. |
| is_correct | 1 | 1 |

These illustrative records correspond to the sample
assessment attempt described in Section 10.6.7.

They do not represent verified participant submissions.

#### 10.7.8 Table Relationships

| Relationship ID | Related Table | Relationship | Foreign Key |
|---|---|---|---|
| REL-003 | attempts | Many-to-One | attempt_answers.attempt_id |
| REL-004 | questions | Many-to-One | attempt_answers.question_id |

#### 10.7.9 Identified Schema Limitations

- No composite uniqueness constraint exists for attempt_id
  and question_id.
- Correctness values are not restricted through CHECK constraints.
- Individual awarded marks are not stored independently.
- Evaluation explanations are not recorded.
- Keyword matching percentages are not retained.
- Individual response timestamps are not recorded.
- Manual evaluation overrides are not supported.
- Foreign key enforcement is not explicitly enabled.

Future schema improvements should support stronger
response integrity, detailed evaluation feedback and
configurable question-level scoring.

---

### 10.8 Database Constraint Inventory

The database schema incorporates primary keys, foreign
key declarations, mandatory fields, default values and
automatic identifier generation.

#### 10.8.1 Primary Key Constraints

| Constraint ID | Table | Column | Data Type | Generation |
|---|---|---|---|---|
| PK-001 | quizzes | id | INTEGER | AUTOINCREMENT |
| PK-002 | questions | id | INTEGER | AUTOINCREMENT |
| PK-003 | attempts | id | INTEGER | AUTOINCREMENT |
| PK-004 | attempt_answers | id | INTEGER | AUTOINCREMENT |

#### 10.8.2 Foreign Key Constraints

| Constraint ID | Table | Foreign Key | Referenced Table | Referenced Column |
|---|---|---|---|---|
| FK-001 | questions | quiz_id | quizzes | id |
| FK-002 | attempts | quiz_id | quizzes | id |
| FK-003 | attempt_answers | attempt_id | attempts | id |
| FK-004 | attempt_answers | question_id | questions | id |

All four foreign key relationships are declared within
the database schema.

Explicit foreign key enforcement is not enabled by the
current application connection function.

#### 10.8.3 Default Value Constraints

| Constraint ID | Table | Column | Default Value |
|---|---|---|---|
| DF-001 | questions | question_type | mcq |
| DF-002 | questions | expected_answer | Empty String |
| DF-003 | questions | keywords | Empty String |
| DF-004 | attempts | submitted_at | CURRENT_TIMESTAMP |

#### 10.8.4 Column Nullability Summary

| Table | Total Columns | Non-Nullable Columns | Nullable Columns |
|---|---:|---:|---:|
| quizzes | 8 | 8 | 0 |
| questions | 11 | 9 | 2 |
| attempts | 6 | 5 | 1 |
| attempt_answers | 5 | 5 | 0 |
| **Total** | **30** | **27** | **3** |

Non-nullable column counts include INTEGER PRIMARY KEY
columns whose stored identifiers cannot be NULL.

### 10.9 Data Integrity Rules

| Rule ID | Integrity Requirement | Enforcement Mechanism |
|---|---|---|
| DIR-DB-001 | Unique quiz identifiers | Primary Key |
| DIR-DB-002 | Unique question identifiers | Primary Key |
| DIR-DB-003 | Unique attempt identifiers | Primary Key |
| DIR-DB-004 | Unique response identifiers | Primary Key |
| DIR-DB-005 | Mandatory quiz titles | Database and Application |
| DIR-DB-006 | Mandatory question content | Database and Application |
| DIR-DB-007 | Valid question type | Application |
| DIR-DB-008 | Distinct MCQ options | Application |
| DIR-DB-009 | Valid correct answer | Application |
| DIR-DB-010 | Mandatory theoretical keywords | Application |
| DIR-DB-011 | Mandatory participant name | Database and Application |
| DIR-DB-012 | Valid assessment score range | Application |
| DIR-DB-013 | Valid correctness indicator | Application |
| DIR-DB-014 | Automatic submission timestamp | Database Default |
| DIR-DB-015 | Valid relational references | Application and declared foreign keys |
| DIR-DB-016 | One response per question per attempt | Application workflow only |

### 10.10 Proposed Database Constraints

| Proposal ID | Proposed Constraint | Purpose |
|---|---|---|
| DCP-001 | CHECK question_type IN ('mcq', 'theory') | Restrict question types |
| DCP-002 | CHECK is_correct IN (0, 1) | Restrict correctness values |
| DCP-003 | CHECK score >= 0 | Prevent negative scores |
| DCP-004 | UNIQUE (attempt_id, question_id) | Prevent duplicate question responses |
| DCP-005 | NOT NULL submitted_at | Prevent missing submission timestamps |
| DCP-006 | Enable foreign key enforcement | Maintain referential integrity |
| DCP-007 | Non-blank title constraint | Prevent empty assessment titles |
| DCP-008 | Non-blank participant name constraint | Prevent empty participant names |
| DCP-009 | Non-blank question constraint | Prevent empty question content |

These proposed constraints have not been implemented.

Existing data compatibility and migration requirements
must be evaluated before applying structural changes.

---

### 10.11 Database Schema Summary

| Schema Property | Total |
|---|---:|
| Application Tables | 4 |
| Application Columns | 30 |
| INTEGER Columns | 10 |
| TEXT Columns | 20 |
| Primary Keys | 4 |
| Declared Foreign Keys | 4 |
| AUTOINCREMENT Columns | 4 |
| Non-Nullable Columns | 27 |
| Nullable Columns | 3 |
| Explicit Default Values | 4 |
| Explicit Secondary Indexes | 0 |
| Explicit CHECK Constraints | 0 |
| Composite Unique Constraints | 0 |
| Declared Table Relationships | 4 |

### 10.12 Schema Documentation Status

| Documentation Component | Status |
|---|---|
| Table Definitions | Documented |
| SQL Schema Definitions | Documented |
| Column Data Dictionary | Documented |
| Primary Key Inventory | Documented |
| Foreign Key Inventory | Documented |
| Default Value Inventory | Documented |
| Column Nullability | Documented |
| Application Validation Rules | Documented |
| Data Integrity Rules | Documented |
| Illustrative Records | Documented |
| Schema Limitations | Documented |
| Proposed Constraints | Documented |
| Independent Technical Review | Pending |

### 10.13 Conclusion

The lessyouknow database schema consists of four application
tables containing thirty columns and four declared
relational references.

The schema supports quiz creation, question management,
assessment participation, automated evaluation, response
recording and historical result retrieval.

The documented schema reflects the inspected prototype
implementation rather than a proposed production schema.

Database-level constraint improvements, persistent storage
and migration management remain areas for future development.

---

## 11. Application Routes and HTTP Methods

### 11.1 Overview

lessyouknow uses Flask's routing mechanism to associate HTTP
requests with backend functions responsible for processing
user interactions and generating responses.

Application routes are defined within `app/project.py`
using Flask route decorators.

The application primarily follows a server-side rendered
architecture using HTML templates and form-based requests.

### 11.2 Application Route Inventory

| Route ID | URL Pattern | HTTP Method | Backend Function |
|---|---|---|---|
| RT-001 | `/` | GET | home() |
| RT-002 | `/quiz` | GET | quiz() |
| RT-003 | `/submit` | POST | submit() |
| RT-004 | `/create` | GET, POST | create() |
| RT-005 | `/quizzes` | GET | quiz_list() |
| RT-006 | `/take/<int:quiz_id>` | GET | take_quiz() |
| RT-007 | `/submit-created/<int:quiz_id>` | POST | submit_created_quiz() |
| RT-008 | `/results` | GET | view_results() |
| RT-009 | `/attempt/<int:attempt_id>` | GET | attempt_detail() |
| RT-010 | `/dashboard` | GET | teacher_dashboard() |

### 11.3 Route Functional Classification

| Route ID | Functional Category | Primary Responsibility |
|---|---|---|
| RT-001 | Navigation | Display application homepage |
| RT-002 | Legacy Assessment | Display predefined sample quiz |
| RT-003 | Legacy Evaluation | Evaluate predefined sample quiz |
| RT-004 | Quiz Management | Display and process quiz creation |
| RT-005 | Quiz Management | Retrieve available quizzes |
| RT-006 | Assessment Participation | Display selected assessment |
| RT-007 | Assessment Evaluation | Evaluate and record submitted answers |
| RT-008 | Result Management | Retrieve assessment attempts |
| RT-009 | Detailed Reporting | Retrieve individual assessment reports |
| RT-010 | Analytics | Generate dashboard statistics |

### 11.4 HTTP Method Distribution

| Classification | Total |
|---|---:|
| Application Routes | 10 |
| GET-only Routes | 7 |
| POST-only Routes | 2 |
| Combined GET and POST Routes | 1 |
| Routes Supporting GET | 8 |
| Routes Supporting POST | 3 |
| Routes with Dynamic URL Parameters | 3 |
| Routes without Dynamic URL Parameters | 7 |
| Legacy Routes | 2 |
| Non-Legacy Routes | 8 |

The above classification excludes Flask's automatically
managed static file route and automatically supported
HTTP methods such as HEAD and OPTIONS.

### 11.5 HTTP Method Specifications

| HTTP Method | Purpose | Implementation Status |
|---|---|---|
| GET | Retrieve application pages and assessment information | Implemented |
| POST | Submit assessment data and create quizzes | Implemented |
| PUT | Replace existing resources | Not Implemented |
| PATCH | Partially update existing resources | Not Implemented |
| DELETE | Remove existing resources | Not Implemented |
| HEAD | Retrieve response headers where automatically supported | Framework Managed |
| OPTIONS | Identify supported HTTP methods | Framework Managed |

---

### 11.6 Route RT-001 — Application Homepage

#### 11.6.1 Route Specification

| Property | Specification |
|---|---|
| Route ID | RT-001 |
| Endpoint | `/` |
| HTTP Method | GET |
| Backend Function | home() |
| Source File | app/project.py |
| Response Template | index.html |
| Request Parameters | None |
| Database Access | Not Required |
| Authentication | Not Enforced |
| Successful Response | HTTP 200 OK |

#### 11.6.2 Processing Workflow

1. Receive the homepage request.
2. Resolve the request through Flask routing.
3. Execute the home() function.
4. Render the index.html template.
5. Return the generated HTML response.

#### 11.6.3 Functional Responsibilities

- Display application branding.
- Present platform features.
- Provide quiz creation navigation.
- Provide access to the quiz library.
- Provide access to assessment results and analytics.

### 11.7 Route RT-002 — Legacy Sample Quiz

#### 11.7.1 Route Specification

| Property | Specification |
|---|---|
| Route ID | RT-002 |
| Endpoint | `/quiz` |
| HTTP Method | GET |
| Backend Function | quiz() |
| Source File | app/project.py |
| Response Template | quiz.html |
| Request Parameters | None |
| Database Access | Not Required |
| Authentication | Not Enforced |
| Successful Response | HTTP 200 OK |
| Classification | Legacy Route |

#### 11.7.2 Processing Workflow

1. Receive the sample quiz request.
2. Resolve the associated Flask route.
3. Execute the quiz() function.
4. Render the predefined quiz template.
5. Return the generated assessment page.

#### 11.7.3 Technical Limitations

- Assessment questions are predefined.
- Dynamic quiz retrieval is not supported.
- Database-backed question management is not used.
- The route operates independently of the primary
  assessment workflow.

### 11.8 Route RT-003 — Legacy Quiz Submission

#### 11.8.1 Route Specification

| Property | Specification |
|---|---|
| Route ID | RT-003 |
| Endpoint | `/submit` |
| HTTP Method | POST |
| Backend Function | submit() |
| Source File | app/project.py |
| Response Template | result.html |
| Request Format | HTML Form Data |
| Database Access | Not Required |
| Authentication | Not Enforced |
| Maximum Score | 2 |
| Successful Response | HTTP 200 OK |
| Classification | Legacy Route |

#### 11.8.2 Request Parameters

| Parameter | Data Type | Description |
|---|---|---|
| q1 | String | Selected answer for Question 1 |
| q2 | String | Selected answer for Question 2 |

#### 11.8.3 Evaluation Rules

| Question | Expected Answer | Maximum Marks |
|---|---|---:|
| q1 | A | 1 |
| q2 | B | 1 |
| Total | — | 2 |

#### 11.8.4 Processing Workflow

1. Receive submitted form data.
2. Initialize the assessment score.
3. Retrieve the submitted answers.
4. Compare responses against predefined answers.
5. Increment the score for each correct response.
6. Render the result.html template.
7. Return the calculated assessment result.

#### 11.8.5 Technical Limitations

- Correct answers are hardcoded.
- Assessment attempts are not stored.
- Individual responses are not retained.
- Dynamic assessment evaluation is not supported.
- Submission results are excluded from dashboard analytics.

The database-backed assessment workflow provides the
primary assessment functionality of lessyouknow.

---

### 11.9 Route RT-004 — Quiz Creation

#### 11.9.1 Route Specification

| Property | Specification |
|---|---|
| Route ID | RT-004 |
| Endpoint | `/create` |
| HTTP Methods | GET, POST |
| Backend Function | create() |
| Source File | app/project.py |
| GET Response Template | create.html |
| POST Response | Inline success response |
| Request Format | HTML Form Data |
| Database Access | Required for successful creation |
| Database Tables | quizzes, questions |
| Authentication | Required — shared teacher |
| Minimum Questions | 1 |
| Maximum Processed Questions | 5 |

#### 11.9.2 Supported HTTP Operations

| HTTP Method | Responsibility |
|---|---|
| GET | Display the quiz creation interface |
| POST | Validate and store quiz information |

#### 11.9.3 Request Parameters

The placeholder `{n}` represents a question slot
number ranging from 1 to 5.

| Parameter | Data Type | Requirement |
|---|---|---|
| title | String | Mandatory |
| question_{n} | String | Required for each included question |
| question_type_{n} | String | Defaults to mcq |
| option_a_{n} | String | Mandatory for MCQs |
| option_b_{n} | String | Mandatory for MCQs |
| option_c_{n} | String | Mandatory for MCQs |
| option_d_{n} | String | Mandatory for MCQs |
| correct_answer_{n} | String | Mandatory for MCQs |
| expected_answer_{n} | String | Mandatory for theoretical questions |
| keywords_{n} | String | Mandatory for theoretical questions |

#### 11.9.4 GET Request Processing Workflow

1. Receive the quiz creation page request.
2. Resolve the associated Flask route.
3. Execute the create() function.
4. Identify the GET request method.
5. Render the create.html template.
6. Return the quiz creation interface.

#### 11.9.5 POST Request Processing Workflow

1. Receive submitted quiz information.
2. Apply request-level validation.
3. Retrieve and trim the quiz title.
4. Validate the quiz title.
5. Iterate through five supported question slots.
6. Identify populated question slots.
7. Determine the question type.
8. Apply question-specific validation.
9. Normalize theoretical evaluation keywords.
10. Verify that at least one valid question exists.
11. Establish the database connection.
12. Insert quiz-level information.
13. Retrieve the generated quiz identifier.
14. Insert associated question records.
15. Commit the database transaction.
16. Close the database connection.
17. Return the quiz creation success response.

#### 11.9.6 Validation Requirements

| Validation ID | Validation Condition | Expected Behaviour |
|---|---|---|
| RCV-001 | Empty quiz title | Reject request |
| RCV-002 | Whitespace-only title | Reject request |
| RCV-003 | Title exceeding 120 characters | Reject request |
| RCV-004 | No valid questions | Reject request |
| RCV-005 | Unsupported question type | Reject request |
| RCV-006 | Missing MCQ options | Reject request |
| RCV-007 | Duplicate MCQ options | Reject request |
| RCV-008 | Invalid correct answer | Reject request |
| RCV-009 | Missing expected answer | Reject request |
| RCV-010 | Missing evaluation keywords | Reject request |
| RCV-011 | Duplicate evaluation keywords | Remove duplicates |
| RCV-012 | Valid mixed assessment | Accept request |
| RCV-013 | Question slots beyond five | Not processed |

#### 11.9.7 Database Operations

| Operation ID | SQL Operation | Table | Purpose |
|---|---|---|---|
| RDB-001 | INSERT | quizzes | Store quiz metadata and legacy fields |
| RDB-002 | INSERT | questions | Store individual assessment questions |
| RDB-003 | COMMIT | Database Transaction | Finalize database modifications |

#### 11.9.8 HTTP Response Specifications

| HTTP Status Code | Description | Condition |
|---|---|---|
| 200 | OK | Creation interface successfully retrieved |
| 200 | OK | Quiz successfully created |
| 400 | Bad Request | Invalid assessment information |
| 405 | Method Not Allowed | Unsupported HTTP method |
| 413 | Content Too Large | Request payload exceeds configured limit |

#### 11.9.9 Technical Limitations

- Quiz creation requires teacher credentials and a valid POST token.
- Quiz ownership is not recorded.
- Question processing is limited to five slots.
- Additional question slots are not explicitly rejected.
- Successful creation uses an inline response.
- Server-side duplicate submission prevention is absent.
- Explicit transaction rollback handling is not established.
- Quiz editing and deletion are not supported.

---

### 11.10 Route RT-005 — Quiz Library

#### 11.10.1 Route Specification

| Property | Specification |
|---|---|
| Route ID | RT-005 |
| Endpoint | `/quizzes` |
| HTTP Method | GET |
| Backend Function | quiz_list() |
| Source File | app/project.py |
| Response Template | quiz_list.html |
| Request Parameters | None |
| Database Access | Required |
| Database Tables | quizzes, questions |
| Authentication | Not Enforced |
| Successful Response | HTTP 200 OK |

#### 11.10.2 Functional Responsibilities

- Retrieve available assessments.
- Display assessment titles.
- Display individual assessment question counts.
- Provide assessment participation links.
- Display an empty-state message when no quizzes exist.
- Present recently created quizzes first by identifier.

#### 11.10.3 Request Processing Workflow

1. Receive the quiz library request.
2. Resolve the associated Flask route.
3. Execute the quiz_list() function.
4. Establish the SQLite database connection.
5. Retrieve quiz information.
6. Associate quizzes with their corresponding questions.
7. Calculate the question count for each quiz.
8. Group records by quiz identifier.
9. Sort records by descending quiz identifier.
10. Retrieve the complete result set.
11. Close the database connection.
12. Pass retrieved records to the HTML template.
13. Render the quiz library interface.
14. Return the generated HTML response.

#### 11.10.4 Database Query Characteristics

| Property | Implementation |
|---|---|
| Query Type | SELECT |
| Primary Table | quizzes |
| Associated Table | questions |
| Join Type | LEFT JOIN |
| Aggregate Function | COUNT |
| Grouping | Quiz Identifier |
| Sorting | Descending Quiz Identifier |
| Retrieval Method | fetchall() |
| Database Modification | None |
| Pagination | Not Implemented |

#### 11.10.5 Response Data Specification

| Field | Data Type | Description |
|---|---|---|
| Quiz Identifier | INTEGER | Unique assessment identifier |
| Quiz Title | TEXT | Assessment display title |
| Question Count | INTEGER | Number of associated questions |

#### 11.10.6 HTTP Response Specifications

| HTTP Status Code | Description | Condition |
|---|---|---|
| 200 | OK | Available assessments successfully retrieved |
| 200 | OK | No assessments available |
| 405 | Method Not Allowed | Unsupported HTTP method |

#### 11.10.7 Edge Case Handling

| Scenario ID | Scenario | Expected Behaviour |
|---|---|---|
| QLE-001 | Empty quiz library | Display empty-state message |
| QLE-002 | Single available quiz | Display individual quiz |
| QLE-003 | Multiple available quizzes | Display all available quizzes |
| QLE-004 | Quiz without associated questions | Return zero question count |
| QLE-005 | Identical quiz titles | Distinguish records using unique identifiers |
| QLE-006 | Recently created quiz | Display according to descending identifier |

These scenarios describe expected behaviour and do not
represent independently executed test cases.

#### 11.10.8 Technical Limitations

- Pagination is not implemented.
- Search functionality is not implemented.
- Assessment filtering is not implemented.
- User-specific assessment visibility is not enforced.
- Quiz ownership information is unavailable.
- All matching records are retrieved simultaneously.
- Large dataset retrieval performance remains unverified.

---

### 11.11 Route RT-006 — Assessment Participation

#### 11.11.1 Route Specification

| Property | Specification |
|---|---|
| Route ID | RT-006 |
| Endpoint | `/take/<int:quiz_id>` |
| HTTP Method | GET |
| Backend Function | take_quiz() |
| Source File | app/project.py |
| Response Template | take_quiz.html |
| Request Type | Dynamic URL Request |
| Database Access | Required |
| Database Tables | quizzes, questions |
| Authentication | Not Enforced |
| Successful Response | HTTP 200 OK |

#### 11.11.2 URL Parameter Specification

| Property | Specification |
|---|---|
| Parameter Name | quiz_id |
| Data Type | Integer |
| Parameter Location | URL Path |
| Mandatory | Yes |
| Minimum Value | 1 |
| Maximum Value | 9223372036854775807 |
| Purpose | Identify the selected assessment |

#### 11.11.3 Functional Responsibilities

- Retrieve the selected assessment.
- Retrieve associated assessment questions.
- Display the assessment title.
- Provide participant name input.
- Display multiple-choice questions.
- Display theoretical response fields.
- Support mixed assessment participation.
- Provide assessment submission functionality.

#### 11.11.4 Request Processing Workflow

1. Receive the assessment participation request.
2. Resolve the dynamic Flask route.
3. Validate the quiz identifier.
4. Execute the take_quiz() function.
5. Establish the SQLite database connection.
6. Retrieve the selected quiz using its identifier.
7. Retrieve associated assessment questions.
8. Sort questions by ascending question identifier.
9. Close the database connection.
10. Verify assessment availability.
11. Verify the presence of assessment questions.
12. Pass assessment information to the template.
13. Render the take_quiz.html template.
14. Return the generated assessment interface.

#### 11.11.5 Database Operations

| Operation ID | SQL Operation | Table | Purpose |
|---|---|---|---|
| RDB-004 | SELECT | quizzes | Retrieve selected assessment |
| RDB-005 | SELECT | questions | Retrieve associated questions |

Both database queries use parameterized SQL statements
to process the supplied quiz identifier.

#### 11.11.6 Assessment Interface Fields

| Field | Input Type | Requirement |
|---|---|---|
| student_name | Text Input | Mandatory |
| answer_{question_id} | Radio Button | Mandatory for MCQs |
| answer_{question_id} | Text Area | Mandatory for theoretical questions |
| Submission Control | Submit Button | Assessment submission |

The question identifier is used to dynamically associate
each response with its corresponding assessment question.

#### 11.11.7 Assessment Submission Configuration

| Property | Specification |
|---|---|
| Submission Endpoint | `/submit-created/<int:quiz_id>` |
| Submission Route ID | RT-007 |
| Submission Method | POST |
| Submission Format | HTML Form Data |
| Evaluation Location | Backend Server |
| Result Generation | After successful submission |

#### 11.11.8 HTTP Response Specifications

| HTTP Status Code | Description | Condition |
|---|---|---|
| 200 | OK | Assessment successfully retrieved |
| 404 | Not Found | Assessment does not exist |
| 404 | Not Found | Assessment contains no questions |
| 404 | Not Found | Invalid quiz identifier |
| 405 | Method Not Allowed | Unsupported HTTP method |

#### 11.11.9 Edge Case Handling

| Scenario ID | Scenario | Expected Behaviour |
|---|---|---|
| APE-001 | Valid quiz identifier | Display assessment |
| APE-002 | Non-existent quiz identifier | Return HTTP 404 |
| APE-003 | Negative quiz identifier | Return HTTP 404 |
| APE-004 | Zero quiz identifier | Return HTTP 404 |
| APE-005 | Non-numeric quiz identifier | Return HTTP 404 |
| APE-006 | Assessment without questions | Return HTTP 404 |
| APE-007 | Mixed question types | Display appropriate input controls |
| APE-008 | Identifier exceeding supported range | Return HTTP 404 |

These scenarios describe expected behaviour and do not
represent independently executed test cases.

#### 11.11.10 Technical Limitations

- Participant authentication is not enforced.
- Assessment access restrictions are not implemented.
- Assessment timers are not implemented.
- Question randomization is not implemented.
- Automatic response saving is not implemented.
- Assessment resumption is not supported.
- Participant attempt restrictions are not enforced.
- Complete database rows are passed to the template
  rather than explicitly restricted question fields.

---

### 11.12 Route RT-007 — Assessment Submission and Evaluation

#### 11.12.1 Route Specification

| Property | Specification |
|---|---|
| Route ID | RT-007 |
| Endpoint | `/submit-created/<int:quiz_id>` |
| HTTP Method | POST |
| Backend Function | submit_created_quiz() |
| Source File | app/project.py |
| Response Template | result.html |
| Request Format | HTML Form Data |
| Database Access | Required |
| Database Tables | quizzes, questions, attempts, attempt_answers |
| Authentication | Not Enforced |
| Evaluation Method | Server-Side Automated Evaluation |
| Successful Response | HTTP 200 OK |

#### 11.12.2 Request Parameter Specification

| Parameter | Data Type | Location | Requirement |
|---|---|---|---|
| quiz_id | Integer | URL Path | Mandatory |
| student_name | String | Form Data | Mandatory |
| answer_{question_id} | String | Form Data | Mandatory for each question |

#### 11.12.3 Functional Responsibilities

- Validate participant information.
- Retrieve the selected assessment.
- Validate submitted responses.
- Evaluate multiple-choice answers.
- Evaluate theoretical answers.
- Calculate the total assessment score.
- Record assessment attempts.
- Store individual question responses.
- Generate immediate assessment results.
- Maintain data for subsequent reporting and analytics.

#### 11.12.4 Request Processing Workflow

1. Receive the assessment submission request.
2. Apply request-level validation.
3. Retrieve and normalize the participant name.
4. Validate participant information.
5. Establish the database connection.
6. Retrieve the selected assessment.
7. Retrieve associated assessment questions.
8. Verify assessment availability.
9. Initialize the assessment score.
10. Iterate through the assessment questions.
11. Retrieve each corresponding participant response.
12. Identify the question type.
13. Validate the submitted response.
14. Execute the appropriate evaluation algorithm.
15. Determine individual response correctness.
16. Accumulate the assessment score.
17. Prepare the combined response summary.
18. Insert the assessment attempt record.
19. Retrieve the generated attempt identifier.
20. Insert individual response records.
21. Commit the database transaction.
22. Close the database connection.
23. Render the assessment result template.
24. Return the generated result page.

#### 11.12.5 Evaluation Specifications

| Property | Multiple Choice | Theoretical |
|---|---|---|
| Evaluation Method | Exact Option Matching | Keyword Matching |
| Evaluation Function | submit_created_quiz() | grade_theory() |
| Input Format | Option Identifier | Written Response |
| Maximum Marks | 1 | 1 |
| Minimum Marks | 0 | 0 |
| Correctness Condition | Exact Correct Option | At least 60% Keyword Coverage |
| Partial Marking | Not Supported | Not Supported |
| Evaluation Location | Backend | Backend |

#### 11.12.6 Submission Validation Rules

| Validation ID | Condition | Expected Behaviour |
|---|---|---|
| ASV-001 | Missing participant name | Reject submission |
| ASV-002 | Whitespace-only participant name | Reject submission |
| ASV-003 | Participant name exceeding 100 characters | Reject submission |
| ASV-004 | Invalid quiz identifier | Return HTTP 404 |
| ASV-005 | Non-existent assessment | Return HTTP 404 |
| ASV-006 | Assessment without questions | Return HTTP 404 |
| ASV-007 | Missing MCQ response | Reject submission |
| ASV-008 | Invalid MCQ option | Reject submission |
| ASV-009 | Empty theoretical response | Reject submission |
| ASV-010 | Response exceeding 5,000 characters | Reject submission |
| ASV-011 | Duplicate values for a submitted field | Reject submission |
| ASV-012 | Valid assessment submission | Evaluate and store responses |

#### 11.12.7 Database Operations

| Operation ID | SQL Operation | Table | Purpose |
|---|---|---|---|
| RDB-006 | SELECT | quizzes | Retrieve assessment information |
| RDB-007 | SELECT | questions | Retrieve questions and evaluation criteria |
| RDB-008 | INSERT | attempts | Record participant assessment attempt |
| RDB-009 | INSERT | attempt_answers | Record individual responses |
| RDB-010 | COMMIT | Database Transaction | Finalize assessment records |

#### 11.12.8 Result Response Data

| Parameter | Data Type | Description |
|---|---|---|
| score | Integer | Total marks obtained |
| total | Integer | Maximum obtainable marks |
| student_name | String | Participant name |
| quiz_id | Integer | Associated assessment identifier |

#### 11.12.9 HTTP Response Specifications

| HTTP Status Code | Description | Condition |
|---|---|---|
| 200 | OK | Assessment successfully evaluated |
| 400 | Bad Request | Invalid participant information or responses |
| 404 | Not Found | Invalid or unavailable assessment |
| 405 | Method Not Allowed | Unsupported HTTP method |
| 413 | Content Too Large | Request exceeds configured payload limit |

#### 11.12.10 Technical Limitations

- Theoretical evaluation depends on predefined keywords.
- Semantic understanding is not implemented.
- Partial marking is not supported.
- Server-side duplicate submission prevention is absent.
- Participant identity verification is not implemented.
- Explicit transaction rollback handling is not established.
- Concurrent submission capacity remains unverified.
- Assessment submission duration is not recorded.
- Manual evaluation overrides are not supported.

Detailed evaluation algorithms and scoring procedures
are documented in Sections 13 and 14.

---

### 11.13 Route RT-008 — Assessment Results

#### 11.13.1 Route Specification

| Property | Specification |
|---|---|
| Route ID | RT-008 |
| Endpoint | `/results` |
| HTTP Method | GET |
| Backend Function | view_results() |
| Source File | app/project.py |
| Response Template | results.html |
| Request Parameters | None |
| Database Access | Required |
| Database Tables | attempts, quizzes, attempt_answers |
| Authentication | Required — shared teacher |
| Successful Response | HTTP 200 OK |

#### 11.13.2 Functional Responsibilities

- Retrieve recorded assessment attempts.
- Display participant names.
- Display associated assessment titles.
- Display obtained assessment scores.
- Calculate assessment percentages.
- Display submission timestamps in IST.
- Provide access to individual assessment reports.
- Display recent attempts first by identifier.

#### 11.13.3 Request Processing Workflow

1. Receive the assessment results request.
2. Resolve the associated Flask route.
3. Execute the view_results() function.
4. Establish the SQLite database connection.
5. Retrieve recorded assessment attempts.
6. Associate attempts with assessment titles.
7. Calculate individual response counts.
8. Associate response counts with assessment attempts.
9. Calculate assessment percentages where possible.
10. Format assessment scores.
11. Convert supported submission timestamps into IST.
12. Sort attempts by descending attempt identifier.
13. Retrieve the complete result set.
14. Close the database connection.
15. Pass retrieved records to the results template.
16. Render the results.html template.
17. Return the generated HTML response.

#### 11.13.4 Database Query Characteristics

| Property | Implementation |
|---|---|
| Query Type | SELECT |
| Primary Table | attempts |
| Associated Tables | quizzes, attempt_answers |
| Join Operations | INNER JOIN and LEFT JOIN |
| Aggregate Function | COUNT |
| Subquery Grouping | Attempt Identifier |
| Percentage Precision | One Decimal Place |
| Timestamp Conversion | SQLite strftime() |
| Sorting | Descending Attempt Identifier |
| Retrieval Method | fetchall() |
| Pagination | Not Implemented |

#### 11.13.5 Response Data Specification

| Field | Description |
|---|---|
| Attempt Identifier | Unique assessment attempt identifier |
| Participant Name | Name entered during submission |
| Assessment Title | Associated quiz title |
| Assessment Score | Obtained marks and available total |
| Assessment Percentage | Calculated performance percentage |
| Submission Timestamp | Formatted submission date and time |

#### 11.13.6 Score Formatting Logic

Assessment Percentage = (Obtained Score / Recorded Response Count) × 100

Example:

| Property | Value |
|---|---|
| Obtained Score | 4 |
| Recorded Response Count | 5 |
| Calculated Percentage | 80% |
| Displayed Score | 4/5 (80%) |

When associated response counts are unavailable,
the application falls back to displaying the raw score.

#### 11.13.7 HTTP Response Specifications

| HTTP Status Code | Description | Condition |
|---|---|---|
| 200 | OK | Assessment results successfully retrieved |
| 200 | OK | No assessment attempts available |
| 405 | Method Not Allowed | Unsupported HTTP method |

#### 11.13.8 Technical Limitations

- Results history requires teacher credentials.
- Participant-specific result restrictions are not enforced.
- Result pagination is not implemented.
- Search and filtering are not implemented.
- Result export functionality is unavailable.
- All matching assessment attempts are retrieved together.
- Historical records depend on database storage availability.
- Large dataset retrieval performance remains unverified.
- Percentage calculations depend on recorded response counts,
  which may differ from current quiz question counts.

---

### 11.14 Route RT-009 — Individual Assessment Report

#### 11.14.1 Route Specification

| Property | Specification |
|---|---|
| Route ID | RT-009 |
| Endpoint | `/attempt/<int:attempt_id>` |
| HTTP Method | GET |
| Backend Function | attempt_detail() |
| Source File | app/project.py |
| Response Template | attempt_detail.html |
| Request Type | Dynamic URL Request |
| Database Access | Required |
| Database Tables | attempts, quizzes, questions, attempt_answers |
| Authentication | Required — shared teacher |
| Successful Response | HTTP 200 OK |

#### 11.14.2 URL Parameter Specification

| Property | Specification |
|---|---|
| Parameter Name | attempt_id |
| Data Type | Integer |
| Parameter Location | URL Path |
| Mandatory | Yes |
| Minimum Value | 1 |
| Maximum Value | 9223372036854775807 |
| Purpose | Identify an individual assessment attempt |

#### 11.14.3 Functional Responsibilities

- Retrieve individual assessment attempt information.
- Display participant information.
- Display the associated assessment title.
- Display the obtained assessment score.
- Retrieve individual question responses.
- Provide correct and submitted answer comparisons.
- Display individual evaluation outcomes.
- Provide theoretical reference answer information.
- Display submission timestamps in IST.

#### 11.14.4 Request Processing Workflow

1. Receive the individual assessment report request.
2. Resolve the dynamic Flask route.
3. Validate the attempt identifier.
4. Execute the attempt_detail() function.
5. Establish the SQLite database connection.
6. Retrieve the selected assessment attempt.
7. Associate the attempt with its quiz information.
8. Convert the submission timestamp into IST.
9. Verify assessment attempt availability.
10. Retrieve individual participant responses.
11. Associate responses with corresponding questions.
12. Retrieve stored evaluation outcomes.
13. Sort responses by ascending question identifier.
14. Close the database connection.
15. Pass assessment information to the report template.
16. Render the attempt_detail.html template.
17. Return the generated assessment report.

#### 11.14.5 Database Operations

| Operation ID | SQL Operation | Tables | Purpose |
|---|---|---|---|
| RDB-011 | SELECT with JOIN | attempts, quizzes | Retrieve assessment attempt metadata |
| RDB-012 | SELECT with JOIN | attempt_answers, questions | Retrieve individual responses and evaluation information |

#### 11.14.6 Assessment Report Data Specification

| Field | Description |
|---|---|
| Attempt Identifier | Unique assessment attempt identifier |
| Participant Name | Name entered during submission |
| Assessment Title | Associated quiz title |
| Assessment Score | Total marks obtained |
| Submission Timestamp | Assessment submission date and time |
| Question Content | Original assessment question |
| Question Type | Multiple-choice or theoretical |
| Available Options | Associated multiple-choice options |
| Selected Answer | Participant-submitted response |
| Correct Answer | Correct multiple-choice option |
| Expected Answer | Reference theoretical answer |
| Evaluation Keywords | Configured theoretical keywords |
| Correctness Indicator | Stored individual evaluation outcome |

#### 11.14.7 HTTP Response Specifications

| HTTP Status Code | Description | Condition |
|---|---|---|
| 200 | OK | Assessment report successfully retrieved |
| 404 | Not Found | Assessment attempt does not exist |
| 404 | Not Found | Invalid attempt identifier |
| 405 | Method Not Allowed | Unsupported HTTP method |

#### 11.14.8 Security and Privacy Considerations

The current implementation retrieves assessment reports
through numeric attempt identifiers.

A valid attempt ID alone is insufficient. The shared teacher credential grants access across attempts; individual ownership is not checked.

Access restrictions must be established before processing
real participant information in a production environment.

#### 11.14.9 Technical Limitations

- Participant identity verification is not implemented.
- Report ownership validation is not implemented.
- Report export functionality is unavailable.
- Manual evaluation corrections are not supported.
- Individual keyword matching percentages are unavailable.
- Historical question snapshots are not maintained.
- Detailed evaluation explanations are not recorded.
- Report access auditing is not implemented.

---

### 11.15 Route RT-010 — Analytics Dashboard

#### 11.15.1 Route Specification

| Property | Specification |
|---|---|
| Route ID | RT-010 |
| Endpoint | `/dashboard` |
| HTTP Method | GET |
| Backend Function | teacher_dashboard() |
| Source File | app/project.py |
| Response Template | dashboard.html |
| Request Parameters | None |
| Database Access | Required |
| Database Tables | quizzes, questions, attempts |
| Authentication | Required — shared teacher |
| Successful Response | HTTP 200 OK |

#### 11.15.2 Functional Responsibilities

- Calculate the total number of quizzes.
- Calculate the total number of assessment attempts.
- Calculate average assessment performance.
- Identify the highest assessment percentage.
- Identify the lowest assessment percentage.
- Generate quiz-specific performance statistics.
- Calculate participation counts for individual quizzes.
- Provide assessment performance visualizations.

#### 11.15.3 Request Processing Workflow

1. Receive the analytics dashboard request.
2. Resolve the associated Flask route.
3. Execute the teacher_dashboard() function.
4. Establish the SQLite database connection.
5. Retrieve assessment question counts.
6. Associate assessment attempts with question counts.
7. Calculate individual assessment percentages.
8. Calculate aggregate performance statistics.
9. Retrieve the total number of quizzes.
10. Retrieve quiz-specific assessment statistics.
11. Group assessment statistics by quiz identifier.
12. Sort quiz records by descending identifier.
13. Close the database connection.
14. Pass calculated statistics to the dashboard template.
15. Render the dashboard.html template.
16. Return the generated analytics dashboard.

#### 11.15.4 Database Operations

| Operation ID | SQL Operation | Purpose |
|---|---|---|
| RDB-013 | SELECT with Aggregation | Calculate overall performance statistics |
| RDB-014 | SELECT with COUNT | Retrieve total quiz count |
| RDB-015 | SELECT with JOIN and GROUP BY | Generate quiz-specific statistics |

#### 11.15.5 SQL Aggregate Functions

| Function | Purpose |
|---|---|
| COUNT() | Calculate record counts |
| AVG() | Calculate average assessment percentages |
| MAX() | Identify the highest assessment percentage |
| MIN() | Identify the lowest assessment percentage |
| ROUND() | Format calculated numerical precision |

#### 11.15.6 Dashboard Metrics

| Metric ID | Metric | Measurement Unit |
|---|---|---|
| DM-001 | Total Quizzes | Count |
| DM-002 | Total Assessment Attempts | Count |
| DM-003 | Average Assessment Performance | Percentage |
| DM-004 | Highest Assessment Performance | Percentage |
| DM-005 | Lowest Assessment Performance | Percentage |
| DM-006 | Quiz-Specific Participation | Count |
| DM-007 | Quiz-Specific Average Performance | Percentage |

#### 11.15.7 Dashboard Calculation Principles

- Assessment percentages are calculated using obtained
  scores and current question counts.
- Overall performance is calculated from individual
  assessment percentages.
- Calculated aggregate percentages are rounded to
  one decimal place.
- Quizzes without attempts are retained in quiz-specific
  statistics through LEFT JOIN operations.
- Empty performance aggregates may return NULL values.

Detailed mathematical calculations are documented
in Section 14.

#### 11.15.8 HTTP Response Specifications

| HTTP Status Code | Description | Condition |
|---|---|---|
| 200 | OK | Dashboard successfully retrieved |
| 405 | Method Not Allowed | Unsupported HTTP method |

#### 11.15.9 Technical Limitations

- Dashboard access requires teacher credentials.
- Role-based dashboard access is not implemented.
- Date-range filtering is unavailable.
- Historical performance trends are not implemented.
- Analytics export functionality is unavailable.
- Dashboard statistics are calculated during requests.
- Dedicated analytics caching is not implemented.
- Large dataset performance remains unverified.
- Historical percentages depend on current question counts.
- Empty aggregate display behaviour requires further validation.

---

### 11.16 Route Access Control Matrix

| Route ID | Intended User | Authentication Required | Authorization Enforced |
|---|---|---|---|
| RT-001 | All Users | No | No |
| RT-002 | Participants | No | No |
| RT-003 | Participants | No | No |
| RT-004 | Assessment Creators | Yes | Teacher gate only |
| RT-005 | All Users | No | No |
| RT-006 | Participants | No | No |
| RT-007 | Participants | No | No |
| RT-008 | Assessment Creators | Yes | Teacher gate only |
| RT-009 | Authorized Report Viewers | Yes | Teacher gate only |
| RT-010 | Assessment Creators | Yes | Teacher gate only |

The intended user classifications describe functional
responsibilities rather than enforced access permissions.

### 11.17 Route Database Interaction Matrix

| Route ID | quizzes | questions | attempts | attempt_answers |
|---|---|---|---|---|
| RT-001 | — | — | — | — |
| RT-002 | — | — | — | — |
| RT-003 | — | — | — | — |
| RT-004 | INSERT | INSERT | — | — |
| RT-005 | SELECT | SELECT | — | — |
| RT-006 | SELECT | SELECT | — | — |
| RT-007 | SELECT | SELECT | INSERT | INSERT |
| RT-008 | SELECT | — | SELECT | SELECT |
| RT-009 | SELECT | SELECT | SELECT | SELECT |
| RT-010 | SELECT | SELECT | SELECT | — |

The matrix represents route-level database operations
and excludes application initialization and schema migrations.

### 11.18 HTTP Response Code Inventory

| Status Code | Classification | Description |
|---|---|---|
| 200 | Success | Request successfully processed |
| 400 | Client Error | Invalid request information |
| 404 | Client Error | Requested resource unavailable |
| 405 | Client Error | Unsupported HTTP method |
| 413 | Client Error | Request payload exceeds configured limit |
| 500 | Server Error | Unhandled internal application failure |

HTTP 500 represents a possible framework-level server
error rather than a dedicated custom error handler.

### 11.19 Route Architecture Summary

| Architectural Property | Specification |
|---|---|
| Total Application Routes | 10 |
| Primary Application Routes | 8 |
| Legacy Application Routes | 2 |
| GET-Supported Routes | 8 |
| POST-Supported Routes | 3 |
| Dynamic Parameter Routes | 3 |
| Database-Dependent Routes | 7 |
| Database-Independent Routes | 3 |
| Database-Modifying Routes | 2 |
| Authentication-Protected Routes | 4 |
| Authorization-Protected Routes | 4 |
| Routing Framework | Flask |
| Rendering Architecture | Server-Side Rendering |
| Primary Submission Mechanism | HTML Forms |
| Dedicated REST API | Not Implemented |
| API Versioning | Not Implemented |

### 11.20 Conclusion

The lessyouknow application implements ten application routes
supporting navigation, assessment creation, participation,
automated evaluation, result management and analytics.

The routing architecture separates individual application
operations through dedicated Flask view functions.

Future technical improvements should prioritize access
control, authentication, pagination, submission integrity,
legacy route consolidation and standardized error handling.

---

## 12. Request and Response Lifecycle

### 12.1 Overview

The request and response lifecycle describes how lessyouknow
receives, processes, validates and responds to client
requests.

The application follows a synchronous HTTP-based
client-server communication model using Flask,
Jinja2 templates and SQLite database operations.

### 12.2 Communication Architecture

| Property | Specification |
|---|---|
| Communication Model | Client-Server |
| Application Protocol | HTTP / HTTPS |
| Local Development Protocol | HTTP |
| Hosted Public Protocol | HTTPS |
| Request Processing | Synchronous |
| Backend Framework | Flask |
| Production WSGI Server | Gunicorn |
| Template Engine | Jinja2 |
| Database Engine | SQLite |
| Primary Request Methods | GET and POST |
| Form Submission Format | application/x-www-form-urlencoded |
| Primary Response Format | HTML |
| Character Encoding | UTF-8 |
| Maximum Request Payload | 1 MiB |
| WebSocket Communication | Not Implemented |

### 12.3 Request Lifecycle Stages

| Stage ID | Processing Stage | Responsibility |
|---|---|---|
| RLS-001 | User Interaction | Initiate application operation |
| RLS-002 | Request Construction | Prepare HTTP request |
| RLS-003 | Request Transmission | Transfer request to server |
| RLS-004 | Hosting Infrastructure | Receive and forward hosted requests |
| RLS-005 | WSGI Processing | Forward request to Flask |
| RLS-006 | Request Context Creation | Establish Flask request context |
| RLS-007 | URL Matching | Identify the requested endpoint |
| RLS-008 | Request Validation | Apply configured request checks |
| RLS-009 | Route Execution | Execute the associated view function |
| RLS-010 | Business Logic Processing | Perform application-specific operations |
| RLS-011 | Database Interaction | Retrieve or modify assessment data |
| RLS-012 | Response Generation | Prepare the application response |
| RLS-013 | Response Finalization | Complete HTTP response processing |
| RLS-014 | Response Transmission | Return response to the client |
| RLS-015 | Browser Rendering | Display application content |

Not every request requires all processing stages.
Database operations and business logic depend on the
requested endpoint and submitted information.

### 12.4 Request Classification

| Request ID | Request Category | HTTP Method | Associated Routes |
|---|---|---|---|
| REQ-001 | Homepage Navigation | GET | RT-001 |
| REQ-002 | Legacy Assessment Retrieval | GET | RT-002 |
| REQ-003 | Legacy Assessment Submission | POST | RT-003 |
| REQ-004 | Quiz Creation Interface | GET | RT-004 |
| REQ-005 | Quiz Creation Submission | POST | RT-004 |
| REQ-006 | Quiz Library Retrieval | GET | RT-005 |
| REQ-007 | Assessment Retrieval | GET | RT-006 |
| REQ-008 | Assessment Submission | POST | RT-007 |
| REQ-009 | Results Retrieval | GET | RT-008 |
| REQ-010 | Individual Report Retrieval | GET | RT-009 |
| REQ-011 | Dashboard Retrieval | GET | RT-010 |

---

### 12.5 Request and Response Lifecycle Diagram

**Figure 12.1 — End-to-End Application Request Lifecycle**

```mermaid
flowchart TD
    A[User Interaction] --> B[Web Browser]
    B --> C[HTTP or HTTPS Request]
    C --> D[Render Hosting Infrastructure]
    D --> E[Gunicorn WSGI Server]
    E --> F[Flask Application]
    F --> G[Request Context and URL Matching]
    G --> H[Request Validation]

    H --> I{Request Valid?}

    I -->|No| J[Error Response]
    I -->|Yes| K[Route Execution]

    K --> L[Application Business Logic]
    L --> M{Database Required?}

    M -->|Yes| N[SQLite Database]
    N --> O[Process Database Results]

    M -->|No| P[Response Preparation]
    O --> P

    P --> Q{Template Required?}

    Q -->|Yes| R[Jinja2 Template Rendering]
    Q -->|No| S[Direct HTML Response]

    R --> T[HTTP Response]
    S --> T
    J --> T

    T --> U[Response Transmission]
    U --> V[Browser Rendering]
    V --> W[User Receives Output]
```

The diagram represents the simplified hosted application
lifecycle. Local development uses the Flask development
server instead of Render and Gunicorn.

### 12.6 Request Origin and Construction

Application requests originate from user interactions
within the browser interface.

#### 12.6.1 Request Initiation Mechanisms

| ID | Mechanism | Example |
|---|---|---|
| RIM-001 | Direct URL Access | Opening the homepage |
| RIM-002 | Navigation Link | Opening the quiz library |
| RIM-003 | Action Button | Accessing quiz creation |
| RIM-004 | Form Submission | Creating an assessment |
| RIM-005 | Assessment Submission | Submitting participant responses |
| RIM-006 | Dynamic Navigation | Opening an individual report |
| RIM-007 | Browser Refresh | Reloading the current resource |

#### 12.6.2 HTTP Request Components

| Component | Description |
|---|---|
| HTTP Method | Specifies the requested operation |
| Request URL | Identifies the requested resource |
| URL Parameters | Identifies specific assessment records |
| Request Headers | Provides request-related metadata |
| Request Body | Contains submitted form information |
| Content Type | Identifies the request body format |
| Content Length | Indicates payload size when supplied |

### 12.7 Server-Side Request Reception

In the hosted environment, incoming application requests
are forwarded through Render's hosting infrastructure
to the Gunicorn WSGI server.

Gunicorn provides the interface between the hosting
environment and the Flask application.

Flask establishes the request context, performs URL
matching and invokes applicable request processing
functions before executing the associated view function.

The application subsequently performs the required
validation, business logic and database operations.

---

### 12.8 Request-Level Validation

lessyouknow implements centralized request validation through
Flask's before_request mechanism.

The validate_fields() function performs request-level
checks before the associated route function executes.

Additional business-specific validation is performed
within individual route functions.

#### 12.8.1 Request Validation Components

| Property | Specification |
|---|---|
| Validation Function | validate_fields() |
| Source File | app/project.py |
| Execution Mechanism | Flask before_request |
| Execution Stage | Before view function execution |
| Maximum Request Size | 1,048,576 bytes |
| Minimum URL Identifier | 1 |
| Maximum URL Identifier | 9223372036854775807 |
| Duplicate Form Value Detection | Implemented |
| Field Length Validation | Implemented for configured fields |
| Business Rule Validation | Route-Specific |

#### 12.8.2 Request Field Length Restrictions

| Validation ID | Field | Maximum Characters |
|---|---|---:|
| RLV-001 | title | 120 |
| RLV-002 | student_name | 100 |
| RLV-003 | question | 1,000 |
| RLV-004 | option | 300 |
| RLV-005 | expected_answer | 5,000 |
| RLV-006 | keywords | 500 |
| RLV-007 | answer | 5,000 |

The validation mechanism uses exact field names or
field-name prefixes to identify applicable restrictions.

Individual length restrictions are not established for
every possible submitted field name.

#### 12.8.3 Request Validation Workflow

1. Receive the incoming HTTP request.
2. Inspect matched URL parameters.
3. Validate integer identifier ranges.
4. Identify the HTTP request method.
5. Inspect submitted form fields for POST requests.
6. Detect duplicate values associated with individual keys.
7. Determine applicable field length restrictions.
8. Validate submitted field lengths.
9. Return an appropriate error response when invalid.
10. Continue to route execution when validation succeeds.

#### 12.8.4 Validation Failure Responses

| Failure ID | Validation Failure | HTTP Response |
|---|---|---|
| RVF-001 | Negative URL identifier | 404 |
| RVF-002 | Zero URL identifier | 404 |
| RVF-003 | Identifier exceeding supported range | 404 |
| RVF-004 | Duplicate submitted field values | 400 |
| RVF-005 | Configured field length exceeded | 400 |
| RVF-006 | Request payload exceeds configured limit | 413 |

### 12.9 Application-Level Request Processing

After successful request-level validation, Flask executes
the view function associated with the requested endpoint.

#### 12.9.1 Processing Responsibilities

| Processing ID | Responsibility |
|---|---|
| APP-001 | Retrieve request parameters |
| APP-002 | Extract submitted form information |
| APP-003 | Normalize applicable input values |
| APP-004 | Validate mandatory information |
| APP-005 | Apply assessment-specific business rules |
| APP-006 | Establish database connections when required |
| APP-007 | Execute parameterized database operations |
| APP-008 | Perform automated assessment evaluation |
| APP-009 | Calculate assessment and analytics metrics |
| APP-010 | Prepare response information |
| APP-011 | Generate the application response |

#### 12.9.2 Validation Limitations

- Request validation does not establish user identity.
- Teacher routes require shared credentials.
- Unknown fields may lack individual length restrictions.
- Duplicate field detection does not prevent separate
  repeated HTTP submissions.
- Request validation does not independently guarantee
  database-level integrity.
- POST requests require a valid CSRF token.

---

### 12.10 Database Interaction Lifecycle

Database-dependent requests interact with SQLite through
the centralized get_connection() function.

Database operations are performed within the relevant
application view functions.

#### 12.10.1 Database Connection Lifecycle

| Stage ID | Stage | Description |
|---|---|---|
| DLS-001 | Connection Request | Invoke get_connection() |
| DLS-002 | Database Location | Resolve the configured database path |
| DLS-003 | Connection Establishment | Establish an SQLite connection |
| DLS-004 | Row Configuration | Configure sqlite3.Row |
| DLS-005 | Query Preparation | Prepare the required SQL statement |
| DLS-006 | Query Execution | Execute database operations |
| DLS-007 | Result Retrieval | Retrieve applicable database records |
| DLS-008 | Transaction Commit | Commit successful write operations |
| DLS-009 | Connection Closure | Close the database connection |
| DLS-010 | Response Preparation | Prepare retrieved information for output |

#### 12.10.2 Database Read Operations

Read operations retrieve existing information without
intentionally modifying stored assessment records.

| Operation ID | Route | Retrieved Information |
|---|---|---|
| DRO-001 | RT-005 | Available quizzes and question counts |
| DRO-002 | RT-006 | Assessment questions |
| DRO-003 | RT-007 | Assessment information and evaluation criteria |
| DRO-004 | RT-008 | Historical assessment results |
| DRO-005 | RT-009 | Individual assessment reports |
| DRO-006 | RT-010 | Dashboard analytics |

#### 12.10.3 Database Write Operations

| Operation ID | Route | Database Tables | Purpose |
|---|---|---|---|
| DWO-001 | RT-004 | quizzes | Store quiz metadata |
| DWO-002 | RT-004 | questions | Store assessment questions |
| DWO-003 | RT-007 | attempts | Store assessment attempt |
| DWO-004 | RT-007 | attempt_answers | Store individual responses |

### 12.11 Transaction Processing Lifecycle

The application groups related database insert operations
within a single transaction for each successful quiz
creation or assessment submission.

#### 12.11.1 Quiz Creation Transaction

1. Validate submitted assessment information.
2. Establish the database connection.
3. Insert the quiz record.
4. Retrieve the generated quiz identifier.
5. Insert associated question records.
6. Commit the transaction.
7. Close the database connection.
8. Generate the success response.

#### 12.11.2 Assessment Submission Transaction

1. Validate participant information.
2. Retrieve assessment questions.
3. Validate individual responses.
4. Execute automated evaluation.
5. Calculate the assessment score.
6. Insert the assessment attempt.
7. Retrieve the generated attempt identifier.
8. Insert individual response records.
9. Commit the transaction.
10. Close the database connection.
11. Generate the assessment result.

#### 12.11.3 Transaction Management Status

| Capability | Implementation Status |
|---|---|
| Database Connection Management | Implemented |
| Parameterized SQL Statements | Implemented for user-supplied values |
| Generated Identifier Retrieval | Implemented |
| Related Record Insertion | Implemented |
| Transaction Commit | Implemented |
| Successful Connection Closure | Implemented |
| Explicit Transaction Rollback | Not Implemented |
| Guaranteed Exception-Safe Cleanup | Not Established |
| Application-Level Retry Mechanism | Not Implemented |
| Concurrent Transaction Testing | Validated (Local - up to 50 concurrent users) |

#### 12.11.4 Transaction Processing Limitations

The current implementation explicitly commits successful
database modifications.

However, dedicated rollback handling and guaranteed
connection cleanup during unexpected exceptions have
not been established.

Future improvements should introduce exception-safe
database resource management, explicit failure recovery
and controlled concurrent transaction testing.

---

### 12.12 Response Generation Lifecycle

Following successful request processing, the application
generates an HTTP response containing the requested
information or operation outcome.

lessyouknow primarily uses server-side HTML rendering through
the Jinja2 template engine.

#### 12.12.1 Response Generation Mechanisms

| Response ID | Mechanism | Purpose |
|---|---|---|
| RGM-001 | render_template() | Render predefined HTML templates |
| RGM-002 | render_template_string() | Generate dynamic error pages |
| RGM-003 | Direct HTML Response | Return quiz creation confirmation |
| RGM-004 | Flask Error Handling | Generate HTTP error responses |

#### 12.12.2 Response Template Mapping

| Route ID | Response Template | Response Purpose |
|---|---|---|
| RT-001 | index.html | Homepage |
| RT-002 | quiz.html | Legacy assessment |
| RT-003 | result.html | Legacy assessment result |
| RT-004 | create.html | Quiz creation interface |
| RT-004 | Direct Response | Quiz creation confirmation |
| RT-005 | quiz_list.html | Quiz library |
| RT-006 | take_quiz.html | Assessment participation |
| RT-007 | result.html | Assessment result |
| RT-008 | results.html | Assessment history |
| RT-009 | attempt_detail.html | Individual assessment report |
| RT-010 | dashboard.html | Analytics dashboard |

### 12.13 Template Rendering Lifecycle

#### 12.13.1 Server-Side Rendering Workflow

1. Complete application-specific processing.
2. Prepare the required response variables.
3. Identify the appropriate HTML template.
4. Invoke the Flask template rendering function.
5. Load the selected Jinja2 template.
6. Resolve template inheritance where applicable.
7. Process conditional statements and iteration blocks.
8. Insert dynamic application information.
9. Apply HTML escaping where configured.
10. Generate the final HTML document.
11. Prepare the HTTP response.
12. Return the response to the requesting client.

#### 12.13.2 Template Rendering Components

| Component | Responsibility |
|---|---|
| Flask | Coordinate response generation |
| Jinja2 | Process dynamic HTML templates |
| base.html | Provide shared interface structure |
| Template Variables | Supply dynamic application information |
| Conditional Statements | Control content visibility |
| Iteration Blocks | Display collections of records |
| URL Generation | Resolve application navigation paths |
| HTML Autoescaping | Reduce unsafe HTML injection risks |

### 12.14 Client-Side Response Processing

After receiving the generated HTML response, the browser
processes the document and associated static resources.

#### 12.14.1 Browser Rendering Workflow

1. Receive the HTTP response.
2. Interpret the response headers.
3. Parse the HTML document.
4. Construct the Document Object Model (DOM).
5. Retrieve associated stylesheets.
6. Retrieve applicable JavaScript resources.
7. Apply CSS styling and layout rules.
8. Execute applicable JavaScript initialization.
9. Apply available theme preferences.
10. Initialize supported icons and animations.
11. Display the resulting application interface.

The browser may perform several resource retrieval and
rendering operations concurrently.

#### 12.14.2 Client-Side Resources

| Resource ID | Resource | Responsibility |
|---|---|---|
| CSR-001 | style.css | Application styling |
| CSR-002 | script.js | Interactive functionality |
| CSR-003 | Lucide Icons | Interface icon rendering |
| CSR-004 | Google Fonts | External typography resources |
| CSR-005 | Inline CSS | Template-specific styling |
| CSR-006 | Inline JavaScript | Template-specific interactions |
| CSR-007 | Browser Local Storage | Theme preference retention |

---

### 12.15 Assessment Submission Sequence Diagram

**Figure 12.2 — Assessment Submission and Evaluation Lifecycle**

```mermaid
sequenceDiagram
    actor Student
    participant Browser
    participant Server as Gunicorn
    participant Flask
    participant Evaluation as Evaluation Logic
    participant DB as SQLite
    participant Template as Jinja2

    Student->>Browser: Submit assessment
    Browser->>Server: HTTP POST request
    Server->>Flask: Forward request
    Flask->>Flask: Validate request and participant name

    alt Invalid request
        Flask-->>Server: Error response
        Server-->>Browser: HTTP error
        Browser-->>Student: Display validation error
    else Valid request
        Flask->>DB: Retrieve quiz and questions
        DB-->>Flask: Return assessment records

        alt Assessment unavailable
            Flask-->>Server: HTTP 404
            Server-->>Browser: Not Found
            Browser-->>Student: Display error
        else Assessment available
            loop Each assessment question
                Flask->>Flask: Validate submitted answer
                Flask->>Evaluation: Evaluate valid response
                Evaluation-->>Flask: Return correctness indicator
            end

            alt Invalid participant response
                Flask-->>Server: HTTP 400
                Server-->>Browser: Bad Request
                Browser-->>Student: Display validation error
            else All responses valid
                Flask->>Flask: Calculate total score
                Flask->>DB: Insert assessment attempt
                DB-->>Flask: Return attempt identifier
                Flask->>DB: Insert individual responses
                Flask->>DB: Commit transaction
                DB-->>Flask: Commit completed
                Flask->>Template: Render result.html
                Template-->>Flask: Generated HTML
                Flask-->>Server: HTTP 200 response
                Server-->>Browser: Return result page
                Browser-->>Student: Display assessment result
            end
        end
    end
```

The sequence diagram represents a simplified logical
interaction between assessment submission components.

The evaluation logic represents internal backend processing
rather than an independently deployed service.

Invalid individual responses may terminate processing
immediately without evaluating remaining questions.

### 12.16 Sequence Participants

| Participant ID | Participant | Responsibility |
|---|---|---|
| SQP-001 | Student | Submit assessment responses |
| SQP-002 | Browser | Construct requests and display responses |
| SQP-003 | Gunicorn | Forward hosted requests to Flask |
| SQP-004 | Flask | Coordinate application processing |
| SQP-005 | Evaluation Logic | Determine response correctness |
| SQP-006 | SQLite | Retrieve and store assessment records |
| SQP-007 | Jinja2 | Generate assessment result HTML |

---

### 12.17 Quiz Creation Sequence Diagram

**Figure 12.3 — Quiz Creation and Storage Lifecycle**

```mermaid
sequenceDiagram
    actor Creator as Assessment Creator
    participant Browser
    participant Server as Gunicorn
    participant Flask
    participant Validation as Validation Logic
    participant DB as SQLite
    participant Template as Jinja2

    Creator->>Browser: Open quiz creation page
    Browser->>Server: GET /create
    Server->>Flask: Forward request
    Flask->>Template: Render create.html
    Template-->>Flask: Generated HTML
    Flask-->>Server: HTTP 200 response
    Server-->>Browser: Return creation interface
    Browser-->>Creator: Display creation form

    Creator->>Browser: Enter quiz information
    Creator->>Browser: Submit quiz
    Browser->>Server: POST /create
    Server->>Flask: Forward submitted data
    Flask->>Validation: Validate request fields
    Validation->>Validation: Validate quiz title

    loop Supported question slots
        Validation->>Validation: Identify question type
        Validation->>Validation: Validate question information
        Validation->>Validation: Normalize applicable fields
    end

    Validation-->>Flask: Return validation outcome

    alt Invalid quiz information
        Flask-->>Server: HTTP 400 response
        Server-->>Browser: Return validation error
        Browser-->>Creator: Display error message
    else Valid quiz information
        Flask->>DB: Establish database connection
        Flask->>DB: Insert quiz record
        DB-->>Flask: Return quiz identifier

        loop Each valid question
            Flask->>DB: Insert question record
        end

        Flask->>DB: Commit transaction
        DB-->>Flask: Commit completed
        Flask->>DB: Close connection
        Flask-->>Server: HTTP 200 confirmation
        Server-->>Browser: Return success response
        Browser-->>Creator: Display creation confirmation
    end
```

The diagram represents the logical quiz creation workflow.
Validation logic is part of the Flask application rather
than an independently deployed service.

Validation failures may terminate processing before all
question slots have been examined.

### 12.18 Quiz Creation Processing Characteristics

| Property | Implementation |
|---|---|
| Request Initiation | Assessment Creator |
| Form Retrieval Method | GET |
| Form Submission Method | POST |
| Validation Location | Backend Server |
| Maximum Processed Question Slots | 5 |
| Supported Question Types | MCQ and Theoretical |
| Database Tables Modified | 2 |
| Transaction Commit | Single successful commit |
| Identifier Generation | SQLite AUTOINCREMENT |
| Success Response | Direct HTML confirmation |
| Invalid Input Response | HTTP 400 |
| Oversized Request Response | HTTP 413 |

### 12.19 Quiz Creation Data Flow

| Flow ID | Source | Destination | Data Transferred |
|---|---|---|---|
| QDF-001 | Assessment Creator | Browser | Quiz information |
| QDF-002 | Browser | Flask Application | Submitted form fields through the server |
| QDF-003 | Flask Application | Validation Logic | Submitted assessment information |
| QDF-004 | Validation Logic | Flask Application | Validated assessment information |
| QDF-005 | Flask Application | quizzes | Quiz metadata and legacy fields |
| QDF-006 | quizzes | Flask Application | Generated quiz identifier |
| QDF-007 | Flask Application | questions | Associated question records |
| QDF-008 | Flask Application | Browser | Creation confirmation through the server |
| QDF-009 | Browser | Assessment Creator | Visible operation outcome |

---

### 12.20 Error Response Lifecycle

When an invalid request or unavailable resource is
encountered, the application generates an appropriate
error response instead of continuing normal processing.

#### 12.20.1 Error Processing Workflow

1. Receive the incoming HTTP request.
2. Identify the applicable validation or processing failure.
3. Terminate the affected processing operation.
4. Determine the appropriate HTTP status code.
5. Generate the applicable error response.
6. Return the response to the requesting browser.
7. Display the error information to the user.

#### 12.20.2 Error Response Classification

| Error ID | HTTP Status | Error Category | Handling Mechanism |
|---|---|---|---|
| RLE-001 | 400 | Invalid Input | Application Validation |
| RLE-002 | 404 | Resource Not Found | Custom Error Handler |
| RLE-003 | 405 | Unsupported Method | Flask Default Handling |
| RLE-004 | 413 | Request Too Large | Custom Error Handler |
| RLE-005 | 500 | Internal Server Error | Framework-Level Handling |

Detailed error handling specifications are provided
in Section 16.

### 12.21 Request Lifecycle Limitations

| Limitation ID | Technical Limitation |
|---|---|
| RLL-001 | Synchronous application request processing |
| RLL-002 | Absence of application-level request rate limiting |
| RLL-003 | No individual user authentication |
| RLL-004 | Absence of role-based request authorization |
| RLL-005 | Limited server-side duplicate submission protection |
| RLL-006 | Absence of dedicated request tracing |
| RLL-007 | Absence of application-level response caching |
| RLL-008 | Unverified concurrent request capacity |
| RLL-009 | Limited transaction exception handling |
| RLL-010 | Absence of dedicated performance instrumentation |
| RLL-011 | Incomplete individual field length restrictions |
| RLL-012 | Session token renewal needed after secret changes |

### 12.22 Request and Response Lifecycle Summary

| Architectural Property | Current Implementation |
|---|---|
| Communication Architecture | Client-Server |
| Request Processing Model | Synchronous |
| Public Communication Protocol | HTTPS |
| Backend Request Handler | Flask |
| Hosted WSGI Server | Gunicorn |
| Request Validation | Centralized and Route-Specific |
| Database Interaction | SQLite |
| Response Generation | Server-Side Rendering |
| Template Engine | Jinja2 |
| Client-Side Processing | JavaScript |
| Primary Response Format | HTML |
| Maximum Request Payload | 1 MiB |
| Custom Error Handlers | HTTP 404 and 413 |
| Request Authentication | Partially Implemented |
| Concurrent Capacity | Validated (Local - up to 50 concurrent users) |
| Response Time Benchmarks | Pending Validation |

### 12.23 Conclusion

The lessyouknow request and response lifecycle coordinates
browser interactions, HTTP communication, backend
validation, database operations, assessment evaluation
and interface rendering.

The existing architecture supports the primary functional
requirements of the assessment platform.

Further improvements in security, exception management,
performance monitoring and concurrent request processing
are required before production readiness can be established.

---

## 13. Automated Evaluation Algorithm

### 13.1 Overview

The automated evaluation algorithm is responsible for
assessing participant responses, determining individual
answer correctness and calculating assessment scores
without manual intervention.

lessyouknow implements two rule-based evaluation mechanisms:

1. Exact option matching for multiple-choice questions.
2. Keyword-based evaluation for theoretical questions.

The evaluation process is performed entirely on the
backend to maintain server-side control over scoring.

### 13.2 Evaluation Objectives

| Objective ID | Technical Objective |
|---|---|
| EVO-001 | Automate assessment evaluation |
| EVO-002 | Eliminate manual MCQ correction |
| EVO-003 | Automate keyword-based theoretical correction |
| EVO-004 | Ensure consistent evaluation outcomes |
| EVO-005 | Support mixed assessment formats |
| EVO-006 | Generate immediate assessment results |
| EVO-007 | Maintain individual response records |
| EVO-008 | Calculate accurate aggregate scores |
| EVO-009 | Maintain server-side evaluation control |
| EVO-010 | Support assessment performance analytics |

### 13.3 Evaluation Architecture

| Property | Specification |
|---|---|
| Evaluation Architecture | Rule-Based Evaluation |
| Execution Environment | Python Backend |
| Source File | app/project.py |
| Primary Evaluation Function | submit_created_quiz() |
| Theoretical Evaluation Function | grade_theory() |
| Pattern Matching Library | Python re |
| Evaluation Trigger | Assessment Submission |
| Processing Mode | Synchronous |
| Supported Question Types | MCQ and Theoretical |
| Maximum Marks per Question | 1 |
| Minimum Marks per Question | 0 |
| Theoretical Evaluation Threshold | 60% Keyword Coverage |
| Partial Marking | Not Implemented |
| Negative Marking | Not Implemented |
| Machine Learning Dependency | None |
| External Evaluation API | None |

### 13.4 Evaluation Method Classification

| Property | MCQ Evaluation | Theoretical Evaluation |
|---|---|---|
| Algorithm ID | ALG-001 | ALG-002 |
| Evaluation Technique | Exact Matching | Keyword Coverage |
| Input | Selected Option | Written Response |
| Reference Data | Correct Option | Configured Keywords |
| Matching Mechanism | String Equality | Regular Expressions |
| Case Sensitivity | Case-Sensitive | Case-Insensitive through lowercase conversion |
| Passing Condition | Exact Match | At least 60% Coverage |
| Correct Answer Score | 1 | 1 |
| Incorrect Answer Score | 0 | 0 |
| Manual Intervention | Not Required | Not Required |
| Semantic Understanding | Not Applicable | Not Implemented |

### 13.5 Evaluation Input and Output Specification

#### 13.5.1 Evaluation Inputs

| Input ID | Input | Data Type | Purpose |
|---|---|---|---|
| EVI-001 | Question Identifier | Integer | Identify the assessment question |
| EVI-002 | Question Type | String | Determine evaluation mechanism |
| EVI-003 | Participant Response | String | Provide submitted answer |
| EVI-004 | Correct Option | String | Reference for MCQ evaluation |
| EVI-005 | Evaluation Keywords | String | Reference for theoretical evaluation |
| EVI-006 | Assessment Identifier | Integer | Identify the associated assessment |

#### 13.5.2 Evaluation Outputs

| Output ID | Output | Data Type | Purpose |
|---|---|---|---|
| EVO-OUT-001 | Correctness Indicator | Integer | Record individual correctness |
| EVO-OUT-002 | Individual Score | Integer | Determine awarded mark |
| EVO-OUT-003 | Total Score | Integer | Represent overall assessment performance |
| EVO-OUT-004 | Maximum Score | Integer | Represent total available marks |
| EVO-OUT-005 | Evaluated Response Records | Collection | Support detailed assessment reporting |

The current theoretical evaluation algorithm measures
configured keyword coverage rather than conceptual
understanding or semantic equivalence.

---

### 13.6 Algorithm ALG-001 — Multiple-Choice Evaluation

#### 13.6.1 Algorithm Overview

The multiple-choice evaluation algorithm uses exact
string comparison to determine whether a participant's
selected option matches the stored correct answer.

Each valid response receives either one mark or zero
marks based on the comparison outcome.

#### 13.6.2 Algorithm Specifications

| Property | Specification |
|---|---|
| Algorithm ID | ALG-001 |
| Algorithm Name | Exact Option Matching |
| Implementation Language | Python |
| Execution Function | submit_created_quiz() |
| Supported Options | A, B, C, D |
| Comparison Operator | Equality (==) |
| Evaluation Type | Deterministic |
| Output Data Type | Integer |
| Correct Response Output | 1 |
| Incorrect Response Output | 0 |
| Time Complexity per Question | O(1) |
| Auxiliary Space Complexity | O(1) |

#### 13.6.3 Mathematical Representation

Let:

- S represent the participant's selected option.
- C represent the stored correct option.
- M represent the awarded mark.

The evaluation function is defined as:

$$
M(S,C) =
\begin{cases}
1, & \text{if } S = C \\
0, & \text{if } S \neq C
\end{cases}
$$

Where:

$$
S,C \in \{A,B,C,D\}
$$

#### 13.6.4 Algorithm Pseudocode

```text
BEGIN

    INPUT selected_answer
    INPUT correct_answer

    IF selected_answer NOT IN [A, B, C, D] THEN
        RETURN validation_error
    END IF

    IF selected_answer = correct_answer THEN
        is_correct = 1
    ELSE
        is_correct = 0
    END IF

    RETURN is_correct

END
```

#### 13.6.5 Evaluation Decision Table

| Decision ID | Selected Option | Correct Option | Outcome | Marks |
|---|---|---|---|---:|
| MCD-001 | A | A | Correct | 1 |
| MCD-002 | B | B | Correct | 1 |
| MCD-003 | C | C | Correct | 1 |
| MCD-004 | D | D | Correct | 1 |
| MCD-005 | A | B | Incorrect | 0 |
| MCD-006 | B | C | Incorrect | 0 |
| MCD-007 | C | D | Incorrect | 0 |
| MCD-008 | D | A | Incorrect | 0 |
| MCD-009 | E | A | Validation Error | N/A |
| MCD-010 | Empty | A | Validation Error | N/A |

#### 13.6.6 MCQ Evaluation Flowchart

**Figure 13.1 — Multiple-Choice Evaluation Algorithm**

```mermaid
flowchart TD
    A[Start Evaluation] --> B[Retrieve Selected Answer]
    B --> C[Retrieve Correct Answer]
    C --> D{Valid Selection?}

    D -->|No| E[Return Validation Error]
    D -->|Yes| F{Selected Answer Equals Correct Answer?}

    F -->|Yes| G[Award One Mark]
    F -->|No| H[Award Zero Marks]

    G --> I[Prepare Correctness Indicator]
    H --> I

    I --> J[Update Assessment Score]
    J --> K[Complete Question Evaluation]

    E --> L[Reject Assessment Submission]
```

#### 13.6.7 Illustrative Evaluation Example

| Property | Example |
|---|---|
| Question | Which keyword defines a function in Python? |
| Option A | def |
| Option B | function |
| Option C | define |
| Option D | func |
| Correct Answer | A |
| Participant Response | A |
| Comparison Outcome | True |
| Correctness Indicator | 1 |
| Awarded Marks | 1 |

The example demonstrates the expected algorithm behaviour
and does not represent an independently executed test case.

#### 13.6.8 Algorithm Characteristics

- Deterministic evaluation outcomes.
- Constant-time comparison for fixed-length options.
- No external service dependency.
- No probabilistic evaluation.
- Server-side correctness determination.
- Immediate evaluation during assessment submission.

#### 13.6.9 Algorithm Limitations

- Only one correct option is supported.
- Multiple-select questions are not supported.
- Partial marking is not supported.
- Negative marking is not supported.
- Question-specific mark allocation is not supported.
- Evaluation accuracy depends on the configured answer key.

---

### 13.7 Algorithm ALG-002 — Theoretical Answer Evaluation

#### 13.7.1 Algorithm Overview

The theoretical evaluation algorithm uses keyword-based
pattern matching to automatically assess written responses.

The algorithm compares participant responses against
predefined evaluation keywords and determines correctness
based on the percentage of matched keywords.

A minimum keyword coverage of 60% is required for an
answer to receive one mark.

#### 13.7.2 Algorithm Specifications

| Property | Specification |
|---|---|
| Algorithm ID | ALG-002 |
| Algorithm Name | Keyword Coverage Evaluation |
| Implementation Language | Python |
| Evaluation Function | grade_theory() |
| Source File | app/project.py |
| Pattern Matching Library | re |
| Matching Technique | Regular Expression Matching |
| Keyword Separator | Comma |
| Case Normalization | Lowercase Conversion |
| Matching Boundary | Regular Expression Word Boundary |
| Special Character Handling | re.escape() |
| Evaluation Threshold | 60% |
| Evaluation Type | Deterministic |
| Correct Response Output | 1 |
| Incorrect Response Output | 0 |
| External API Dependency | None |
| Semantic Evaluation | Not Implemented |

#### 13.7.3 Algorithm Input Parameters

| Parameter | Data Type | Description |
|---|---|---|
| student_answer | String | Written response submitted by the participant |
| keywords | String | Comma-separated evaluation keywords |

#### 13.7.4 Algorithm Processing Stages

| Stage ID | Processing Stage | Description |
|---|---|---|
| TES-001 | Input Retrieval | Retrieve participant response and keywords |
| TES-002 | Keyword Separation | Split keywords using commas |
| TES-003 | Whitespace Removal | Remove surrounding keyword whitespace |
| TES-004 | Keyword Normalization | Convert keywords to lowercase |
| TES-005 | Empty Keyword Removal | Exclude empty keyword entries |
| TES-006 | Response Normalization | Convert participant response to lowercase |
| TES-007 | Keyword Availability Check | Return zero if no valid keywords exist |
| TES-008 | Pattern Construction | Construct escaped regular expression patterns |
| TES-009 | Keyword Matching | Search for individual keyword occurrences |
| TES-010 | Match Counting | Count matched keyword entries |
| TES-011 | Coverage Calculation | Calculate the matched keyword proportion |
| TES-012 | Threshold Comparison | Compare coverage against 0.60 |
| TES-013 | Score Generation | Return the correctness indicator |

#### 13.7.5 Mathematical Representation

Let:

- K represent the total number of required keyword entries.
- M represent the number of matched keyword entries.
- P represent the keyword coverage percentage.
- T represent the evaluation threshold.
- S represent the awarded score.

For K greater than zero:

$$
P = \frac{M}{K} \times 100
$$

The evaluation threshold is:

$$
T = 60\%
$$

The scoring function is defined as:

$$
S =
\begin{cases}
1, & \text{if } P \geq 60 \\
0, & \text{if } P < 60
\end{cases}
$$

When no valid evaluation keywords are available:

$$
K = 0 \Rightarrow S = 0
$$

This prevents division-by-zero errors.

#### 13.7.6 Minimum Keyword Matching Requirement

The minimum number of matched keywords required to
satisfy the evaluation threshold is calculated as:

$$
M_{\min} = \lceil 0.60 \times K \rceil
$$

| Total Keywords | Minimum Matches Required | Minimum Achievable Passing Coverage |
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

The implementation compares the unrounded matching
proportion against 0.60 rather than comparing a rounded
display percentage.

#### 13.7.7 Algorithm Pseudocode

```text
BEGIN

    INPUT student_answer
    INPUT keywords

    required_keywords = SPLIT keywords BY comma

    REMOVE surrounding whitespace
    CONVERT keywords TO lowercase
    REMOVE empty keyword entries

    answer = LOWERCASE(student_answer)

    IF required_keywords IS EMPTY THEN
        RETURN 0
    END IF

    matched = 0

    FOR EACH keyword IN required_keywords

        escaped_keyword = ESCAPE_REGEX(keyword)

        pattern = WORD_BOUNDARY
                  + escaped_keyword
                  + WORD_BOUNDARY

        IF pattern EXISTS IN answer THEN
            matched = matched + 1
        END IF

    END FOR

    coverage = matched / COUNT(required_keywords)

    IF coverage >= 0.60 THEN
        RETURN 1
    ELSE
        RETURN 0
    END IF

END
```

Keyword deduplication occurs during quiz creation rather
than within the theoretical evaluation function itself.

---

#### 13.7.8 Theoretical Evaluation Flowchart

**Figure 13.2 — Keyword-Based Theoretical Evaluation Algorithm**

```mermaid
flowchart TD
    A[Start Evaluation] --> B[Retrieve Student Answer]
    B --> C[Retrieve Evaluation Keywords]
    C --> D[Split Keywords by Comma]
    D --> E[Remove Surrounding Whitespace]
    E --> F[Convert Keywords to Lowercase]
    F --> G[Remove Empty Keywords]
    G --> H[Convert Student Answer to Lowercase]

    H --> I{Valid Keywords Available?}

    I -->|No| J[Return Zero Marks]
    I -->|Yes| K[Initialize Match Counter]

    K --> L[Select Next Keyword]
    L --> M[Escape Special Characters]
    M --> N[Construct Word Boundary Pattern]
    N --> O{Keyword Found?}

    O -->|Yes| P[Increment Match Counter]
    O -->|No| Q{More Keywords?}

    P --> Q

    Q -->|Yes| L
    Q -->|No| R[Calculate Keyword Coverage]

    R --> S{Coverage At Least 60 Percent?}

    S -->|Yes| T[Award One Mark]
    S -->|No| U[Award Zero Marks]

    T --> V[Return Correctness Indicator]
    U --> V
    J --> V

    V --> W[Complete Evaluation]
```

#### 13.7.9 Theoretical Evaluation Decision Table

| Decision ID | Total Keywords | Matched Keywords | Coverage | Outcome | Marks |
|---|---:|---:|---:|---|---:|
| THD-001 | 5 | 5 | 100% | Correct | 1 |
| THD-002 | 5 | 4 | 80% | Correct | 1 |
| THD-003 | 5 | 3 | 60% | Correct | 1 |
| THD-004 | 5 | 2 | 40% | Incorrect | 0 |
| THD-005 | 5 | 1 | 20% | Incorrect | 0 |
| THD-006 | 5 | 0 | 0% | Incorrect | 0 |
| THD-007 | 3 | 2 | 66.67% | Correct | 1 |
| THD-008 | 3 | 1 | 33.33% | Incorrect | 0 |
| THD-009 | 4 | 2 | 50% | Incorrect | 0 |
| THD-010 | 4 | 3 | 75% | Correct | 1 |
| THD-011 | 10 | 6 | 60% | Correct | 1 |
| THD-012 | 10 | 5 | 50% | Incorrect | 0 |
| THD-013 | 0 | 0 | N/A | Fallback | 0 |

#### 13.7.10 Boundary Value Analysis

The theoretical evaluation algorithm uses an inclusive
minimum threshold of 60%.

| Boundary ID | Coverage | Threshold Relationship | Expected Marks |
|---|---:|---|---:|
| BVA-001 | 0% | Minimum possible coverage | 0 |
| BVA-002 | 40% | Below threshold | 0 |
| BVA-003 | 50% | Below threshold | 0 |
| BVA-004 | 59% | Immediately below threshold for 100 keywords | 0 |
| BVA-005 | 60% | Exact threshold | 1 |
| BVA-006 | 61% | Immediately above threshold for 100 keywords | 1 |
| BVA-007 | 80% | Above threshold | 1 |
| BVA-008 | 100% | Maximum possible coverage | 1 |

The decision table and boundary values represent expected
mathematical outcomes rather than independently executed
test results.

---

#### 13.7.11 Illustrative Evaluation Examples

The following examples demonstrate the expected behaviour
of the keyword-based theoretical evaluation algorithm.

##### Example 1 — Complete Keyword Coverage

| Property | Value |
|---|---|
| Question | What is Python? |
| Expected Answer | Python is a high-level, interpreted, general-purpose programming language. |
| Required Keywords | python, high-level, interpreted, general-purpose, programming language |
| Student Answer | Python is a high-level interpreted general-purpose programming language. |
| Total Keywords | 5 |
| Matched Keywords | 5 |
| Keyword Coverage | 100% |
| Evaluation Outcome | Correct |
| Awarded Marks | 1 |

##### Example 2 — Exact Threshold Coverage

| Property | Value |
|---|---|
| Question | What is Python? |
| Required Keywords | python, high-level, interpreted, general-purpose, programming language |
| Student Answer | Python is an interpreted programming language. |
| Total Keywords | 5 |
| Matched Keywords | 3 |
| Keyword Coverage | 60% |
| Evaluation Outcome | Correct |
| Awarded Marks | 1 |

##### Example 3 — Insufficient Keyword Coverage

| Property | Value |
|---|---|
| Question | What is Python? |
| Required Keywords | python, high-level, interpreted, general-purpose, programming language |
| Student Answer | Python is a programming language. |
| Total Keywords | 5 |
| Matched Keywords | 2 |
| Keyword Coverage | 40% |
| Evaluation Outcome | Incorrect |
| Awarded Marks | 0 |

##### Example 4 — Repeated Keyword Handling

| Property | Value |
|---|---|
| Required Keywords | python, interpreted, programming language |
| Student Answer | Python Python Python Python |
| Total Keywords | 3 |
| Matched Keywords | 1 |
| Keyword Coverage | 33.33% |
| Evaluation Outcome | Incorrect |
| Awarded Marks | 0 |

Repeated occurrences of the same keyword within a
participant response do not increase its individual
contribution to the matching count.

##### Example 5 — Case Normalization

| Property | Value |
|---|---|
| Required Keywords | python, interpreted, programming language |
| Student Answer | PYTHON IS AN INTERPRETED PROGRAMMING LANGUAGE. |
| Total Keywords | 3 |
| Matched Keywords | 3 |
| Keyword Coverage | 100% |
| Evaluation Outcome | Correct |
| Awarded Marks | 1 |

##### Example 6 — Substring Prevention

| Property | Value |
|---|---|
| Required Keywords | java |
| Student Answer | JavaScript is used in web development. |
| Total Keywords | 1 |
| Matched Keywords | 0 |
| Keyword Coverage | 0% |
| Evaluation Outcome | Incorrect |
| Awarded Marks | 0 |

Regular expression word boundaries prevent Java from
being counted as a standalone match within JavaScript.

##### Example 7 — Semantic Evaluation Limitation

| Property | Value |
|---|---|
| Required Keywords | python, interpreted, programming language |
| Student Answer | Python is not an interpreted programming language. |
| Total Keywords | 3 |
| Matched Keywords | 3 |
| Keyword Coverage | 100% |
| Algorithm Outcome | Correct |
| Actual Conceptual Accuracy | Incorrect |
| Awarded Marks | 1 |

This example demonstrates that keyword coverage alone
cannot reliably determine conceptual correctness,
negation or contextual meaning.

All examples are illustrative algorithm predictions
and are not independently executed test results.

---

### 13.8 Regular Expression Matching Mechanism

The theoretical evaluation algorithm uses Python's
built-in re module to identify configured keywords
within participant responses.

#### 13.8.1 Regular Expression Components

| Component ID | Component | Purpose |
|---|---|---|
| REG-001 | re.search() | Search for keyword occurrences |
| REG-002 | re.escape() | Escape regular expression metacharacters |
| REG-003 | \b | Identify word boundaries |
| REG-004 | lower() | Normalize character case |
| REG-005 | strip() | Remove surrounding whitespace from keywords |
| REG-006 | split() | Separate comma-delimited keywords |

#### 13.8.2 Pattern Construction

The application constructs a regular expression pattern
for each configured evaluation keyword.

```python
r"\b" + re.escape(word) + r"\b"
```

The constructed pattern is used to search the normalized
participant response.

#### 13.8.3 Pattern Matching Examples

| Keyword | Participant Response | Expected Match |
|---|---|---|
| python | Python is interpreted. | Yes |
| java | Java is object-oriented. | Yes |
| java | JavaScript is popular. | No |
| data | Database management system. | No |
| data | Data is valuable. | Yes |
| programming language | Python is a programming language. | Yes |
| programming language | Python is a programming tool. | No |
| computer | Computers process information. | No |
| cloud | Cloud computing is useful. | Yes |
| high-level | Python is a high-level language. | Yes |
| C++ | C++ is a programming language. | No |

These examples represent expected matching behaviour
rather than independently executed test results.

Keywords ending in non-word characters, such as C++,
may produce unexpected results because of word boundary
placement.

### 13.9 Algorithm Complexity Analysis

#### 13.9.1 Complexity Variables

| Variable | Definition |
|---|---|
| N | Total number of assessment questions |
| K | Number of evaluation keywords per theoretical question |
| L | Length of the participant response |
| W | Maximum length of an individual keyword |
| B | Total length of the configured keyword string |

#### 13.9.2 Multiple-Choice Evaluation Complexity

| Complexity Classification | Complexity |
|---|---|
| Single Question Time Complexity | O(1) |
| Single Question Auxiliary Space Complexity | O(1) |
| N Multiple-Choice Questions | O(N) |

Multiple-choice evaluation uses fixed-length option
identifier comparisons.

#### 13.9.3 Theoretical Evaluation Complexity

| Processing Operation | Estimated Time Complexity |
|---|---|
| Keyword Separation | O(B) |
| Keyword Normalization | O(B) |
| Response Normalization | O(L) |
| Individual Pattern Construction | O(W) |
| Individual Keyword Search | O(L × W) conservative estimate |
| All Keyword Searches | O(K × L × W) conservative estimate |
| Threshold Calculation | O(1) |

A conservative time complexity estimate for evaluating
one theoretical response is:

$$
O(B + L + K \times L \times W)
$$

When individual keyword lengths are treated as bounded,
the simplified estimate is:

$$
O(B + L + K \times L)
$$

#### 13.9.4 Auxiliary Space Complexity

| Evaluation Method | Estimated Auxiliary Space |
|---|---|
| Multiple-Choice Evaluation | O(1) |
| Theoretical Evaluation | O(B + L) |

Theoretical evaluation requires additional memory for
normalized responses, separated keywords and generated
matching patterns.

#### 13.9.5 Complexity Analysis Limitations

The above estimates describe algorithmic processing
rather than measured application performance.

Actual execution time may additionally depend on:

- Python runtime implementation.
- Regular expression engine optimizations.
- Keyword characteristics.
- Participant response lengths.
- Database operations.
- Available server resources.
- Concurrent assessment submissions.

Performance benchmarks must be conducted separately
before establishing operational capacity.

---

### 13.10 Evaluation Algorithm Limitations

| Limitation ID | Technical Limitation | Potential Impact |
|---|---|---|
| EAL-001 | Absence of semantic understanding | Conceptually incorrect answers may receive marks |
| EAL-002 | Fixed evaluation threshold | Limited assessment customization |
| EAL-003 | Absence of synonym recognition | Valid alternative terminology may be rejected |
| EAL-004 | Absence of spelling correction | Minor spelling errors may affect evaluation |
| EAL-005 | Absence of negation detection | Contradictory answers may receive marks |
| EAL-006 | Equal keyword weighting | Important concepts receive no additional priority |
| EAL-007 | Binary scoring mechanism | Partially correct answers receive no partial credit |
| EAL-008 | Exact phrase dependency | Alternative sentence structures may reduce coverage |
| EAL-009 | Word boundary restrictions | Special-character keywords may not match |
| EAL-010 | Absence of contextual analysis | Irrelevant keyword combinations may receive marks |
| EAL-011 | Absence of manual overrides | Incorrect automated decisions cannot be directly corrected |
| EAL-012 | Absence of evaluation explanations | Limited transparency for participants |
| EAL-013 | Absence of multilingual evaluation support | Cross-language equivalence is not recognized |
| EAL-014 | Dependency on configured keywords | Poor keyword selection reduces evaluation reliability |
| EAL-015 | Absence of reference answer comparison | Expected answers do not directly influence grading |

### 13.11 Proposed Algorithm Enhancements

| Enhancement ID | Proposed Enhancement | Proposed Priority |
|---|---|---|
| EAE-001 | Configurable keyword thresholds | High |
| EAE-002 | Partial marking support | High |
| EAE-003 | Manual evaluation overrides | High |
| EAE-004 | Evaluation explanation generation | High |
| EAE-005 | Keyword coverage reporting | High |
| EAE-006 | Improved special-character matching | High |
| EAE-007 | Weighted keyword evaluation | Medium |
| EAE-008 | Synonym recognition | Medium |
| EAE-009 | Spelling tolerance | Medium |
| EAE-010 | Negation detection | Medium |
| EAE-011 | Reference answer comparison | Medium |
| EAE-012 | Semantic similarity evaluation | Medium |
| EAE-013 | Natural language processing integration | Medium |
| EAE-014 | Multilingual evaluation | Future |
| EAE-015 | Confidence-based human review | Future |
| EAE-016 | Evaluation accuracy monitoring | High |
| EAE-017 | Academic fairness assessment | High |
| EAE-018 | Rubric-based evaluation | Future |

These enhancements represent proposed technical improvements
and are not part of the current implementation.

### 13.12 Evaluation Reliability and Academic Fairness

The current evaluation mechanism provides deterministic
results for identical inputs and evaluation configurations.

However, deterministic behaviour does not guarantee
academic correctness or assessment fairness.

The theoretical evaluation mechanism should not be used
as the sole grading authority for high-stakes academic
assessments without appropriate validation and human review.

Future evaluation reliability assessments should include:

- Comparison against human-graded reference answers.
- False-positive evaluation measurement.
- False-negative evaluation measurement.
- Threshold sensitivity analysis.
- Evaluation consistency testing.
- Subject-specific accuracy assessment.
- Assessment of alternative valid answers.
- Human review and correction procedures.

### 13.13 Automated Evaluation Algorithm Summary

| Evaluation Capability | Implementation Status |
|---|---|
| Automated MCQ Evaluation | Implemented |
| Automated Theoretical Evaluation | Implemented |
| Mixed Assessment Evaluation | Implemented |
| Exact Option Matching | Implemented |
| Keyword-Based Evaluation | Implemented |
| Keyword Case Normalization | Implemented |
| Keyword Deduplication During Creation | Implemented |
| Word Boundary Matching | Implemented |
| Regular Expression Escaping | Implemented |
| Minimum Keyword Coverage Threshold | 60% |
| Repeated Keyword Occurrence Protection | Implemented |
| Division-by-Zero Protection | Implemented |
| Individual Correctness Recording | Implemented |
| Automatic Score Calculation | Implemented |
| Partial Marking | Not Implemented |
| Semantic Evaluation | Not Implemented |
| Machine Learning Integration | Not Implemented |
| Human Evaluation Override | Not Implemented |
| Comprehensive Evaluation Accuracy Testing | Pending Validation |
| Academic Fairness Validation | Pending Validation |

### 13.14 Conclusion

lessyouknow implements deterministic automated evaluation
through exact option matching and keyword-based
theoretical answer assessment.

The implemented algorithms support immediate evaluation,
automatic score calculation and individual response
recording without external evaluation services.

The current implementation demonstrates the feasibility
of rule-based automated assessment while maintaining
minimal computational and infrastructure dependencies.

Further improvements in semantic understanding,
evaluation transparency, configurable scoring and human
oversight are required to support more advanced academic
assessment requirements.

---

## 14. Scoring and Analytics Logic

### 14.1 Overview

lessyouknow implements an automated scoring and analytics
mechanism that converts individual question evaluation
outcomes into assessment scores, performance percentages
and aggregated assessment statistics.

The scoring mechanism operates on the server side using
Python, while analytical calculations are performed
primarily through SQLite aggregation queries.

### 14.2 Scoring and Analytics Objectives

| Objective ID | Technical Objective |
|---|---|
| SAO-001 | Automate assessment score calculation |
| SAO-002 | Maintain consistent scoring behaviour |
| SAO-003 | Calculate individual question correctness |
| SAO-004 | Calculate assessment performance percentages |
| SAO-005 | Record assessment scores in the database |
| SAO-006 | Generate immediate assessment results |
| SAO-007 | Support historical assessment reporting |
| SAO-008 | Calculate aggregate assessment statistics |
| SAO-009 | Generate quiz-specific performance statistics |
| SAO-010 | Identify highest and lowest performance percentages |
| SAO-011 | Calculate average assessment performance |
| SAO-012 | Support performance visualization |
| SAO-013 | Maintain traceability between responses and scores |
| SAO-014 | Minimize manual score calculation |
| SAO-015 | Support performance comparison across quizzes of different lengths |

### 14.3 Scoring Architecture

| Property | Specification |
|---|---|
| Scoring Method | Binary Scoring |
| Scoring Execution | Server Side |
| Implementation Language | Python |
| Database Engine | SQLite |
| Maximum Marks per Question | 1 |
| Minimum Marks per Question | 0 |
| Negative Marking | Not Supported |
| Partial Marking | Not Supported |
| Question Weighting | Equal |
| Score Data Type | Integer |
| Percentage Calculation | SQL Arithmetic |
| Percentage Precision | Rounded to One Decimal Place |
| Statistical Processing | SQL Aggregation |
| Evaluation Execution | During Assessment Submission |
| Analytics Execution | During Dashboard Request |

### 14.4 Scoring and Analytics Components

| Component ID | Component | Responsibility |
|---|---|---|
| SAC-001 | Question Evaluator | Determine individual response correctness |
| SAC-002 | Score Accumulator | Calculate total awarded marks |
| SAC-003 | Maximum Score Calculator | Determine total available marks |
| SAC-004 | Attempt Recorder | Store assessment scores |
| SAC-005 | Response Recorder | Store individual evaluation outcomes |
| SAC-006 | Percentage Calculator | Calculate assessment performance percentages |
| SAC-007 | Result Renderer | Display immediate assessment results |
| SAC-008 | Results Aggregator | Retrieve historical assessment results |
| SAC-009 | Statistical Aggregator | Calculate overall performance statistics |
| SAC-010 | Quiz Analytics Processor | Calculate quiz-specific statistics |
| SAC-011 | Dashboard Renderer | Present aggregated performance information |
| SAC-012 | Detailed Report Generator | Present individual response evaluations |

These components represent logical responsibilities
within the existing application rather than independently
deployed software modules.

### 14.5 Scoring Business Rules

| Rule ID | Scoring Rule |
|---|---|
| SBR-001 | Each question carries one mark |
| SBR-002 | Correct responses receive one mark |
| SBR-003 | Incorrect responses receive zero marks |
| SBR-004 | Incorrect responses do not attract negative marks |
| SBR-005 | Partial marks are not awarded |
| SBR-006 | All supported question types carry equal marks |
| SBR-007 | Total score is the sum of individual correctness indicators |
| SBR-008 | Maximum score equals the number of assessment questions |
| SBR-009 | Minimum possible assessment score is zero |
| SBR-010 | Valid assessment scores cannot exceed maximum available marks |
| SBR-011 | Invalid submissions are rejected before score recording |
| SBR-012 | Successful submissions generate assessment attempt records |
| SBR-013 | Individual correctness indicators are stored separately |
| SBR-014 | Performance percentages are calculated from assessment scores and applicable question counts |
| SBR-015 | Assessment pass or fail classification is not implemented |

---

### 14.6 Mathematical Scoring Model

#### 14.6.1 Scoring Variables

| Variable | Definition |
|---|---|
| N | Total number of questions |
| C | Total number of correct responses |
| I | Total number of incorrect responses |
| S | Total awarded score |
| M | Maximum available score |
| P | Assessment performance percentage |
| Xi | Correctness indicator of question i |

#### 14.6.2 Individual Question Scoring

Each evaluated question produces a binary correctness
indicator.

$$
X_i =
\begin{cases}
1, & \text{if the response is correct} \\
0, & \text{if the response is incorrect}
\end{cases}
$$

Where:

$$
X_i \in \{0,1\}
$$

#### 14.6.3 Total Assessment Score

The total assessment score is calculated by summing
individual question correctness indicators.

$$
S = \sum_{i=1}^{N} X_i
$$

Since each correct response carries one mark:

$$
S = C
$$

#### 14.6.4 Maximum Available Score

The maximum available score is equal to the total
number of assessment questions.

$$
M = N \times 1
$$

Therefore:

$$
M = N
$$

#### 14.6.5 Incorrect Response Calculation

For a successfully completed assessment, the number
of incorrect responses can be derived as:

$$
I = N - C
$$

#### 14.6.6 Assessment Performance Percentage

The assessment performance percentage is calculated
using the following mathematical expression:

$$
P = \frac{S}{M} \times 100
$$

Where:

$$
M > 0
$$

The reporting and analytics queries round calculated
percentages to one decimal place.

#### 14.6.7 Scoring Constraints

For valid assessment submissions, the following
mathematical constraints apply:

$$
0 \leq S \leq M
$$

$$
0 \leq C \leq N
$$

$$
0 \leq I \leq N
$$

$$
C + I = N
$$

$$
0 \leq P \leq 100
$$

These constraints describe expected scoring behaviour
and are not all independently enforced through database
constraints.

### 14.7 Score Calculation Algorithm

#### 14.7.1 Algorithm Specifications

| Property | Specification |
|---|---|
| Algorithm ID | ALG-003 |
| Algorithm Name | Assessment Score Aggregation |
| Implementation Language | Python |
| Implementation Function | submit_created_quiz() |
| Input | Individual correctness indicators |
| Output | Total assessment score |
| Aggregation Method | Integer Addition |
| Initial Score | 0 |
| Time Complexity | O(N) |
| Auxiliary Space Complexity of Accumulator | O(1) |

#### 14.7.2 Algorithm Pseudocode

```text
BEGIN

    RETRIEVE assessment questions

    INITIALIZE score = 0

    SET total_questions = COUNT(questions)

    FOR EACH question IN questions

        RETRIEVE participant response

        IF response IS INVALID THEN
            RETURN validation_error
        END IF

        IF question_type = theory THEN
            is_correct = EVALUATE_THEORY(response)
        ELSE
            is_correct = EVALUATE_MCQ(response)
        END IF

        score = score + is_correct

        PREPARE individual response record

    END FOR

    INSERT assessment attempt

    INSERT individual response records

    COMMIT database transaction

    RETURN score AND total_questions

END
```

#### 14.7.3 Scoring Decision Table

| Decision ID | Total Questions | Correct | Incorrect | Score | Percentage |
|---|---:|---:|---:|---|---:|
| SCD-001 | 1 | 1 | 0 | 1/1 | 100% |
| SCD-002 | 1 | 0 | 1 | 0/1 | 0% |
| SCD-003 | 2 | 1 | 1 | 1/2 | 50% |
| SCD-004 | 3 | 1 | 2 | 1/3 | 33.3% |
| SCD-005 | 3 | 2 | 1 | 2/3 | 66.7% |
| SCD-006 | 4 | 3 | 1 | 3/4 | 75% |
| SCD-007 | 5 | 5 | 0 | 5/5 | 100% |
| SCD-008 | 5 | 4 | 1 | 4/5 | 80% |
| SCD-009 | 5 | 3 | 2 | 3/5 | 60% |
| SCD-010 | 5 | 2 | 3 | 2/5 | 40% |
| SCD-011 | 5 | 1 | 4 | 1/5 | 20% |
| SCD-012 | 5 | 0 | 5 | 0/5 | 0% |

The decision table represents mathematically expected
results rather than independently executed test cases.

---

### 14.8 Score Calculation Flowchart

**Figure 14.1 — Assessment Score Calculation Process**

```mermaid
flowchart TD
    A[Start Assessment Submission] --> B[Validate Participant Name]
    B --> C{Valid Name?}

    C -->|No| D[Return Validation Error]
    C -->|Yes| E[Retrieve Assessment Questions]

    E --> F{Assessment Available?}

    F -->|No| G[Return Not Found Error]
    F -->|Yes| H[Initialize Score to Zero]

    H --> I[Select Next Question]
    I --> J[Retrieve Participant Response]
    J --> K{Valid Response?}

    K -->|No| D
    K -->|Yes| L{Question Type?}

    L -->|MCQ| M[Evaluate Selected Option]
    L -->|Theory| N[Evaluate Keyword Coverage]

    M --> O{Correct Response?}
    N --> O

    O -->|Yes| P[Increment Score by One]
    O -->|No| Q[Retain Current Score]

    P --> R[Prepare Individual Response Record]
    Q --> R

    R --> S{More Questions?}

    S -->|Yes| I
    S -->|No| T[Insert Assessment Attempt]

    T --> U[Insert Individual Response Records]
    U --> V[Commit Database Transaction]
    V --> W[Render Assessment Result]
    W --> X[Complete Assessment]
```

### 14.9 Illustrative Score Calculation

#### 14.9.1 Assessment Configuration

| Property | Value |
|---|---|
| Assessment Title | Python Fundamentals |
| Participant Name | Sample Student |
| Total Questions | 5 |
| Multiple-Choice Questions | 3 |
| Theoretical Questions | 2 |
| Marks per Question | 1 |
| Maximum Available Marks | 5 |
| Negative Marking | Disabled |
| Partial Marking | Disabled |

#### 14.9.2 Individual Question Evaluation

| Question ID | Question Type | Evaluation Result | Correctness Indicator | Awarded Marks |
|---|---|---|---:|---:|
| Q-001 | MCQ | Correct | 1 | 1 |
| Q-002 | MCQ | Incorrect | 0 | 0 |
| Q-003 | Theory | Correct — 80% Keyword Coverage | 1 | 1 |
| Q-004 | MCQ | Correct | 1 | 1 |
| Q-005 | Theory | Correct — 60% Keyword Coverage | 1 | 1 |
| Total | Mixed | 4 Correct, 1 Incorrect | 4 | 4 |

#### 14.9.3 Total Score Calculation

$$
S = X_1 + X_2 + X_3 + X_4 + X_5
$$

$$
S = 1 + 0 + 1 + 1 + 1
$$

$$
S = 4
$$

#### 14.9.4 Maximum Score Calculation

$$
M = 5 \times 1
$$

$$
M = 5
$$

#### 14.9.5 Performance Percentage Calculation

$$
P = \frac{4}{5} \times 100
$$

$$
P = 80\%
$$

#### 14.9.6 Final Assessment Summary

| Performance Metric | Calculated Value |
|---|---:|
| Total Questions | 5 |
| Attempted Questions | 5 |
| Correct Responses | 4 |
| Incorrect Responses | 1 |
| Maximum Marks | 5 |
| Obtained Marks | 4 |
| Performance Percentage | 80% |
| MCQ Accuracy | 66.7% |
| Theoretical Question Accuracy | 100% |

The assessment configuration and participant information
are fictional and provided exclusively for technical
illustration.

Question-type accuracy values are derived for explanatory
purposes and are not confirmed as separately displayed
application metrics.

---

### 14.10 Performance Analytics Architecture

lessyouknow generates assessment analytics through SQLite
aggregation queries executed during dashboard requests.

The analytics mechanism retrieves stored assessment
records and calculates statistical performance indicators
without requiring an external analytics service.

#### 14.10.1 Analytics Specifications

| Property | Specification |
|---|---|
| Analytics Type | Descriptive Analytics |
| Processing Method | Database Aggregation |
| Database Engine | SQLite |
| Backend Function | teacher_dashboard() |
| Application Route | /dashboard |
| HTTP Method | GET |
| Processing Frequency | On Dashboard Request |
| Data Source | SQLite Database |
| Aggregation Language | SQL |
| Percentage Precision | One Decimal Place |
| External Analytics Dependency | None |
| Predictive Analytics | Not Implemented |

#### 14.10.2 Analytics Metrics Inventory

| Metric ID | Performance Metric | SQL Operation |
|---|---|---|
| SAM-001 | Total Quizzes | COUNT() |
| SAM-002 | Total Assessment Attempts | COUNT() |
| SAM-003 | Average Performance Percentage | AVG() |
| SAM-004 | Highest Performance Percentage | MAX() |
| SAM-005 | Lowest Performance Percentage | MIN() |
| SAM-006 | Quiz-Specific Attempt Count | COUNT() |
| SAM-007 | Quiz-Specific Average Performance | AVG() |
| SAM-008 | Question Count per Quiz | COUNT() |

### 14.11 Statistical Calculation Model

#### 14.11.1 Statistical Variables

| Variable | Definition |
|---|---|
| Q | Total number of quizzes |
| A | Number of eligible assessment attempts |
| Si | Score of assessment attempt i |
| Mi | Current question count of the associated quiz |
| Pi | Performance percentage of assessment attempt i |
| Pavg | Average performance percentage |
| Pmax | Highest performance percentage |
| Pmin | Lowest performance percentage |

#### 14.11.2 Individual Attempt Percentage

For each eligible assessment attempt:

$$
P_i = \frac{S_i}{M_i} \times 100
$$

Where:

$$
M_i > 0
$$

#### 14.11.3 Average Performance Percentage

The average performance percentage is calculated using
the arithmetic mean of individual attempt percentages.

$$
P_{avg} = \frac{\sum_{i=1}^{A} P_i}{A}
$$

Where:

$$
A > 0
$$

Each eligible assessment attempt contributes equally
to the average, regardless of assessment length.

#### 14.11.4 Highest Performance Percentage

$$
P_{max} = \max(P_1,P_2,\ldots,P_A)
$$

This metric identifies the highest performance
percentage among eligible assessment attempts.

#### 14.11.5 Lowest Performance Percentage

$$
P_{min} = \min(P_1,P_2,\ldots,P_A)
$$

This metric identifies the lowest performance
percentage among eligible assessment attempts.

#### 14.11.6 Empty Dataset Behaviour

When no eligible assessment attempts exist, SQLite
aggregation functions behave as follows:

| Aggregate Function | Empty Dataset Result |
|---|---|
| COUNT() | 0 |
| AVG() | NULL |
| MAX() | NULL |
| MIN() | NULL |

The presentation layer must appropriately handle
unavailable statistical values.

Exact empty-state rendering requires separate
interface verification.

#### 14.11.7 Analytics Calculation Limitation

The current dashboard calculates performance percentages
using the current question count of each associated quiz.

Historical reporting uses the number of recorded
individual responses for each assessment attempt.

If question counts are subsequently modified, these
calculation methods may produce inconsistent historical
performance percentages.

Storing the original maximum assessment score alongside
each attempt is a proposed future improvement.

---

### 14.12 Illustrative Statistical Calculation

#### 14.12.1 Sample Assessment Dataset

The following fictional dataset demonstrates the
calculation of dashboard performance metrics.

| Attempt ID | Participant | Assessment | Score | Maximum Marks | Percentage |
|---|---|---|---:|---:|---:|
| ATT-001 | Student A | Python Basics | 4 | 5 | 80% |
| ATT-002 | Student B | Python Basics | 3 | 5 | 60% |
| ATT-003 | Student C | Database Fundamentals | 4 | 4 | 100% |
| ATT-004 | Student D | Python Basics | 2 | 5 | 40% |
| ATT-005 | Student E | Web Development | 4 | 5 | 80% |

#### 14.12.2 Total Assessment Attempts

$$
A = 5
$$

#### 14.12.3 Total Available Quizzes

$$
Q = 3
$$

#### 14.12.4 Average Performance Calculation

$$
P_{avg} = \frac{80+60+100+40+80}{5}
$$

$$
P_{avg} = \frac{360}{5}
$$

$$
P_{avg} = 72\%
$$

#### 14.12.5 Highest Performance Calculation

$$
P_{max} = \max(80,60,100,40,80)
$$

$$
P_{max} = 100\%
$$

#### 14.12.6 Lowest Performance Calculation

$$
P_{min} = \min(80,60,100,40,80)
$$

$$
P_{min} = 40\%
$$

#### 14.12.7 Calculated Dashboard Metrics

| Performance Indicator | Calculated Value |
|---|---:|
| Total Quizzes | 3 |
| Total Assessment Attempts | 5 |
| Average Performance | 72% |
| Highest Performance | 100% |
| Lowest Performance | 40% |

### 14.13 Quiz-Specific Performance Analytics

#### 14.13.1 Quiz-Specific Average Calculation

For an individual quiz containing multiple assessment
attempts, the average performance is calculated using
the percentages associated with that quiz.

$$
P_{quiz} = \frac{\sum_{i=1}^{A_q}P_i}{A_q}
$$

Where:

- Aq represents the number of eligible attempts
  associated with the selected quiz.
- Pi represents an individual attempt percentage.
- Aq must be greater than zero.

#### 14.13.2 Python Basics Calculation

$$
P_{quiz} = \frac{80+60+40}{3}
$$

$$
P_{quiz} = 60\%
$$

#### 14.13.3 Quiz-Specific Performance Summary

| Quiz Title | Questions | Attempts | Average Performance |
|---|---:|---:|---:|
| Python Basics | 5 | 3 | 60% |
| Database Fundamentals | 4 | 1 | 100% |
| Web Development | 5 | 1 | 80% |

#### 14.13.4 Aggregation Method Clarification

The overall performance average is calculated from
individual assessment attempt percentages rather than
an unweighted average of quiz-specific averages.

This ensures that every eligible assessment attempt
contributes equally to the overall performance metric.

The dataset and calculations presented in this section
are illustrative examples and do not represent actual
participant records or executed database test results.

---

### 14.14 Analytics Processing Workflow

#### 14.14.1 Analytics Processing Stages

| Stage ID | Processing Stage | Description |
|---|---|---|
| APS-001 | Dashboard Request | Receive HTTP GET request |
| APS-002 | Database Connection | Establish SQLite connection |
| APS-003 | Question Aggregation | Calculate question counts per quiz |
| APS-004 | Attempt Retrieval | Retrieve eligible assessment attempts |
| APS-005 | Percentage Calculation | Calculate individual performance percentages |
| APS-006 | Attempt Aggregation | Calculate total eligible attempts |
| APS-007 | Average Calculation | Calculate average performance |
| APS-008 | Maximum Calculation | Identify highest performance |
| APS-009 | Minimum Calculation | Identify lowest performance |
| APS-010 | Quiz Count Retrieval | Calculate total available quizzes |
| APS-011 | Quiz-Specific Aggregation | Calculate individual quiz statistics |
| APS-012 | Database Disconnection | Close database connection |
| APS-013 | Template Rendering | Populate dashboard template |
| APS-014 | Response Generation | Return HTML response |

These stages represent the logical processing workflow.
Multiple aggregation operations are performed within
individual SQL queries.

#### 14.14.2 Analytics Processing Flowchart

**Figure 14.2 — Dashboard Analytics Processing Workflow**

```mermaid
flowchart TD
    A[Dashboard Request] --> B[Invoke teacher_dashboard]
    B --> C[Establish Database Connection]

    C --> D[Calculate Question Counts per Quiz]
    D --> E[Join Assessment Attempts]
    E --> F[Calculate Performance Percentages]

    F --> G[Aggregate Overall Statistics]

    G --> H[Total Eligible Attempts]
    G --> I[Average Performance]
    G --> J[Highest Performance]
    G --> K[Lowest Performance]

    H --> L[Collect Overall Statistics]
    I --> L
    J --> L
    K --> L

    L --> M[Retrieve Total Quiz Count]
    M --> N[Calculate Quiz-Specific Statistics]
    N --> O[Retrieve Aggregated Results]

    O --> P[Close Database Connection]
    P --> Q[Pass Statistics to Dashboard Template]
    Q --> R[Render Dashboard HTML]
    R --> S[Return HTTP Response]
    S --> T[Complete Request]
```

### 14.15 SQL Aggregation Functions

| Function ID | SQL Function | Application Purpose |
|---|---|---|
| SAF-001 | COUNT() | Calculate record counts |
| SAF-002 | AVG() | Calculate average performance |
| SAF-003 | MAX() | Retrieve highest performance |
| SAF-004 | MIN() | Retrieve lowest performance |
| SAF-005 | ROUND() | Control numerical precision |

### 14.16 Database Relationship Operations

| Operation ID | SQL Operation | Application Purpose |
|---|---|---|
| SRO-001 | INNER JOIN | Associate eligible attempts with question counts |
| SRO-002 | LEFT JOIN | Retain quizzes without assessment attempts |
| SRO-003 | GROUP BY | Group records by quiz identifier |
| SRO-004 | ORDER BY | Arrange quiz statistics by descending quiz identifier |
| SRO-005 | Subquery | Calculate intermediate question counts |
| SRO-006 | Arithmetic Expression | Calculate assessment percentages |

The analytics architecture delegates statistical
aggregation to SQLite, reducing the requirement for
manual iteration over individual assessment records
within Python.

Actual performance improvements have not been
independently benchmarked.

---

### 14.17 Scoring and Analytics Limitations

| Limitation ID | Technical Limitation | Potential Impact |
|---|---|---|
| SAL-001 | Fixed marks per question | Limited assessment flexibility |
| SAL-002 | Absence of partial marking | Reduced grading granularity |
| SAL-003 | Absence of negative marking | Limited competitive examination support |
| SAL-004 | Absence of configurable passing criteria | No automatic pass or fail classification |
| SAL-005 | Absence of participant authentication | Unverified participant identity |
| SAL-006 | Multiple submissions permitted | Potential distortion of performance statistics |
| SAL-007 | Absence of date-based filtering | Limited historical analysis |
| SAL-008 | Absence of question-level analytics | Limited identification of difficult questions |
| SAL-009 | Absence of report export | Restricted external reporting |
| SAL-010 | Absence of predictive analytics | No automated performance forecasting |
| SAL-011 | Absence of historical maximum score storage | Potential historical reporting inconsistencies |
| SAL-012 | Absence of analytics caching | Repeated database aggregation |
| SAL-013 | Unverified large-dataset performance | Potential dashboard response delays |
| SAL-014 | Absence of role-based access control | Unauthorized assessment information exposure |
| SAL-015 | Non-durable hosted database storage | Potential loss of historical statistics |

### 14.18 Proposed Scoring and Analytics Enhancements

| Enhancement ID | Proposed Enhancement | Proposed Priority |
|---|---|---|
| SAE-001 | Configurable question marks | High |
| SAE-002 | Partial marking support | High |
| SAE-003 | Configurable passing percentage | High |
| SAE-004 | Historical maximum score storage | High |
| SAE-005 | Participant authentication | High |
| SAE-006 | Role-based analytics access | High |
| SAE-007 | Durable database storage | High |
| SAE-008 | Duplicate submission management | High |
| SAE-009 | Question-level performance analytics | Medium |
| SAE-010 | Date-based performance filtering | Medium |
| SAE-011 | CSV and PDF report export | Medium |
| SAE-012 | Participant performance trends | Medium |
| SAE-013 | Negative marking configuration | Medium |
| SAE-014 | Assessment difficulty analysis | Medium |
| SAE-015 | Score distribution visualization | Medium |
| SAE-016 | Analytics query optimization | Medium |
| SAE-017 | Analytics caching | Future |
| SAE-018 | Personalized learning recommendations | Future |
| SAE-019 | Predictive performance analytics | Future |
| SAE-020 | Advanced institutional reporting | Future |

The enhancement priorities are proposed planning
recommendations and have not received formal approval.

### 14.19 Scoring and Analytics Implementation Summary

| Capability | Implementation Status |
|---|---|
| Automated Score Calculation | Implemented |
| Individual Question Scoring | Implemented |
| Mixed Assessment Scoring | Implemented |
| Immediate Score Presentation | Implemented |
| Assessment Score Recording | Implemented |
| Individual Response Recording | Implemented |
| Performance Percentage Calculation | Implemented |
| Total Quiz Count | Implemented |
| Assessment Attempt Count | Implemented |
| Average Performance Calculation | Implemented |
| Highest Performance Calculation | Implemented |
| Lowest Performance Calculation | Implemented |
| Quiz-Specific Analytics | Implemented |
| Historical Assessment Reports | Implemented |
| Detailed Response Reports | Implemented |
| Configurable Scoring | Not Implemented |
| Partial Marking | Not Implemented |
| Negative Marking | Not Implemented |
| Automated Pass or Fail Classification | Not Implemented |
| Predictive Analytics | Not Implemented |
| Comprehensive Statistical Accuracy Testing | Pending Validation |
| Large-Dataset Performance Testing | Validated (Local - 1000 attempts) |

### 14.20 Conclusion

lessyouknow implements an automated scoring and descriptive
analytics mechanism using Python and SQLite.

The implementation supports individual response
evaluation, assessment score calculation, immediate
result presentation, historical reporting and
aggregated performance analysis.

The current architecture provides the fundamental
capabilities required for prototype-level assessment
management and performance monitoring.

Further enhancements in scoring flexibility, access
control, historical data integrity, analytical depth
and database scalability are required before broader
institutional adoption.

---

## 15. Data Validation and Integrity

### 15.1 Overview

lessyouknow implements multiple validation mechanisms to
maintain application reliability, prevent invalid data
submission and preserve assessment data integrity.

Validation is performed through frontend form controls,
backend request validation, application-level business
rules and database constraints.

### 15.2 Validation Objectives

| Objective ID | Validation Objective |
|---|---|
| VDO-001 | Prevent incomplete assessment creation |
| VDO-002 | Prevent invalid participant submissions |
| VDO-003 | Enforce supported input lengths |
| VDO-004 | Prevent duplicate MCQ options |
| VDO-005 | Validate theoretical evaluation keywords |
| VDO-006 | Maintain assessment data consistency |
| VDO-007 | Prevent invalid resource identification |
| VDO-008 | Restrict oversized HTTP requests |
| VDO-009 | Prevent duplicate submitted form fields |
| VDO-010 | Preserve relationships between assessment records |

### 15.3 Validation Architecture

| Layer | Validation Mechanism | Responsibility |
|---|---|---|
| Frontend | HTML Form Validation | Basic input completeness |
| Request Layer | Flask before_request | Request-level validation |
| Application Layer | Python Conditional Logic | Business rule enforcement |
| Database Layer | SQLite Constraints | Structural data integrity |

Frontend validation improves usability but does not
replace server-side validation.

Server-side validation remains responsible for enforcing
implemented application rules.

### 15.4 Validation Workflow

**Figure 15.1 — Data Validation Workflow**

```mermaid
flowchart TD
    A[Participant Input] --> B[Frontend Validation]
    B --> C{Valid Input?}

    C -->|No| D[Display Validation Feedback]
    C -->|Yes| E[Submit HTTP Request]

    E --> F[Request-Level Validation]
    F --> G{Valid Request?}

    G -->|No| H[Return HTTP Error]
    G -->|Yes| I[Application-Level Validation]

    I --> J{Business Rules Satisfied?}

    J -->|No| H
    J -->|Yes| K[Execute Database Operations]

    K --> L{Database Constraints Satisfied?}

    L -->|No| M[Database Operation Fails]
    L -->|Yes| N[Commit Transaction]

    N --> O[Return Successful Response]

```

## 16. Error and Exception Handling

lessyouknow implements centralized error handling using
Flask error handlers and application-level validation.

| HTTP Status | Error | Handling Mechanism |
|---|---|---|
| 400 | Bad Request | Input validation feedback |
| 401 | Unauthorized | Teacher credential challenge |
| 403 | Forbidden | Invalid or missing CSRF token |
| 404 | Not Found | Custom error page |
| 413 | Request Too Large | Custom error page |
| 500 | Internal Server Error | Default Flask handling |

### 16.1 Implemented Mechanisms

- Invalid input rejection.
- Missing resource handling.
- Oversized request rejection.
- User-friendly validation messages.

### 16.2 Future Improvements

- Centralized exception logging.
- Explicit database transaction rollback.
- Custom internal server error pages.
- Automated error monitoring.

---

## 17. Security Architecture

lessyouknow implements basic application-level security
controls through Flask and SQLite.

### 17.1 Security Controls

| Security Mechanism | Status |
|---|---|
| Parameterized SQL Queries | Implemented |
| Server-Side Input Validation | Implemented |
| Request Size Restrictions | Implemented |
| Jinja2 Automatic HTML Escaping | Implemented |
| HTTPS Deployment | Implemented |
| User Authentication | Partially Implemented |
| Role-Based Access Control | Partially Implemented |
| CSRF Protection | Implemented |
| Rate Limiting | Not Implemented |

### 17.2 Security Limitations

`app/security.py` checks HTTP Basic credentials for creation, results, attempt details and the dashboard. The username is `teacher`. An empty or absent `EVALORA_PASSWORD` denies access. Use HTTPS on Render and configure a separate, stable `EVALORA_SECRET` for signing Flask sessions. A randomly generated fallback can invalidate tokens across workers or restarts.

Forms send a session-bound CSRF token on POST. A missing or invalid token returns 403. This check also applies to anonymous participation; it does not verify student identity. Cookies use HttpOnly and SameSite=Lax, with Secure enabled on Render. Non-static responses use `no-store`.

One shared credential cannot establish ownership or provide individual audit trails. Use fictional records only.

### 17.3 Future Improvements

- User authentication and authorization.
- Add rate limiting and extend CSRF regression testing.
- Secure session management.
- Security testing and vulnerability monitoring.

---

## 18. Performance and Scalability

lessyouknow uses Flask, SQLite and Gunicorn to process
assessment requests and generate results.

### 18.1 Proposed Performance Targets

| Metric | Target |
|---|---|
| Page Response Time (P95) | ≤ 3 seconds |
| Assessment Submission (P95) | ≤ 2 seconds |
| Concurrent Participants | 50 |
| Request Success Rate | ≥ 99% |

Local evidence appears in §19.2. Hosted performance remains unverified.

### 18.2 Scalability Limitations

- SQLite concurrent write restrictions.
- Limited free hosting resources.
- Unpaginated assessment records.
- Hosting cold-start delays.

### 18.3 Future Improvements

- PostgreSQL migration.
- Database indexing and query optimization.
- Pagination and caching.
- Load testing and performance monitoring.

---

## 19. Concurrent User Management

lessyouknow supports multiple user requests through
Gunicorn and Flask.

### 19.1 Concurrency Mechanisms

- Independent HTTP request processing.
- Separate database connections per database operation workflow.
- Transaction-based assessment storage.
- Frontend duplicate submission protection.

### 19.2 Local burst results — 23 December 2026

| Concurrent POSTs | Successful | P95 (seconds) |
|---:|---:|---:|
| 10 | 10 | 0.243 |
| 25 | 25 | 0.591 |
| 50 | 50 | 1.197 |

All 85 submissions were recorded. Integrity and foreign-key checks reported no errors. These single bursts preceded security changes. Repeat with fresh session tokens and authenticated teacher requests before applying the figures to the new build.

A separate dataset held 1,000 attempts and 5,000 answers, not 1,000 simultaneous users. Across 30 measured GETs per page after warm-up, P95 was 7.0 ms (home), 9.6 ms (library), 6.6 ms (creation form), 34.1 ms (dashboard) and 43.7 ms (results). All 150 succeeded. Creation POST latency was not measured.
### 19.3 Limitations

SQLite permits only one active writer at a time.
Maximum concurrent user capacity remains unverified
until controlled load testing is completed.

---

## 20. Hosting and Deployment Architecture

lessyouknow is deployed on Render using GitHub repository
integration and Gunicorn.

### 20.1 Deployment Configuration

| Property | Configuration |
|---|---|
| Hosting Platform | Render |
| Hosting Plan | Free |
| Source Repository | GitHub |
| Deployment Branch | main |
| Runtime | Python |
| Application Server | Gunicorn |
| Build Command | pip install -r requirements.txt |
| Start Command | gunicorn app:app |
| Database | SQLite |
| Protocol | HTTPS |

### 20.2 Application URL

https://online-quiz-platform-im2n.onrender.com

### 20.3 Hosting Limitations

After the reported successful CI run and merge of PR #2, Render deployed `aac7493` from `main`. Temporary HTTP 429 and 502 responses were observed. Service resumed without manual intervention, but previously visible quizzes and attempts were missing. The cause was not established. Preserve needed records before redeployment; a local SQLite backup cannot restore unrelated hosted records.


- Cold starts after inactivity.
- Limited computing resources.
- Non-persistent local database storage.
- Potential data loss during redeployment or restart.

---

## 21. Continuous Integration and Continuous Deployment

### 21.1 Continuous Integration

lessyouknow uses GitHub Actions to automate testing.

| Configuration | Value |
|---|---|
| Workflow File | .github/workflows/ci.yml |
| Trigger | Push and pull requests targeting main |
| Execution Environment | Ubuntu Latest |
| Python Version | 3.11 |
| Testing Framework | unittest |
| Automated Test Cases | 22 |

### 21.2 Continuous Deployment

Render handles deployment through GitHub integration.
The GitHub Actions workflow performs testing only
and does not directly execute deployment.

### 21.3 Future Improvements

- Enforce successful CI checks before deployment.
- Automated security scanning.
- Deployment rollback procedures.

---

## 22. Version Control Strategy

lessyouknow uses Git for version control and GitHub
for remote repository management.

### 22.1 Repository Configuration

| Property | Value |
|---|---|
| Repository | online-quiz-platform |
| Version Control | Git |
| Repository Hosting | GitHub |
| Primary Branch | main |
| Documentation Branch | docs/final-project-closure |

### 22.2 Version Control Practices

- Descriptive commit messages.
- Incremental feature development.
- Separate documentation branch.
- Remote repository synchronization.
- Exclusion of cache files and local databases.

### 22.3 Future Improvements

- Feature-specific branches.
- Mandatory pull request reviews.
- Branch protection rules.
- Semantic versioning and release tags.

---

## 23. Testing Architecture

lessyouknow uses Python's unittest framework and Flask
test client for automated application testing.

### 23.1 Testing Configuration

| Property | Value |
|---|---|
| Testing Framework | unittest |
| Test File | app/tests/test_app.py |
| Test Database | Temporary SQLite Database |
| Total Automated Tests | 22 |
| Tests Passed | 22 |
| Tests Failed | 0 |
| Last Local Execution Time | 1.758 seconds |
| CI Integration | GitHub Actions |

### 23.2 Test Execution Command

    python -m unittest discover -s app/tests -v

### 23.3 Testing Coverage

- Quiz creation and submission.
- Automated answer evaluation.
- Input validation.
- Dashboard and results accessibility.
- Invalid resource handling.

### 23.4 Validation evidence and remaining work

The reported local suite grew from 19 to 22 passing tests. Separately, [the test inventory](test-cases.md) records 88 passes, 10 historical local passes and two partial checks. TC-080 covered theory page source only. TC-081 remains open after a desktop Chrome sign-in prompt disappeared. Selected Edge, Firefox, Android, iPhone Safari and tablet workflows succeeded. TC-078 and TC-079 passed on security retest.

Remaining work:


- Repeat load testing with security enabled and measure sustained capacity.
- Security testing.
- Cross-browser compatibility testing.
- Code coverage measurement.

---

## 24. Monitoring and Logging

lessyouknow relies on Flask, Gunicorn and Render for
basic application logging and diagnostics.

### 24.1 Monitoring Mechanisms

| Mechanism | Status |
|---|---|
| Flask Development Logs | Available |
| Gunicorn Server Logs | Available |
| Render Deployment Logs | Available |
| Automated Error Alerts | Not Implemented |
| Application Performance Monitoring | Not Implemented |

### 24.2 Future Improvements

- Centralized application logging.
- Automated error notifications.
- Resource utilization monitoring.
- Application uptime monitoring.

---

## 25. Backup and Recovery

lessyouknow uses GitHub for source code recovery.
Database backup automation is not currently implemented.

### 25.1 Recovery Mechanisms

| Mechanism | Status |
|---|---|
| Source Code Version History | Available |
| Git-Based Code Recovery | Available |
| Automated Database Backup | Not Implemented |
| Persistent Hosted Storage | Not Implemented |
| Disaster Recovery Testing | Pending |

### 25.2 Future Improvements

- Scheduled database backups.
- Persistent cloud database storage.
- Automated recovery procedures.
- Periodic backup restoration testing.

---

## 26. Technical Limitations

The current lessyouknow prototype has the following
technical limitations.

| ID | Limitation | Impact |
|---|---|---|
| TL-001 | SQLite concurrent write restrictions | Limited scalability |
| TL-002 | Non-persistent hosted storage | Potential data loss |
| TL-003 | Shared teacher credential | No individual attribution |
| TL-004 | Keyword-based evaluation | Limited contextual accuracy |
| TL-005 | Five-question creation limit | Restricted assessment length |
| TL-006 | Fixed scoring mechanism | Limited customization |
| TL-007 | Free hosting restrictions | Possible cold-start delays |
| TL-008 | No automated database backups | Limited recovery capability |
| TL-009 | Unverified concurrent capacity | Unknown maximum user capacity |
| TL-010 | No role-based access control | Restricted data privacy |

---

## 27. Future Technical Enhancements

| ID | Proposed Enhancement | Priority |
|---|---|---|
| TE-001 | User authentication | High |
| TE-002 | Role-based access control | High |
| TE-003 | PostgreSQL integration | High |
| TE-004 | Automated database backups | High |
| TE-005 | Concurrent user performance optimization | High |
| TE-006 | Customizable assessment scoring | Medium |
| TE-007 | Timed assessments | Medium |
| TE-008 | PDF and CSV report export | Medium |
| TE-009 | Advanced performance analytics | Medium |
| TE-010 | AI-assisted theoretical evaluation | Future |

These enhancements and priorities are proposed
and have not yet been formally approved.

---

## 28. Technical Requirements Traceability

| ID | Requirement | Technical Implementation | Status |
|---|---|---|---|
| TRT-001 | Quiz Creation | Flask and SQLite | Implemented |
| TRT-002 | MCQ Evaluation | Exact Answer Matching | Implemented |
| TRT-003 | Theoretical Evaluation | Regex Keyword Matching | Implemented |
| TRT-004 | Automatic Scoring | Python Scoring Logic | Implemented |
| TRT-005 | Response Tracking | SQLite Attempt Records | Implemented |
| TRT-006 | Performance Analytics | SQL Aggregation | Implemented |
| TRT-007 | Input Validation | Flask and Python | Implemented |
| TRT-008 | Automated Testing | Python unittest | Implemented |
| TRT-009 | Cloud Deployment | Render and Gunicorn | Implemented |
| TRT-010 | Continuous Integration | GitHub Actions | Implemented |
| TRT-011 | Concurrent User Capacity | Load Testing | Validated (Local - up to 50 concurrent users) |
| TRT-012 | Persistent Storage | Cloud Database | Planned |
| TRT-013 | User Authentication | app/security.py | Partially Implemented |

Detailed requirement-to-test mapping will be maintained
in the Requirements Traceability Matrix (RTM).

---

## 29. Review and Approval

### 29.1 Document Review Status

| Property | Details |
|---|---|
| Document ID | EVALORA-TRD-001 |
| Version | 1.1 |
| Prepared By | Prajit D. Sukumar |
| Preparation Date | 23 December 2026 |
| Document Status | Draft – Pending Review |
| Technical Review | Pending |
| Final Approval | Pending |

### 29.2 Approval Register

| Role | Name | Status |
|---|---|---|
| Document Author | Prajit D. Sukumar | Prepared |
| Technical Reviewer | To Be Assigned | Pending |
| Project Supervisor | To Be Confirmed | Pending |

### 29.3 Conclusion

This document describes the technical architecture,
implementation, infrastructure, testing and limitations
of the lessyouknow Online Quiz Platform.

The document remains subject to technical review,
validation and formal approval.

---

**End of Technical Requirements Document**

**lessyouknow — find out how much.**

## Feature extension — Bulk import and question allocation

The technical design, schema additions, migration and transaction rules for bulk import and question allocation are in the [feature SDLC change record](bulk-import-allocation.md#4-technical-design). The original technical baseline is preserved.
