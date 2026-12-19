from abc import ABC, abstractmethod
from datetime import datetime


class CourseEvent(ABC):
    """Базовый класс события курса."""

    def __init__(self):
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @property
    @abstractmethod
    def student_id(self) -> str:
        """Возвращает ID студента."""

    @abstractmethod
    def describe(self) -> str:
        """Возвращает описание события."""


class SubmissionEvent(CourseEvent):
    """Событие сдачи лабораторной работы."""

    def __init__(self, student_id: str, laboratory_id: str,
                 attempt: int, score: float):
        super().__init__()
        self._student_id = student_id
        self.laboratory_id = laboratory_id
        self.attempt = attempt
        self.score = score

    @property
    def student_id(self) -> str:
        return self._student_id

    def describe(self) -> str:
        return (
            f"{self.timestamp}: Student {self.student_id} "
            f"submitted {self.laboratory_id}, "
            f"attempt {self.attempt}, score {self.score}"
        )


class AttendanceEvent(CourseEvent):
    """Событие посещения занятия."""

    def __init__(self, student_id: str, lesson: str):
        super().__init__()
        self._student_id = student_id
        self.lesson = lesson

    @property
    def student_id(self) -> str:
        return self._student_id

    def describe(self) -> str:
        return (
            f"{self.timestamp}: Student {self.student_id} "
            f"attended {self.lesson}"
        )


class CommentEvent(CourseEvent):
    """Событие текстовой обратной связи."""

    def __init__(self, student_id: str, comment: str):
        super().__init__()
        self._student_id = student_id
        self.comment = comment

    @property
    def student_id(self) -> str:
        return self._student_id

    def describe(self) -> str:
        return (
            f"{self.timestamp}: Comment for {self.student_id}: "
            f"{self.comment}"
        )


class DeadlineEvent(CourseEvent):
    """Событие объявления срока сдачи."""

    def __init__(self, student_id: str, deadline: str):
        super().__init__()
        self._student_id = student_id
        self.deadline = deadline

    @property
    def student_id(self) -> str:
        return self._student_id

    def describe(self) -> str:
        return (
            f"{self.timestamp}: Deadline for {self.student_id}: "
            f"{self.deadline}"
        )


class CourseJournal:
    """Хранит события курса в порядке добавления."""

    def __init__(self):
        self._events = []

    def add_event(self, event: CourseEvent) -> None:
        """Добавляет событие в журнал."""
        self._events.append(event)

    def __len__(self) -> int:
        return len(self._events)

    def __iter__(self):
        return iter(self._events)

    def __getitem__(self, index):
        return self._events[index]

    def __str__(self) -> str:
        return f"CourseJournal with {len(self)} events"

    def __repr__(self) -> str:
        return f"CourseJournal(events={len(self._events)})"

    def events_for_student(self, student_id: str):
        """Выдает события конкретного студента."""
        for event in self._events:
            if event.student_id == student_id:
                yield event

    def events_by_type(self, event_type: type):
        """Выдает события заданного типа."""
        for event in self._events:
            if isinstance(event, event_type):
                yield event

    def summary(self) -> dict:
        """Возвращает количество событий каждого типа."""
        result = {}

        for event in self._events:
            name = type(event).__name__
            result[name] = result.get(name, 0) + 1

        return result


def render_timeline(events) -> str:
    """Создает временную шкалу событий."""
    return "\n".join(event.describe() for event in events)


class ScoreView:
    """Итерируемое представление оценок за сдачи."""

    def __init__(self, journal: CourseJournal):
        self.journal = journal

    def __iter__(self):
        for event in self.journal:
            if isinstance(event, SubmissionEvent):
                yield event.score


class FilteredJournalView:
    """Ленивое представление отфильтрованных событий."""

    def __init__(self, journal: CourseJournal, predicate):
        self.journal = journal
        self.predicate = predicate

    def __iter__(self):
        for event in self.journal:
            if self.predicate(event):
                yield event


if __name__ == "__main__":

    journal = CourseJournal()

    # Ten events from three students
    journal.add_event(SubmissionEvent("S01", "LAB1", 1, 75))
    journal.add_event(AttendanceEvent("S02", "Lesson 1"))
    journal.add_event(CommentEvent("S03", "Good work"))
    journal.add_event(SubmissionEvent("S01", "LAB1", 2, 90))
    journal.add_event(AttendanceEvent("S01", "Lesson 2"))
    journal.add_event(SubmissionEvent("S02", "LAB1", 1, 85))
    journal.add_event(CommentEvent("S02", "Try harder"))
    journal.add_event(SubmissionEvent("S03", "LAB2", 1, 95))
    journal.add_event(AttendanceEvent("S03", "Lesson 3"))
    journal.add_event(SubmissionEvent("S02", "LAB2", 1, 80))

    # New event type
    journal.add_event(DeadlineEvent("S01", "2026-12-25"))

    # Journal information
    print(journal)
    print(repr(journal))
    print("Number of events:", len(journal))

    # Index and slice
    print("\nFirst event:")
    print(journal[0].describe())

    print("\nFirst three events:")
    for event in journal[:3]:
        print(event.describe())

    # Events for one student
    print("\nEvents for S01:")
    for event in journal.events_for_student("S01"):
        print(event.describe())

    # Events of one type
    print("\nSubmission events:")
    for event in journal.events_by_type(SubmissionEvent):
        print(event.describe())

    # Timeline
    print("\nTimeline:")
    print(render_timeline(journal))

    # ScoreView statistics
    scores = ScoreView(journal)
    scores_list = list(scores)

    print("\nScores:", scores_list)
    print("Average score:", sum(scores_list) / len(scores_list))
    print("Second iteration:", list(scores))

    # FilteredJournalView with a named function
    def high_score(event):
        return (
            isinstance(event, SubmissionEvent)
            and event.score >= 90
        )

    high_scores = FilteredJournalView(journal, high_score)

    print("\nHigh scores:")
    for event in high_scores:
        print(event.describe())

    # FilteredJournalView with lambda
    student_events = FilteredJournalView(
        journal,
        lambda event: event.student_id == "S02"
    )

    print("\nS02 events:")
    for event in student_events:
        print(event.describe())

    # Repeated iteration
    print("\nRepeated filtered view:")
    print(len(list(student_events)))
    print(len(list(student_events)))

    # Summary
    print("\nSummary:")
    print(journal.summary())