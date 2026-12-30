# Rebranding change record

**Date:** 30 December 2026
**Previous product name:** Evalora
**New product name:** lessyouknow.
**Tagline:** find out how much.
**Application baseline:** e07eeda (bulk import and allocation release, as reported)

## Scope and design

This is a branding-only change. It updates the shared wordmark, favicon, monochrome
light/dark palette, page titles, public metadata, sample quiz appearance, and
documentation. Success/error colors remain distinct. The legacy theme preference
is read until a new preference is saved under the new name.

## Compatibility

The existing GitHub repository, Render URL, SQLite schema, quiz/question/attempt
records, allocation rules, grading logic, API routes and dependencies are retained.
The shared teacher credentials remain unchanged: the username is `teacher`, and
the deployment still uses the existing `EVALORA_PASSWORD` and `EVALORA_SECRET`
environment variables. The Basic authentication realm is intentionally retained
as Evalora to avoid an unnecessary credential prompt. Existing requirement
identifiers and historical commit/message references are also retained.

## Verification

An isolated local suite passed all 42 tests (39 prior regression tests plus
three branding smoke tests). The new tests verify branded pages and favicon,
teacher access, CSV template download and sample quiz scoring. A browser visual
check could not be completed in the packaging environment because its Chromium
binary was unavailable. Manual desktop/mobile and light/dark checks on the
target machine, CI, and hosted smoke testing therefore remain pending for this
rebranding release. Prior functional/performance evidence retains its original
execution scope and dates.

## Release and recovery

Apply the overlay on a separate Git branch, rerun the suite and inspect the
interface locally before merging. Back up SQLite before a redeployment;
Render's ephemeral storage may reset on a new deployment, independent of
the branding change. Keep the existing Render configuration, and revert the
branding commit if a regression is detected. The repository and URL are not
renamed to avoid broken links. Name uniqueness and trademark clearance have
not been established.
