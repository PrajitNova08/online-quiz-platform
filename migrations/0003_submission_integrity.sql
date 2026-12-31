CREATE TRIGGER IF NOT EXISTS validate_allocated_submission
BEFORE INSERT ON attempts
WHEN EXISTS (
    SELECT 1 FROM quizzes
    WHERE id = NEW.quiz_id
    AND allocation_mode <> 'standard'
)
BEGIN
    SELECT CASE WHEN NOT EXISTS (
        SELECT 1 FROM quiz_allocations
        WHERE quiz_id = NEW.quiz_id
        AND student_id = NEW.student_id
        AND student_name = NEW.student_name
        AND attempt_id IS NULL
        AND claimed_at IS NOT NULL
    )
    THEN RAISE(ABORT, 'Invalid or consumed allocation')
    END;
END;

CREATE TRIGGER IF NOT EXISTS validate_allocation_attempt
BEFORE UPDATE OF attempt_id ON quiz_allocations
WHEN NEW.attempt_id IS NOT NULL
BEGIN
    SELECT CASE WHEN NOT EXISTS (
        SELECT 1 FROM attempts
        WHERE id = NEW.attempt_id
        AND quiz_id = NEW.quiz_id
        AND student_id = NEW.student_id
    )
    THEN RAISE(ABORT, 'Allocation and attempt mismatch')
    END;
END;
