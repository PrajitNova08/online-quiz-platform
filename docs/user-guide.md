# lessyouknow user guide

Version 1.1 · 24 December 2026

## 1. Get started

Open [lessyouknow](https://online-quiz-platform-im2n.onrender.com) in a browser. Use fictional names and practice questions only. The hosted demo can lose saved quizzes and attempts after a restart or redeployment.

- **Students:** Open **Quizzes** to take a quiz. You do not need the teacher password.
- **Teachers:** Open **Create Quiz** to write questions, **Results** to review attempts or **Dashboard** to see summary statistics.

## 2. Access teacher pages

When the browser asks for credentials, enter `teacher` as the username and the password provided privately by the administrator. Never enter the password in a quiz form.

Teacher access is shared, not a personal account. Do not assume your quizzes or reports are private from other teachers. On a shared computer, use a private browsing session and close all private windows when finished.

## 3. Create a quiz

1. Select **Create Quiz** and enter a descriptive title, such as `Water cycle practice`.
2. Add one to five questions. Choose the type for each question. You can mix both types in one quiz.
3. Complete the fields below for each question.
4. Save the quiz, then open **Quizzes** and check that the title appears in the library.

| Question type | What to enter |
| --- | --- |
| Multiple choice | Four different options and the correct letter, A through D. Changing only capitalization does not make two options different. |
| Theory | A reference answer for review and a comma-separated list of keywords for automatic scoring. |

For a practice quiz, try these two questions:

- **Multiple choice:** Which process changes liquid water into water vapour? A. Freezing, B. Evaporation, C. Condensation, D. Melting. Select **B**.
- **Theory:** Describe how water moves through the water cycle. Reference answer: Water evaporates, cools into clouds and returns as rain. Keywords: `evaporation, condensation, precipitation, clouds, rain`.

## 4. Take a quiz

1. Open **Quizzes** and select the title your teacher gave you.
2. Enter a fictional name, such as `Learner 07`. Use a distinct name so the teacher can find your attempt.
3. Choose one option for each multiple-choice question and type a response for each theory question.
4. Check that every question has an answer. Submit once and read the score.

If the score does not appear, ask the teacher to check **Results** before submitting again.

## 5. Understand the score

Each question is worth one mark. A correct multiple-choice letter earns one mark. A written answer earns one mark if it matches at least 60% of the distinct keywords. There is no partial credit.

For the five keywords above, three matches are enough:

| Written response | Matches | Mark |
| --- | --- | --- |
| Evaporation leads to clouds and rain. | 3 of 5 (60%) | 1 |
| Clouds produce rain. | 2 of 5 (40%) | 0 |

Choosing B and giving the first response earns **2/2**. Choosing B and giving the second earns **1/2**.

The grader checks keywords, not meaning. It does not compare the response with the reference answer. It can miss synonyms or accept a statement such as “Evaporation never leads to clouds or rain.” Teachers should review written responses before relying on the score.

## 6. Review results

Open **Results** and locate the attempt by quiz title, fictional name and submission time. Open its details and compare each response with the correct option or reference answer. For a disputed theory mark, check both the matched wording and the meaning of the response.

Open **Dashboard** to review attempt counts and average, highest and lowest scores. Use individual reports to investigate unexpected results. An attempt count is not a count of unique students.

## 7. Troubleshoot common problems

| Problem | What to do |
| --- | --- |
| The teacher prompt disappears or access is denied (401). | Reopen the teacher page in a fresh private window. If needed, try another browser and confirm the credentials privately with the administrator. |
| A form is rejected (403). | Open a fresh copy of the form in the same browser, allow cookies and enter the information again. |
| A quiz will not save. | Check the title, question text, four distinct choices and correct letter, or the reference answer and keyword list for theory. |
| A submission is rejected. | Check the name and every answer for blank or whitespace-only entries. Shorten any entry that exceeds the limits below. |
| The demo is unavailable. | Wait briefly and reload the home page. Avoid repeatedly submitting a form. |
| A saved quiz or report is missing. | Confirm the site and quiz title with the teacher. Hosted data may have been lost. Refreshing cannot restore deleted records. |

## 8. Input limits and safe use

| Field | Maximum characters |
| --- | ---: |
| Quiz title | 120 |
| Student name | 100 |
| Question | 1,000 |
| Each choice | 300 |
| Reference answer or written response | 5,000 each |
| Entire keyword list | 500 |

Keep a separate copy of practice questions and any demonstration results you need. Do not use the demo for official grades, confidential assessments or real student records.

## Feature extension — Bulk import and question allocation

For spreadsheet import, per-student question sets and teacher-issued access codes, follow the [new feature guide](bulk-import-allocation.md#2-teacher-workflow). Manual creation of up to five questions remains supported.
