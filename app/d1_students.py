import json


def claim_allocation(db, quiz_id, student_name, student_id):
    return db.execute("""
        UPDATE quiz_allocations
        SET student_name = ?, student_id = ?,
            claimed_at = CURRENT_TIMESTAMP
        WHERE id = (
            SELECT id FROM quiz_allocations
            WHERE quiz_id = ?
              AND attempt_id IS NULL
              AND claimed_at IS NULL
            ORDER BY id LIMIT 1
        )
        AND NOT EXISTS (
            SELECT 1 FROM quiz_allocations
            WHERE quiz_id = ? AND student_id = ?
        )
        AND NOT EXISTS (
            SELECT 1 FROM attempts
            WHERE quiz_id = ? AND student_id = ?
        )
        RETURNING *
    """, (
        student_name, student_id, quiz_id,
        quiz_id, student_id, quiz_id, student_id
    )).fetchone()


def save_submission(db, quiz_id, student_name, student_id,
                    score, answer_summary, answers, allocation_id):
    operations = [
        (
            """
            INSERT INTO attempts
            (quiz_id, student_name, selected_answer, score, student_id)
            VALUES (?, ?, ?, ?, ?)
            """,
            (quiz_id, student_name, answer_summary, score, student_id)
        ),
        (
            """
            INSERT INTO attempt_answers
            (attempt_id, question_id, selected_answer, is_correct)
            SELECT
                (SELECT id FROM attempts
                 WHERE quiz_id = ? AND student_id = ?),
                json_extract(value, '$[0]'),
                json_extract(value, '$[1]'),
                json_extract(value, '$[2]')
            FROM json_each(?)
            """,
            (quiz_id, student_id, json.dumps(answers, ensure_ascii=False))
        )
    ]

    if allocation_id is not None:
        operations.append((
            """
            UPDATE quiz_allocations
            SET attempt_id = (
                SELECT id FROM attempts
                WHERE quiz_id = ? AND student_id = ?
            )
            WHERE id = ?
              AND quiz_id = ?
              AND student_id = ?
              AND attempt_id IS NULL
            """,
            (quiz_id, student_id, allocation_id, quiz_id, student_id)
        ))

    db.batch(operations)
