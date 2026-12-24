from datetime import date

import pytest

from course_tracker.models import Student, Laboratory, Submission
from course_tracker.exceptions import ValidationError


def test_student_creation():
    student = Student("s001", "Anna Smith", "P3120")

    assert student.student_id == "s001"
    assert student.full_name == "Anna Smith"
    assert student.group == "P3120"
    assert student.is_active is True


def test_student_rejects_empty_id():
    with pytest.raises(ValidationError):
        Student("", "Anna Smith", "P3120")


def test_student_rejects_empty_name():
    with pytest.raises(ValidationError):
        Student("s001", "", "P3120")


def test_laboratory_creation():
    lab = Laboratory(
        "lab_01",
        "Basic Types",
        100,
        date(2026, 10, 15),
        "Python basics",
        ["Python", "Types"]
    )

    assert lab.laboratory_id == "lab_01"
    assert lab.title == "Basic Types"
    assert lab.max_score == 100
    assert lab.tags == {"python", "types"}


def test_laboratory_rejects_invalid_score():
    with pytest.raises(ValidationError):
        Laboratory("lab_01", "Basic Types", 0, date.today())


def test_laboratory_rejects_duplicate_tags():
    with pytest.raises(ValidationError):
        Laboratory(
            "lab_01",
            "Basic Types",
            100,
            date.today(),
            tags=["Python", "python"]
        )


def test_submission_creation():
    submission = Submission(
        "s001", "lab_01", 1, 87.5, 100
    )

    assert submission.student_id == "s001"
    assert submission.laboratory_id == "lab_01"
    assert submission.attempt == 1
    assert submission.score == 87.5
    assert submission.status == "submitted"


def test_submission_rejects_too_large_score():
    with pytest.raises(ValidationError):
        Submission("s001", "lab_01", 1, 101, 100)


def test_submission_rejects_negative_score():
    with pytest.raises(ValidationError):
        Submission("s001", "lab_01", 1, -1, 100)


def test_submission_rejects_invalid_attempt():
    with pytest.raises(ValidationError):
        Submission("s001", "lab_01", 0, 50, 100)


def test_submission_history():
    from course_tracker.models import SubmissionHistory

    history = SubmissionHistory()

    first = Submission("s001", "lab01", 1, 70, 100)
    second = Submission("s001", "lab01", 2, 90, 100)

    history.add(first)
    history.add(second)

    assert len(history) == 2
    assert history[0] is first
    assert history[1] is second


def test_submission_history_repeated_iteration():
    from course_tracker.models import SubmissionHistory

    history = SubmissionHistory()

    first = Submission("s001", "lab01", 1, 70, 100)
    second = Submission("s001", "lab01", 2, 90, 100)

    history.add(first)
    history.add(second)

    assert list(history) == [first, second]
    assert list(history) == [first, second]


def test_submission_history_independent_iterators():
    from course_tracker.models import SubmissionHistory

    history = SubmissionHistory()

    first = Submission("s001", "lab01", 1, 70, 100)
    second = Submission("s001", "lab01", 2, 90, 100)

    history.add(first)
    history.add(second)

    iterator1 = iter(history)
    iterator2 = iter(history)

    assert next(iterator1) is first
    assert next(iterator2) is first
    assert next(iterator1) is second
    assert next(iterator2) is second
