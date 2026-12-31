# lessyouknow - Cloudflare Deployment Guide

## Architecture
- Python Cloudflare Worker: Flask application
- JavaScript Worker: Private password verification service
- Cloudflare D1: Persistent relational database
- Cloudflare Assets: Static website resources

## Local Validation Completed
- 42 automated regression tests passed.
- 2,479 existing database records verified during migration rehearsal.
- Teacher authentication and session handling tested.
- CSV and Excel question imports tested.
- Saved question bank and quiz allocation tested.
- Duplicate submission and transaction rollback tested.
- Both Worker deployment dry-runs passed.
- Optimized main Worker compressed size: 1.48 MiB.
- Optimized bundle homepage and login page verified.

## Build Procedure
1. Prepare a clean release directory.
2. Copy application source, migrations, assets and configuration.
3. Run pywrangler sync to install Python dependencies.
4. Move .venv-workers outside the release directory temporarily.
5. Run Wrangler deploy with --dry-run and an external --outdir.
6. Restore the virtual environment after validation.

Never include databases, credentials, private backups,
development secrets or local Worker state in release files.

## Production Deployment Checklist
- Obtain authorized access to the company Cloudflare account.
- Confirm account identity, permissions and subscription limits.
- Provision a production D1 database.
- Replace the placeholder D1 database name and UUID.
- Configure the private authentication Worker and service binding.
- Configure EVALORA_SECRET using Cloudflare Secrets.
- Configure login rate limiting.
- Verify password hashing performance and Worker resource limits.
- Obtain approval for the production migration and cutover.
- Pause source database writes during the final migration.
- Create a fresh, protected source database backup.
- Apply migrations and import the authorized data.
- Verify record counts, contents, relationships and ID sequences.
- Deploy and test both Workers.
- Configure the approved company domain.
- Verify teacher login, quiz creation, imports and submissions.
- Verify historical results and saved question banks.
- Obtain mentor approval before switching live traffic.

## Rollback
Keep the existing Render and Turso deployment available until
production acceptance. If cutover fails, stop new writes and
restore routing only after reconciling any new D1 records.

## Current Status
Local migration rehearsal and build validation completed.
Production deployment and resource-limit verification are pending
company account access and approval.
