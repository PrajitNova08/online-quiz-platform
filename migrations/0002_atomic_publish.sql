CREATE TABLE IF NOT EXISTS quiz_publish_requests (
    id TEXT PRIMARY KEY,
    payload TEXT NOT NULL,
    quiz_id INTEGER REFERENCES quizzes(id)
);

CREATE TRIGGER IF NOT EXISTS publish_quiz_atomic
AFTER INSERT ON quiz_publish_requests
BEGIN
    INSERT INTO quizzes (
        title, question, option_a, option_b,
        option_c, option_d, correct_answer,
        allocation_mode, questions_per_student
    )
    VALUES (
        json_extract(NEW.payload, '$.title'),
        json_extract(NEW.payload, '$.questions[0][0]'),
        json_extract(NEW.payload, '$.questions[0][1]'),
        json_extract(NEW.payload, '$.questions[0][2]'),
        json_extract(NEW.payload, '$.questions[0][3]'),
        json_extract(NEW.payload, '$.questions[0][4]'),
        json_extract(NEW.payload, '$.questions[0][5]'),
        json_extract(NEW.payload, '$.mode'),
        json_extract(NEW.payload, '$.count')
    );

    UPDATE quiz_publish_requests
    SET quiz_id = last_insert_rowid()
    WHERE id = NEW.id;

    INSERT INTO questions (
        quiz_id, question, option_a, option_b,
        option_c, option_d, correct_answer,
        question_type, expected_answer, keywords
    )
    SELECT
        (SELECT quiz_id FROM quiz_publish_requests WHERE id = NEW.id),
        json_extract(value, '$[0]'),
        json_extract(value, '$[1]'),
        json_extract(value, '$[2]'),
        json_extract(value, '$[3]'),
        json_extract(value, '$[4]'),
        json_extract(value, '$[5]'),
        json_extract(value, '$[6]'),
        json_extract(value, '$[7]'),
        json_extract(value, '$[8]')
    FROM json_each(NEW.payload, '$.questions')
    ORDER BY CAST(key AS INTEGER);

    INSERT INTO quiz_allocations (quiz_id, access_code)
    SELECT
        (SELECT quiz_id FROM quiz_publish_requests WHERE id = NEW.id),
        json_extract(value, '$.code')
    FROM json_each(NEW.payload, '$.allocations');

    INSERT INTO allocated_questions (
        allocation_id, question_id, position
    )
    SELECT
        a.id,
        q.id,
        CAST(selected.key AS INTEGER) + 1
    FROM json_each(NEW.payload, '$.allocations') AS allocation
    JOIN quiz_allocations AS a
        ON a.access_code = json_extract(allocation.value, '$.code')
    JOIN json_each(allocation.value, '$.questions') AS selected
    JOIN (
        SELECT id,
               ROW_NUMBER() OVER (ORDER BY id) - 1 AS question_index
        FROM questions
        WHERE quiz_id = (
            SELECT quiz_id
            FROM quiz_publish_requests
            WHERE id = NEW.id
        )
    ) AS q
        ON q.question_index = CAST(selected.value AS INTEGER);

    UPDATE quiz_publish_requests
    SET payload = '{}'
    WHERE id = NEW.id;
END;
