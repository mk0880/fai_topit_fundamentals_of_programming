from course_tracker.utils import measure_time
from course_tracker.models import (
    Student,
    Laboratory,
    Submission,
    SubmissionHistory
)

from course_tracker.exceptions import (
    ValidationError,
    NotFoundError,
    DuplicateError
)


class Course:
    def __init__(self):
        self.students = {}
        self.laboratories = {}
        self.submissions = SubmissionHistory()

    def add_student(self, student):
        if student.student_id in self.students:
            raise DuplicateError("Student already exists")

        self.students[student.student_id] = student

    def add_laboratory(self, laboratory):
        if laboratory.laboratory_id in self.laboratories:
            raise DuplicateError("Laboratory already exists")

        self.laboratories[laboratory.laboratory_id] = laboratory

    def get_student(self, student_id):
        if student_id not in self.students:
            raise NotFoundError("Student not found")

        return self.students[student_id]

    def get_laboratory(self, laboratory_id):
        if laboratory_id not in self.laboratories:
            raise NotFoundError("Laboratory not found")

        return self.laboratories[laboratory_id]
    
    def list_students(self, sort_by="name"):
        if sort_by == "name":
            return sorted(
                self.students.values(),
                key=lambda student: student.full_name.lower()
            )

        if sort_by == "group":
            return sorted(
                self.students.values(),
                key=lambda student: student.group.lower()
            )

        if sort_by == "id":
            return sorted(
                self.students.values(),
                key=lambda student: student.student_id
            )

        raise ValidationError("Invalid sorting option")

    def search_students(self, query):
        query = query.lower()

        return [
            student for student in self.students.values()
            if query in student.full_name.lower()
        ]

    def deactivate_student(self, student_id):
        student = self.get_student(student_id)
        student.deactivate()

    def activate_student(self, student_id):
        student = self.get_student(student_id)
        student.activate()

    
    def list_laboratories(self):
        return list(self.laboratories.values())

    def search_laboratories(self, query):
        query = query.lower()

        return [
            lab for lab in self.laboratories.values()
            if query in lab.title.lower()
            or query in lab.description.lower()
            or any(query in tag for tag in lab.tags)
        ]
        
    @measure_time
    def submit(self, student_id, laboratory_id, score, comment=""):
        student = self.get_student(student_id)
        laboratory = self.get_laboratory(laboratory_id)

        if not student.is_active:
            raise ValidationError("Student is inactive")

        attempts = [
            submission for submission in self.submissions
            if submission.student_id == student_id
            and submission.laboratory_id == laboratory_id
        ]

        attempt_number = len(attempts) + 1

        submission = Submission(
            student_id,
            laboratory_id,
            attempt_number,
            score,
            laboratory.max_score,
            comment
        )

        self.submissions.add(submission)

        return submission
    
    def find_submission(self, student_id, laboratory_id, attempt):
        for submission in self.submissions:
            if (submission.student_id == student_id
                    and submission.laboratory_id == laboratory_id
                    and submission.attempt == attempt):
                return submission

        raise NotFoundError("Submission not found")

    def accept_submission(self, student_id, laboratory_id, attempt):
        submission = self.find_submission(
            student_id, laboratory_id, attempt
        )

        submission.accept()

    def reject_submission(self, student_id, laboratory_id, attempt,
                          comment=""):
        submission = self.find_submission(
            student_id, laboratory_id, attempt
        )

        submission.reject()
        submission.comment = comment

    
    def get_student_history(self, student_id):
        self.get_student(student_id)

        return [
            submission for submission in self.submissions
            if submission.student_id == student_id
        ]

    def get_best_score(self, student_id, laboratory_id=None):
        history = self.get_student_history(student_id)

        if laboratory_id is not None:
            history = [
                submission for submission in history
                if submission.laboratory_id == laboratory_id
            ]

        if not history:
            return None

        return max(submission.score for submission in history)

    def get_average_score(self, student_id):
        history = self.get_student_history(student_id)

        if not history:
            return 0

        total = sum(submission.score for submission in history)

        return total / len(history)

    
    def get_missing_students(self, laboratory_id):
        self.get_laboratory(laboratory_id)

        submitted_students = {
            submission.student_id
            for submission in self.submissions
            if submission.laboratory_id == laboratory_id
        }

        return [
            student for student in self.students.values()
            if student.is_active
            and student.student_id not in submitted_students
        ]

    def get_all_missing(self):
        missing = {}

        for laboratory_id in self.laboratories:
            missing[laboratory_id] = self.get_missing_students(
                laboratory_id
            )

        return missing


    def get_group_statistics(self, group_name):
        students = [
            student for student in self.students.values()
            if student.group == group_name
        ]

        student_ids = {
            student.student_id for student in students
        }

        submissions = [
            submission for submission in self.submissions
            if submission.student_id in student_ids
        ]

        scores = [
            submission.score for submission in submissions
        ]

        return {
            "group": group_name,
            "student_count": len(students),
            "active_students": sum(
                1 for student in students if student.is_active
            ),
            "submission_count": len(submissions),
            "average_score": (
                sum(scores) / len(scores) if scores else 0
            ),
            "best_score": max(scores) if scores else None
        }

    
    def get_student_ranking(self, limit=5):
        if limit <= 0:
            raise ValidationError("Limit must be positive")

        ranking = []

        for student in self.students.values():
            scores = [
                submission.score
                for submission in self.submissions
                if submission.student_id == student.student_id
            ]

            if scores:
                average = sum(scores) / len(scores)

                ranking.append({
                    "student": student,
                    "average_score": average
                })

        ranking.sort(
            key=lambda item: item["average_score"],
            reverse=True
        )

        if len(ranking) <= limit:
            return ranking

        cutoff_score = ranking[limit - 1]["average_score"]

        return [
            item for item in ranking
            if item["average_score"] >= cutoff_score
        ]

    def iter_submissions(self, student_id=None, laboratory_id=None):
        for submission in self.submissions:
            if student_id is not None:
                if submission.student_id != student_id:
                    continue

            if laboratory_id is not None:
                if submission.laboratory_id != laboratory_id:
                    continue

            yield submission
