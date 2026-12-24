import os
import copy
import tempfile
import json
from datetime import date, datetime
import csv
from course_tracker.exceptions import StorageError, NotFoundError
from course_tracker.models import Student, Laboratory, Submission
from course_tracker.services import Course


class Storage:
    def __init__(self, filename):
        self.filename = filename

    def save(self, course):
        data = {
            "students": [],
            "laboratories": [],
            "submissions": []
        }

        for student in course.students.values():
            data["students"].append({
                "student_id": student.student_id,
                "full_name": student.full_name,
                "group": student.group,
                "registration_date": student.registration_date.isoformat(),
                "is_active": student.is_active
            })

        for lab in course.laboratories.values():
            data["laboratories"].append({
                "laboratory_id": lab.laboratory_id,
                "title": lab.title,
                "description": lab.description,
                "max_score": lab.max_score,
                "deadline": lab.deadline.isoformat(),
                "tags": list(lab.tags)
            })

        for submission in course.submissions:
            data["submissions"].append({
                "student_id": submission.student_id,
                "laboratory_id": submission.laboratory_id,
                "attempt": submission.attempt,
                "score": submission.score,
                "submitted_at": submission.submitted_at.isoformat(),
                "comment": submission.comment,
                "status": submission.status
            })
            
        
        directory = os.path.dirname(os.path.abspath(self.filename))
        os.makedirs(directory, exist_ok=True)

        fd, temp_filename = tempfile.mkstemp(
            dir=directory,
            suffix=".tmp"
        )

        try:
            with os.fdopen(fd, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
                file.flush()
                os.fsync(file.fileno())

            os.replace(temp_filename, self.filename)

        except OSError as error:
            if os.path.exists(temp_filename):
                os.remove(temp_filename)

            raise StorageError("Failed to save course data") from error


    def load(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)

        except (OSError, json.JSONDecodeError) as error:
            raise StorageError("Failed to load course data") from error

        course = Course()

        for item in data["students"]:
            student = Student(
                item["student_id"],
                item["full_name"],
                item["group"]
            )

            student.registration_date = date.fromisoformat(
                item["registration_date"]
            )
            student.is_active = item["is_active"]

            course.add_student(student)

        for item in data["laboratories"]:
            laboratory = Laboratory(
                item["laboratory_id"],
                item["title"],
                item["max_score"],
                date.fromisoformat(item["deadline"]),
                item["description"],
                item["tags"]
            )

            course.add_laboratory(laboratory)

        for item in data["submissions"]:
            laboratory = course.get_laboratory(item["laboratory_id"])

            submission = Submission(
                item["student_id"],
                item["laboratory_id"],
                item["attempt"],
                item["score"],
                laboratory.max_score,
                item["comment"],
                item["status"]
            )

            submission.submitted_at = datetime.fromisoformat(
                item["submitted_at"]
            )

            course.submissions.add(submission)

        return course
    
    
    def export_csv(self, course, filename):
        try:
            with open(filename, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)

                writer.writerow([
                    "student_id",
                    "laboratory_id",
                    "attempt",
                    "score",
                    "submitted_at",
                    "comment",
                    "status"
                ])

                for submission in course.submissions:
                    writer.writerow([
                        submission.student_id,
                        submission.laboratory_id,
                        submission.attempt,
                        submission.score,
                        submission.submitted_at.isoformat(),
                        submission.comment,
                        submission.status
                    ])

        except OSError as error:
            raise StorageError("Failed to export CSV") from error

    
    def import_csv(self, course, filename):
        try:
            with open(filename, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    laboratory = course.get_laboratory(
                        row["laboratory_id"]
                    )

                    course.get_student(row["student_id"])

                    submission = Submission(
                        row["student_id"],
                        row["laboratory_id"],
                        int(row["attempt"]),
                        float(row["score"]),
                        laboratory.max_score,
                        row["comment"],
                        row["status"]
                    )

                    submission.submitted_at = datetime.fromisoformat(
                        row["submitted_at"]
                    )

                    course.submissions.add(submission)

        except (OSError, KeyError, ValueError, NotFoundError) as error:
            raise StorageError("Failed to import CSV") from error


class SnapshotManager:
    def __init__(self):
        self.snapshots = []

    def create(self, course):
        snapshot = copy.deepcopy(course)
        self.snapshots.append(snapshot)
        return len(self.snapshots)

    def restore(self, snapshot_number):
        if snapshot_number < 1 or snapshot_number > len(self.snapshots):
            raise StorageError("Snapshot not found")

        return copy.deepcopy(self.snapshots[snapshot_number - 1])

    def undo(self, course):
        if len(self.snapshots) == 0:
            raise StorageError("No snapshots available")

        return copy.deepcopy(self.snapshots.pop())
