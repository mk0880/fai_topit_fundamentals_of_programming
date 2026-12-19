
from dataclasses import dataclass
from typing import Iterator


@dataclass
class Submission:
    """Одна попытка сдачи лабораторной работы."""

    student_id: str
    laboratory_id: str
    attempt: int
    score: float
    comment: str = ""

    def __post_init__(self) -> None:
        """Проверяет корректность данных."""
        if not self.student_id or not self.laboratory_id:
            raise ValueError("IDs cannot be empty")

        if self.attempt <= 0:
            raise ValueError("Attempt must be positive")

        if not 0 <= self.score <= 100:
            raise ValueError("Score must be between 0 and 100")


class Student:
    """Студент и его попытки сдачи работ."""

    def __init__(self, student_id: str, name: str):
        """Создает студента."""
        if not self.is_valid_id(student_id):
            raise ValueError("Invalid student ID")

        self.student_id = student_id
        self.name = name
        self._submissions = []

    @staticmethod
    def is_valid_id(student_id: str) -> bool:
        """Проверяет корректность идентификатора."""
        return bool(student_id.strip())

    @classmethod
    def from_full_name(cls, student_id: str, full_name: str) -> "Student":
        """Создает студента по полному имени."""
        return cls(student_id, full_name)

    def add_submission(self, submission: Submission) -> None:
        """Добавляет попытку сдачи."""
        if submission.student_id != self.student_id:
            raise ValueError("Submission belongs to another student")

        self._submissions.append(submission)

    @property
    def submissions(self) -> tuple:
        """Возвращает попытки без возможности изменить внутренний список."""
        return tuple(self._submissions)

    @property
    def average_score(self) -> float:
        """Вычисляет средний результат студента."""
        if not self._submissions:
            return 0.0

        total = sum(s.score for s in self._submissions)
        return total / len(self._submissions)

    def best_score(self, laboratory_id: str) -> float | None:
        """Возвращает лучший результат по конкретной работе."""
        scores = [
            s.score for s in self._submissions
            if s.laboratory_id == laboratory_id
        ]

        if not scores:
            return None

        return max(scores)

    def sorted_submissions(self) -> list:
        """Возвращает отсортированную копию списка попыток."""
        return sorted(
            self._submissions,
            key=lambda s: (s.attempt, s.score)
        )

    def __len__(self) -> int:
        """Возвращает количество попыток."""
        return len(self._submissions)

    def __iter__(self) -> Iterator[Submission]:
        """Позволяет перебирать попытки студента."""
        return iter(self._submissions)

    def __str__(self) -> str:
        """Возвращает имя и идентификатор студента."""
        return f"{self.name} ({self.student_id})"

    def __repr__(self) -> str:
        """Возвращает отладочное представление студента."""
        return f"Student({self.student_id!r}, {self.name!r})"


class Course:
    """Хранит студентов учебного курса."""

    def __init__(self):
        """Создает пустой курс."""
        self.students = {}

    def add_student(self, student: Student) -> None:
        """Добавляет студента в курс."""
        if student.student_id in self.students:
            raise ValueError("Student already exists")

        self.students[student.student_id] = student

    def get_student(self, student_id: str) -> Student:
        """Находит студента по идентификатору."""
        if student_id not in self.students:
            raise KeyError("Student not found")

        return self.students[student_id]

    def submit(self, submission: Submission) -> None:
        """Добавляет работу соответствующему студенту."""
        student = self.get_student(submission.student_id)
        student.add_submission(submission)

    def top_students(self, limit: int = 3) -> list:
        """Возвращает студентов с лучшим средним результатом."""
        return sorted(
            self.students.values(),
            key=lambda s: s.average_score,
            reverse=True
        )[:limit]

    def __contains__(self, student_id: str) -> bool:
        """Проверяет наличие студента в курсе."""
        return student_id in self.students

    def __len__(self) -> int:
        """Возвращает количество студентов."""
        return len(self.students)

    def __iter__(self) -> Iterator[Student]:
        """Позволяет перебирать студентов курса."""
        return iter(self.students.values())


if __name__ == "__main__":

    course = Course()

    # Create students
    student1 = Student.from_full_name("S01", "Alex Smith")
    student2 = Student("S02", "John Brown")
    student3 = Student("S03", "Kate Wilson")

    course.add_student(student1)
    course.add_student(student2)
    course.add_student(student3)

    # Add submissions
    course.submit(Submission("S01", "LAB1", 1, 75))
    course.submit(Submission("S01", "LAB1", 2, 90))
    course.submit(Submission("S01", "LAB2", 1, 85))

    course.submit(Submission("S02", "LAB1", 1, 95))
    course.submit(Submission("S02", "LAB2", 1, 80))

    course.submit(Submission("S03", "LAB1", 1, 60))
    course.submit(Submission("S03", "LAB2", 1, 70))

    # More submissions
    course.submit(Submission("S01", "LAB3", 1, 88))
    course.submit(Submission("S02", "LAB3", 1, 92))
    course.submit(Submission("S03", "LAB3", 1, 78))

    # Student information
    print("Student:", student1)
    print("Representation:", repr(student1))
    print("Number of attempts:", len(student1))
    print("Average score:", student1.average_score)
    print("Best LAB1 score:", student1.best_score("LAB1"))

    # Iteration
    print("\nStudent submissions:")
    for submission in student1:
        print(submission)

    # Sorting
    print("\nSorted submissions:")
    for submission in student1.sorted_submissions():
        print(submission)

    # Course information
    print("\nNumber of students:", len(course))
    print("S01 in course:", "S01" in course)
    print("S99 in course:", "S99" in course)

    print("\nAll students:")
    for student in course:
        print(student, student.average_score)

    print("\nTop students:")
    for student in course.top_students():
        print(student, student.average_score)