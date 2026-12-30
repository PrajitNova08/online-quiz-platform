"""Bulk question validation and deterministic, persisted student allocation."""
import csv
import io
import secrets
import zipfile

from openpyxl import load_workbook

MAX_QUESTIONS = 500
MAX_STUDENTS = 200
COLUMNS = ("question_type", "question", "option_a", "option_b", "option_c",
           "option_d", "correct_answer", "expected_answer", "keywords")
LIMITS = {"question": 1000, "option_a": 300, "option_b": 300,
          "option_c": 300, "option_d": 300, "expected_answer": 5000,
          "keywords": 500}
MODES = {"standard", "random", "unique"}


def validate_question(fields, label):
    fields = {key: str(fields.get(key, "") or "").strip() for key in COLUMNS}
    for key, limit in LIMITS.items():
        if len(fields[key]) > limit:
            raise ValueError(f"{label}: {key} must be at most {limit} characters.")
    question = fields["question"]
    kind = fields["question_type"].lower()
    if not question or kind not in ("mcq", "theory"):
        raise ValueError(f"{label}: enter a question and use mcq or theory as question_type.")
    options = [fields[f"option_{letter}"] for letter in "abcd"]
    correct = fields["correct_answer"].upper()
    expected = fields["expected_answer"]
    keywords = ", ".join(dict.fromkeys(
        term.strip().lower() for term in fields["keywords"].split(",") if term.strip()
    ))
    if kind == "mcq":
        if not all(options) or correct not in "ABCD" or len(correct) != 1:
            raise ValueError(f"{label}: four options and an answer A, B, C or D are required.")
        if len({option.casefold() for option in options}) != 4:
            raise ValueError(f"{label}: use four distinct options.")
        expected = keywords = ""
    else:
        if not expected or not keywords or len(keywords) > LIMITS["keywords"]:
            raise ValueError(f"{label}: enter an expected answer and valid comma-separated keywords.")
        options, correct = [""] * 4, ""
    return (question, *options, correct, kind, expected, keywords)


def _xlsx_rows(content):
    # Bound expansion before passing the workbook to the XML parser.
    with zipfile.ZipFile(io.BytesIO(content)) as archive:
        if len(archive.infolist()) > 1000 or sum(
            entry.file_size for entry in archive.infolist()
        ) > 16 * 1024 * 1024:
            raise ValueError("Excel workbook is too large after decompression.")
    workbook = load_workbook(io.BytesIO(content), read_only=True,
                             data_only=False, keep_links=False)
    try:
        sheet = workbook.worksheets[0]
        if sheet.max_column and sheet.max_column > len(COLUMNS):
            raise ValueError("Use only the nine template columns in the first worksheet.")
        # Ignore the stated row dimension; some exports report it incorrectly.
        sheet.reset_dimensions()
        for row in sheet.iter_rows(max_col=len(COLUMNS) + 1):
            if any(cell.data_type == "f" for cell in row):
                raise ValueError("Excel formulas are not supported. Paste values instead.")
            values = ["" if cell.value is None else str(cell.value) for cell in row]
            if values[-1].strip():
                raise ValueError("Unexpected extra Excel column.")
            yield values[:-1]
    finally:
        workbook.close()


def import_questions(file):
    if not file or not file.filename:
        raise ValueError("Choose a CSV or XLSX file.")
    content = file.stream.read(1024 * 1024 + 1)
    if len(content) > 1024 * 1024:
        raise ValueError("Upload a file smaller than 1 MiB.")
    filename = file.filename.lower()
    if filename.endswith(".csv"):
        try:
            rows = csv.reader(io.StringIO(content.decode("utf-8-sig"), newline=""), strict=True)
        except UnicodeError:
            raise ValueError("Save the CSV as UTF-8 and try again.") from None
    elif filename.endswith(".xlsx"):
        rows = _xlsx_rows(content)
    else:
        raise ValueError("Supported formats are .csv and .xlsx.")
    try:
        header = [str(value).strip().lower() for value in next(rows, [])]
        if len(header) != len(COLUMNS) or set(header) != set(COLUMNS):
            raise ValueError("Use the exact nine columns from the downloadable CSV template.")
        questions, seen = [], set()
        for number, row in enumerate(rows, 2):
            if number > MAX_QUESTIONS + 100:
                raise ValueError("Too many rows. Remove blank rows and import at most 500 questions.")
            if not any(str(value).strip() for value in row):
                continue
            if len(questions) == MAX_QUESTIONS:
                raise ValueError(f"Import at most {MAX_QUESTIONS} questions per quiz.")
            if len(row) != len(header):
                raise ValueError(f"Row {number}: expected {len(header)} columns.")
            data = validate_question(dict(zip(header, row)), f"Row {number}")
            fingerprint = " ".join(data[0].casefold().split())
            if fingerprint in seen:
                raise ValueError(f"Row {number}: duplicate question text.")
            seen.add(fingerprint)
            questions.append(data)
        if not questions:
            raise ValueError("The file does not contain any questions.")
        return questions
    except ValueError:
        raise
    except Exception:
        raise ValueError("The file could not be read. Use a valid UTF-8 CSV or XLSX template.") from None
    finally:
        if hasattr(rows, "close"):
            rows.close()


def allocation_settings(form, question_count):
    mode = form.get("allocation_mode", "standard")
    if mode not in MODES:
        raise ValueError("Choose a valid question allocation mode.")
    if mode == "standard":
        return mode, question_count, 0
    try:
        count = int(form.get("questions_per_student", ""))
        students = int(form.get("student_count", ""))
    except ValueError:
        raise ValueError("Enter whole numbers for questions per student and students.") from None
    if not 1 <= count <= question_count:
        raise ValueError(f"Questions per student must be between 1 and {question_count}.")
    if not 1 <= students <= MAX_STUDENTS:
        raise ValueError(f"Enter between 1 and {MAX_STUDENTS} students.")
    if mode == "unique" and count * students > question_count:
        raise ValueError(f"Unique allocation needs {count * students} questions; only {question_count} are available.")
    return mode, count, students


def create_assignments(db, quiz_id, ids, mode, count, students):
    """Called in the quiz creation transaction; stored sets never reshuffle."""
    rng = secrets.SystemRandom()
    pool = list(ids)
    if mode == "unique":
        rng.shuffle(pool)
    for index in range(students):
        selected = (pool[index * count:(index + 1) * count]
                    if mode == "unique" else rng.sample(pool, count))
        allocation_id = db.execute(
            "INSERT INTO quiz_allocations (quiz_id, access_code) VALUES (?, ?)",
            (quiz_id, secrets.token_urlsafe(16))
        ).lastrowid
        db.executemany("""
            INSERT INTO allocated_questions (allocation_id, question_id, position)
            VALUES (?, ?, ?)
        """, [(allocation_id, question_id, pos) for pos, question_id in enumerate(selected, 1)])
