
import pytest
from datetime import date

from course_tracker.services import Course
from course_tracker.models import Student, Laboratory
from course_tracker.exceptions import DuplicateError, NotFoundError


def test_add_and_get_student():
    course = Course()
    student = Student("s001", "Anna Smith", "P3120")

    course.add_student(student)

    assert course.get_student("s001") is student


def test_duplicate_student():
    course = Course()

    course.add_student(Student("s001", "Anna Smith", "P3120"))

    with pytest.raises(DuplicateError):
        course.add_student(Student("s001", "John Smith", "P3120"))


def test_add_and_get_laboratory():
    course = Course()
    lab = Laboratory("lab01", "Python Basics", 100, date.today())

    course.add_laboratory(lab)

    assert course.get_laboratory("lab01") is lab


def test_duplicate_laboratory():
    course = Course()

    course.add_laboratory(
        Laboratory("lab01", "Python Basics", 100, date.today())
    )

    with pytest.raises(DuplicateError):
        course.add_laboratory(
            Laboratory("lab01", "Another Lab", 50, date.today())
        )


def test_get_missing_student():
    course = Course()

    with pytest.raises(NotFoundError):
        course.get_student("unknown")


def test_submission_attempt_numbers():
    course = Course()

    course.add_student(Student("s001", "Anna Smith", "P3120"))
    course.add_laboratory(
        Laboratory("lab01", "Python Basics", 100, date.today())
    )

    first = course.submit("s001", "lab01", 70)
    second = course.submit("s001", "lab01", 90)

    assert first.attempt == 1
    assert second.attempt == 2


def test_best_score():
    course = Course()

    course.add_student(Student("s001", "Anna Smith", "P3120"))
    course.add_laboratory(
        Laboratory("lab01", "Python Basics", 100, date.today())
    )

    course.submit("s001", "lab01", 70)
    course.submit("s001", "lab01", 90)

    assert course.get_best_score("s001", "lab01") == 90


def test_average_score():
    course = Course()

    course.add_student(Student("s001", "Anna Smith", "P3120"))
    course.add_laboratory(
        Laboratory("lab01", "Python Basics", 100, date.today())
    )

    course.submit("s001", "lab01", 60)
    course.submit("s001", "lab01", 80)

    assert course.get_average_score("s001") == pytest.approx(70)


def test_missing_students():
    course = Course()

    course.add_student(Student("s001", "Anna Smith", "P3120"))
    course.add_student(Student("s002", "John Smith", "P3120"))

    course.add_laboratory(
        Laboratory("lab01", "Python Basics", 100, date.today())
    )

    course.submit("s001", "lab01", 80)

    missing = course.get_missing_students("lab01")

    assert len(missing) == 1
    assert missing[0].student_id == "s002"


def test_missing_laboratory():
    course = Course()

    with pytest.raises(NotFoundError):
        course.get_missing_students("unknown")


def test_iter_submissions():
    course = Course()

    course.add_student(Student("s001", "Anna Smith", "P3120"))
    course.add_student(Student("s002", "John Smith", "P3120"))

    course.add_laboratory(
        Laboratory("lab01", "Python Basics", 100, date.today())
    )

    course.submit("s001", "lab01", 70)
    course.submit("s002", "lab01", 90)

    submissions = list(course.iter_submissions())

    assert len(submissions) == 2


def test_iter_submissions_filter():
    course = Course()

    course.add_student(Student("s001", "Anna Smith", "P3120"))
    course.add_student(Student("s002", "John Smith", "P3120"))

    course.add_laboratory(
        Laboratory("lab01", "Python Basics", 100, date.today())
    )

    course.submit("s001", "lab01", 70)
    course.submit("s002", "lab01", 90)

    submissions = list(
        course.iter_submissions(student_id="s001")
    )

    assert len(submissions) == 1
    assert submissions[0].student_id == "s001"


def test_generator_can_be_created_again():
    course = Course()

    course.add_student(Student("s001", "Anna Smith", "P3120"))
    course.add_laboratory(
        Laboratory("lab01", "Python Basics", 100, date.today())
    )

    course.submit("s001", "lab01", 70)

    first = list(course.iter_submissions())
    second = list(course.iter_submissions())

    assert first == second
