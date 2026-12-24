import datetime
from course_tracker.exceptions import ValidationError


class Student:
    def __init__(self, student_id, full_name, group):
        if not student_id or any(char.isspace() for char in student_id):
            raise ValidationError("Invalid student ID")

        if not full_name or not full_name.strip():
            raise ValidationError("Student name cannot be empty")

        self.student_id = student_id
        self.full_name = full_name
        self.group = group
        self.registration_date = datetime.date.today()
        self.is_active = True

    def deactivate(self):
        self.is_active = False

    def activate(self):
        self.is_active = True

class Laboratory:
    def __init__(self, laboratory_id, title, max_score, deadline,
                 description="", tags=None):

        if not laboratory_id or not laboratory_id.strip():
            raise ValidationError("Laboratory ID cannot be empty")

        if not title or not title.strip():
            raise ValidationError("Laboratory title cannot be empty")

        if max_score <= 0:
            raise ValidationError("Maximum score must be positive")

        if tags is None:
            tags = []

        normalized_tags = set()

        for tag in tags:
            tag = tag.strip().lower()

            if not tag:
                raise ValidationError("Tags cannot be empty")

            if tag in normalized_tags:
                raise ValidationError("Duplicate tags are not allowed")

            normalized_tags.add(tag)

        self.laboratory_id = laboratory_id
        self.title = title
        self.description = description
        self.max_score = max_score
        self.deadline = deadline
        self.tags = normalized_tags
        

class Submission:
    STATUSES = {"submitted", "accepted", "rejected"}

    def __init__(self, student_id, laboratory_id, attempt,
                 score, max_score, comment="",
                 status="submitted"):

        if not student_id or not student_id.strip():
            raise ValidationError("Student ID cannot be empty")

        if not laboratory_id or not laboratory_id.strip():
            raise ValidationError("Laboratory ID cannot be empty")

        if attempt <= 0:
            raise ValidationError("Attempt number must be positive")

        if score < 0 or score > max_score:
            raise ValidationError("Score is outside the allowed range")

        if status not in self.STATUSES:
            raise ValidationError("Invalid submission status")

        self.student_id = student_id
        self.laboratory_id = laboratory_id
        self.attempt = attempt
        self.score = score
        self.submitted_at = datetime.datetime.now()
        self.comment = comment
        self.status = status

    def accept(self):
        self.status = "accepted"

    def reject(self):
        self.status = "rejected"


class SubmissionHistory:
    def __init__(self):
        self.submissions = []

    def add(self, submission):
        self.submissions.append(submission)

    def __len__(self):
        return len(self.submissions)

    def __getitem__(self, index):
        return self.submissions[index]

    def __iter__(self):
        return iter(self.submissions)
