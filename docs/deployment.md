# lessyouknow deployment guide

Version 1.1 | 24 December 2026 | Application reference: `aac7493`

## 1. Deployment status

The project owner reported a working Render demonstration at https://online-quiz-platform-im2n.onrender.com using Gunicorn 27.0.1. This records previous observations, not a current uptime check. Use fictional records only. The service is not approved for retaining real assessment data.

## 2. Local demonstration

From the repository root in Windows PowerShell with Python 3.11 and an activated virtual environment:

```powershell
python -m pip install -r requirements.txt
$env:EVALORA_PASSWORD = [System.Net.NetworkCredential]::new('', (Read-Host 'Teacher password' -AsSecureString)).Password
$env:EVALORA_SECRET = python -c "import secrets; print(secrets.token_hex(32))"
python -m unittest discover -s app/tests -v
```

Stop if installation or tests fail. Otherwise run `python run.py` and open http://127.0.0.1:5000. Stop with Ctrl+C. Keep the development server private. The generated local secret changes if the command is repeated, invalidating previous sessions. Close the terminal after use.

## 3. Render configuration

Use a Python web service connected to `PrajitNova08/online-quiz-platform`. Confirm the intended branch and commit before deploying. The following are suggested settings, not an export of the live dashboard. Compare them with the working configuration before making changes.

| Setting | Suggested value or check |
| --- | --- |
| Working directory | Repository root |
| Build command | `python -m pip install -r requirements.txt` |
| Start command | `gunicorn --bind 0.0.0.0:$PORT app:app` |
| Runtime | Verify the Python version in build logs and confirm Gunicorn is installed. |
| Database | The application writes `quiz.db` in the repository root. Verify write access. |

Use Gunicorn rather than the Flask development server. Keep debug mode off. Confirm the logs show a successful application import and database initialization. Do not redeploy solely to verify this guide: deployment can erase demonstration data.

## 4. Access and secrets

Set `EVALORA_PASSWORD` and a stable, high-entropy `EVALORA_SECRET` in Render's environment settings. Use different values locally. Never commit secrets, database files or backups. Share credentials only through an approved private channel.

Teacher pages use HTTP Basic authentication with username `teacher`. A missing or empty password prevents teacher access. Use HTTPS for hosted access. This shared credential does not establish individual ownership. Students can submit without teacher credentials. POST forms require a valid session CSRF token. Reload forms after session or secret changes.

## 5. Verification after deployment

1. Record the deployed commit, date and HTTPS URL. Check the home page and quiz library in a fresh browser session.
2. Confirm anonymous requests to `/create`, `/dashboard` and `/results` receive HTTP 401. Check an existing attempt detail URL the same way.
3. Authenticate and create a fictional quiz with one MCQ and one written question. In a separate student session, submit known answers and confirm the expected score.
4. Verify the attempt, individual answers and dashboard totals from the teacher session. Record expected and actual results without credentials.
5. Run CSRF regression checks in an isolated test environment. Verify a missing token returns 403 without a database write.

These are repeatable checks, not a new test report. Earlier hosted testing included a mobile submission and teacher report review. Hosted persistence remains unverified. See [security](security.md) and [performance testing](performance-testing.md) for evidence boundaries.

## 6. Storage and recovery

The Render demonstration uses ephemeral SQLite storage. Restarts, spin-downs or deployments can discard records. Earlier HTTP 502 and 429 responses were followed by service recovery and missing records. The cause was not established. A local backup does not contain hosted submissions unless explicitly copied from that service.

For a local backup, stop all writers and use SQLite's backup API to create a separate, timestamped copy outside the repository. Run `PRAGMA integrity_check` on the copy and expect `ok`; compare quiz and attempt counts with the source. Test restoration in an isolated copy before replacing any active database. Preserve the original until reports have been checked.

For hosted errors, record timestamps and status codes, inspect Render logs and deployment history, and avoid repeated retries or restarts. If records are missing, check the active database and available backups before creating new data. Without a surviving hosted copy, restore cannot be guaranteed. Recreate fictional examples only and label them as replacements.

## 7. Rollback and release boundaries

If a release fails, preserve available data first. Select a known working revision, check schema compatibility, then redeploy and repeat the verification steps. Code rollback does not restore database contents. Before real use, require durable storage, a tested restore procedure, individual access controls and secured-build performance evidence. SQLite remains the demonstration database; migration is not required for this guide.

## Feature extension — Bulk import and question allocation

The feature adds openpyxl and defusedxml to requirements.txt and performs an additive SQLite migration on startup. Back up the database before updating; see the [release checklist](bulk-import-allocation.md#6-limitations-and-release-checklist).
