CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE COLLATE NOCASE,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('teacher', 'student')),
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS uploaded_files (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT NOT NULL,
    file_content BLOB NOT NULL,
    file_size INTEGER NOT NULL,
    question_count INTEGER NOT NULL,
    uploaded_by INTEGER NOT NULL REFERENCES users(id),
    uploaded_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS quizzes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    question TEXT NOT NULL,
    option_a TEXT NOT NULL,
    option_b TEXT NOT NULL,
    option_c TEXT NOT NULL,
    option_d TEXT NOT NULL,
    correct_answer TEXT NOT NULL,
    allocation_mode TEXT NOT NULL DEFAULT 'standard',
    questions_per_student INTEGER
);

CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    quiz_id INTEGER NOT NULL REFERENCES quizzes(id),
    question TEXT NOT NULL,
    option_a TEXT NOT NULL,
    option_b TEXT NOT NULL,
    option_c TEXT NOT NULL,
    option_d TEXT NOT NULL,
    correct_answer TEXT NOT NULL,
    question_type TEXT NOT NULL DEFAULT 'mcq',
    expected_answer TEXT DEFAULT '',
    keywords TEXT DEFAULT ''
);

CREATE TABLE IF NOT EXISTS attempts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    quiz_id INTEGER NOT NULL REFERENCES quizzes(id),
    student_name TEXT NOT NULL,
    selected_answer TEXT NOT NULL,
    score INTEGER NOT NULL,
    submitted_at TEXT DEFAULT CURRENT_TIMESTAMP,
    student_id TEXT
);

CREATE TABLE IF NOT EXISTS attempt_answers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    attempt_id INTEGER NOT NULL REFERENCES attempts(id),
    question_id INTEGER NOT NULL REFERENCES questions(id),
    selected_answer TEXT NOT NULL,
    is_correct INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS quiz_allocations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    quiz_id INTEGER NOT NULL REFERENCES quizzes(id),
    access_code TEXT NOT NULL UNIQUE,
    attempt_id INTEGER UNIQUE REFERENCES attempts(id),
    student_id TEXT,
    student_name TEXT,
    claimed_at TEXT
);

CREATE TABLE IF NOT EXISTS allocated_questions (
    allocation_id INTEGER NOT NULL REFERENCES quiz_allocations(id),
    question_id INTEGER NOT NULL REFERENCES questions(id),
    position INTEGER NOT NULL,
    PRIMARY KEY (allocation_id, question_id),
    UNIQUE (allocation_id, position)
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_attempts_unique_student
ON attempts(quiz_id, student_id)
WHERE student_id IS NOT NULL;

CREATE UNIQUE INDEX IF NOT EXISTS idx_quiz_allocations_unique_student
ON quiz_allocations(quiz_id, student_id)
WHERE student_id IS NOT NULL;

CREATE INDEX IF NOT EXISTS idx_allocations_quiz
ON quiz_allocations(quiz_id);

CREATE INDEX IF NOT EXISTS idx_attempt_answers_attempt
ON attempt_answers(attempt_id);
