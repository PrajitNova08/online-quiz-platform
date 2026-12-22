# Test report — 22 December 2026

Run from repository root: `python -m unittest discover -s app/tests -v`.

Reported local result: 19 passed, 0 failed, 1.341 seconds. GitHub Actions workflow for `51837ca` reported green. These results precede the documentation update.

## Covered cases

- Pages: home, dashboard, quiz list, results.
- Validation: empty and oversized titles, no questions, duplicate and missing options, missing keywords, empty and whitespace-only names.
- Workflows: creation, submission, correct and incorrect written responses.
- Errors: invalid quiz ID, invalid attempt ID, unknown URL.

## Pending manual checks

- [ ] Submit a mixed quiz with one incorrect answer; verify score and detailed review.
- [ ] Check narrow screens, dark mode, search and keyboard navigation.
- [ ] Verify hosted data survives restart and unauthorized visitors cannot view reports.
