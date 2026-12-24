
from datetime import date
import pytest
from course_tracker.exceptions import StorageError
from course_tracker.models import Student, Laboratory
from course_tracker.services import Course
from course_tracker.storage import Storage


def test_save_and_load(tmp_path):
    course = Course()

    course.add_student(
        Student("s001", "Anna Smith", "P3120")
    )

    course.add_laboratory(
        Laboratory(
            "lab01",
            "Python Basics",
            100,
            date(2026, 12, 31),
            "Introduction to Python",
            ["Python", "Basics"]
        )
    )

    course.submit("s001", "lab01", 85, "Good work")

    filename = tmp_path / "course.json"
    storage = Storage(filename)

    storage.save(course)
    loaded_course = storage.load()

    student = loaded_course.get_student("s001")
    lab = loaded_course.get_laboratory("lab01")
    submissions = list(loaded_course.submissions)

    assert student.full_name == "Anna Smith"
    assert student.group == "P3120"
    assert lab.title == "Python Basics"
    assert lab.max_score == 100
    assert submissions[0].score == 85
    assert submissions[0].comment == "Good work"
    assert submissions[0].attempt == 1

def test_load_missing_file(tmp_path):
    filename = tmp_path / "missing.json"
    storage = Storage(filename)

    with pytest.raises(StorageError):
        storage.load()


def test_load_invalid_json(tmp_path):
    filename = tmp_path / "invalid.json"
    filename.write_text("{invalid json", encoding="utf-8")

    storage = Storage(filename)

    with pytest.raises(StorageError):
        storage.load()
        

def test_csv_export_and_import(tmp_path):
    course = Course()

    course.add_student(
        Student("s001", "Anna Smith", "P3120")
    )

    course.add_laboratory(
        Laboratory("lab01", "Python Basics", 100, date.today())
    )

    course.submit("s001", "lab01", 85, "Good work")

    storage = Storage(tmp_path / "course.json")
    csv_file = tmp_path / "submissions.csv"

    storage.export_csv(course, csv_file)

    new_course = Course()
    new_course.add_student(
        Student("s001", "Anna Smith", "P3120")
    )
    new_course.add_laboratory(
        Laboratory("lab01", "Python Basics", 100, date.today())
    )

    storage.import_csv(new_course, csv_file)

    submissions = list(new_course.submissions)

    assert len(submissions) == 1
    assert submissions[0].student_id == "s001"
    assert submissions[0].score == 85
    assert submissions[0].comment == "Good work"
    assert submissions[0].attempt == 1


from course_tracker.storage import SnapshotManager


def test_snapshot_restore(tmp_path):
    course = Course()
    course.add_student(
        Student("s001", "Anna Smith", "P3120")
    )

    manager = SnapshotManager()
    manager.create(course)

    course.add_student(
        Student("s002", "John Smith", "P3120")
    )

    restored = manager.restore(1)

    assert len(restored.students) == 1
    assert "s001" in restored.students
    assert "s002" not in restored.students


def test_snapshot_is_independent():
    course = Course()
    course.add_student(
        Student("s001", "Anna Smith", "P3120")
    )

    manager = SnapshotManager()
    manager.create(course)

    course.get_student("s001").deactivate()

    restored = manager.restore(1)

    assert restored.get_student("s001").is_active is True


def test_undo_snapshot():
    course = Course()
    course.add_student(
        Student("s001", "Anna Smith", "P3120")
    )

    manager = SnapshotManager()
    manager.create(course)

    course.add_student(
        Student("s002", "John Smith", "P3120")
    )

    restored = manager.undo(course)

    assert len(restored.students) == 1
    assert "s001" in restored.students
    assert "s002" not in restored.students
    assert len(manager.snapshots) == 0


def test_restore_invalid_snapshot():
    manager = SnapshotManager()

    with pytest.raises(StorageError):
        manager.restore(1)
