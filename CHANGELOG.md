# Changelog

## Unreleased

- Rebranded the application to **lessyouknow.**; refreshed the logo, monochrome palette, page titles, social metadata, and documentation without changing the quiz workflow.

- Added CSV and XLSX question-bank import (up to 500 questions).
- Added standard, randomized and non-overlapping per-student question allocation, private access codes and atomic single-submission grading.
- Preserved existing SQLite records through additive migration; corrected dashboard percentages to use recorded answer counts.
- Added 17 automated feature tests and a 200-question demonstration CSV. See [change record](docs/bulk-import-allocation.md).

- Prepared setup instructions, dependency list and project documentation.

## 2026-12-22 — 51837ca

- Redesigned Evalora pages with shared templates, CSS, JavaScript and dark mode.
- Updated displayed timestamps to IST and improved score reporting.
- Local suite passed 19 tests; GitHub Actions reported success.

## 2026-12-21 — df3788b

- Established initial project structure.
