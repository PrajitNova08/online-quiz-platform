# lessyouknow security review

Version 1.0 | 24 December 2026 | Draft for review
Reported application baseline: `aac7493` | Scope: internship prototype

## 1. Scope and evidence

This review covers [initialization](../app/__init__.py), [request controls](../app/security.py) and the [local regression harness](../performance/security_retest.py). The uploaded harness was named `security_retest(1).py`; links assume the repository name without the download suffix. The source snapshots were not matched to a commit. Results below are previously reported, not a new execution. Route bodies, templates, deployment settings and raw test reports were not independently reviewed here.

## 2. Access and request processing

Flask creates the application and imports project and security. The security module registers a template helper and request hooks. Within its before-request hook, POST validation precedes endpoint authentication. A request failing both checks can therefore receive 403 before any password challenge.

| Flask endpoint | Protected operation | Required credential |
|---|---|---|
| `create` | Open or submit quiz creation | Shared teacher login |
| `teacher_dashboard` | View analytics | Shared teacher login |
| `view_results` | List attempts | Shared teacher login |
| `attempt_detail` | Read an individual report | Shared teacher login |

The hook requires HTTP Basic, username `teacher`, and a nonempty configured password. It compares password bytes using `secrets.compare_digest`. Missing or incorrect credentials produce HTTP 401 with a Basic challenge in the lessyouknow realm. An empty configured password denies access. Use HTTPS outside loopback: Basic credentials are encoded, not encrypted.

Only the four named endpoints receive this check. Student participation does not require a teacher credential. A student name is not proof of identity. The shared credential cannot distinguish teachers, enforce ownership or attribute activity to a specific person. New or renamed endpoints need explicit review.

## 3. Form and session controls

The template helper creates a session `_csrf` value with `secrets.token_urlsafe(32)` and reuses it for that session. POST handlers require the matching form field. Missing, empty or mismatched tokens trigger HTTP 403. The comparison uses `compare_digest`. This is a session-token check, not an Origin allowlist or a single-use submission guard. It does not cover other HTTP methods. Keep GET read-only and review any future PUT, PATCH or DELETE handlers.

| Setting | Behaviour | Operational check |
|---|---|---|
| `EVALORA_PASSWORD` | Empty by default | Store a strong unique password outside Git. Rotate after suspected exposure. |
| `EVALORA_SECRET` | Falls back to `secrets.token_hex(32)` | Set a stable random signing key across workers. Different keys can invalidate sessions and form tokens. |
| `RENDER` | Any nonempty value enables Secure cookies, including the string `false` | Inspect the hosted Set-Cookie header over HTTPS. |
| Session cookie | HttpOnly and SameSite=Lax | JavaScript cannot read the cookie directly. This does not eliminate XSS. |
| Cache policy | Non-static endpoints receive `Cache-Control: no-store` | Verify protected responses and error pages. This does not clear cached Basic credentials. |

Do not store secrets in Flask's client-side signed session. Keep credentials, database copies and unredacted diagnostic output out of version control. Configure local and hosted secrets separately.

## 4. Validation and exposure checks

| Cases | What the harness checks | Evidence boundary |
|---|---|---|
| TC-041, TC-043–055 | Field lengths and a large request expecting 413 | TC-042 is skipped; this run does not establish overlong-title rejection. |
| TC-071 | SQL-like title stored literally alongside the original quiz | One input path only. Inspect production SQL bindings separately. |
| TC-072 | Script-like title appears as text rather than script content in the library | HTML parsing only. A prior Firefox observation supports that view, not all templates. |
| TC-073–077 | Duplicate title, invalid question type or answer, negative and oversized IDs | Selected malformed requests only. |
| TC-080 | Searches participant HTML for known answer markers | Partial. Inspect actual MCQ values, scripts and hidden attributes before closing. |

Input limits, SQL parameter binding and context-appropriate output escaping serve different purposes. The harness does not prove global sanitisation, injection resistance or safe rendering in every context.

## 5. Regression evidence

| Case | Reported before patch | Reported after patch | Interpretation |
|---|---|---|---|
| TC-078 | Anonymous results request returned 200 | PASS | The assertion accepts 401, 403 or a login redirect. The current hook specifies 401 for an anonymous GET. |
| TC-079 | Cross-site creation request returned 200 | PASS | Authenticated POST without a token returned 403 and left no quiz row. The test does not isolate Origin enforcement. |

Reported local run: **53 PASS, 4 PARTIAL, 13 MANUAL, 0 FAIL** across 70 entries. The range is TC-020 through TC-090 excluding TC-042. This is a mixed functional and security run, not 70 security tests. Partial cases cover report labels (029), IST clock only (035), library HTML (072) and answer markers (080). Manual entries are 036–038 and 081–090. Browser evidence belongs in [test cases](test-cases.md); it does not change the harness output.

### Reproduce locally

From the repository root, use a disposable development checkout with Flask and Beautiful Soup installed. Confirm that the script retains its temporary-copy and database-path checks before running it. Never point its cleanup operations at a real database.

```powershell
python -m pip show Flask beautifulsoup4
python performance\security_retest.py
```

The harness copies application code into a temporary directory, excludes common database files, imports the copy and checks the resolved database path before clearing four tables between cases. It creates separate teacher and student test clients, generates disposable credentials and disables Secure cookies. It cannot verify hosted TLS, browser cookie behaviour or real credentials. Review the printed counts and timestamped JSON in the repository's parent directory for FAIL and ERROR entries; a normal process exit alone is insufficient. Redact response fragments before sharing.

## 6. Residual risks and actions

Severity ratings are proposed review priorities, not measured scores. Use synthetic records for demonstrations until the high-priority risks are addressed.

| Priority | Risk | Recommended action and acceptance evidence |
|---|---|---|
| High | Shared credentials expose all protected reports to any holder | Introduce individual accounts and ownership checks. Demonstrate that one teacher cannot read another's reports. |
| High | A new sensitive endpoint may bypass the name list | Inventory routes and test anonymous, invalid and valid credentials on each protected operation. |
| High | Hosted SQLite records may disappear | Retain SQLite for the demo. Missing records were reported after a service interruption; cause remains unknown. Require durable storage and a successful restore drill before real use. |
| Medium | Login throttling is not established by these files | Verify platform controls and add bounded retries and monitoring without logging passwords. |
| Medium | Token or session failures across workers | Configure a common signing key and verify form submission across workers and after restart. |
| Medium | Incomplete negative and browser coverage | Test wrong-session tokens, missing password configuration, rendered answer exposure and protected pages on shared devices. |

## 7. Review decision

The prototype has a shared teacher access check and POST token validation. Authentication and role-based authorisation remain partial (FR-090, FR-091, FR-093; NFR-021, NFR-022). NFR-028 is implemented for the reviewed POST flow. These findings do not establish production readiness. Attach current regression evidence and review the outstanding risks before approval.

## Feature extension — Bulk import and question allocation

The [feature security and transaction design](bulk-import-allocation.md#4-technical-design) adds protected import and access-code routes. Codes are bearer credentials, not verified identities.
