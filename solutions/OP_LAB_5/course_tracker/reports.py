
class Reports:
    def __init__(self, course):
        self.course = course

    def student_report(self, student_id):
        student = self.course.get_student(student_id)
        history = self.course.get_student_history(student_id)

        print(f"\nStudent: {student.full_name}")
        print(f"Group: {student.group}")
        print(f"Active: {student.is_active}")
        print(f"Submissions: {len(history)}")
        print(f"Average score: {self.course.get_average_score(student_id)}")
        print(f"Best score: {self.course.get_best_score(student_id)}")

    def group_report(self, group_name):
        stats = self.course.get_group_statistics(group_name)

        print(f"\nGroup: {stats['group']}")
        print(f"Students: {stats['student_count']}")
        print(f"Active students: {stats['active_students']}")
        print(f"Submissions: {stats['submission_count']}")
        print(f"Average score: {stats['average_score']}")
        print(f"Best score: {stats['best_score']}")

    def missing_report(self, laboratory_id):
        missing = self.course.get_missing_students(laboratory_id)

        print(f"\nStudents missing laboratory {laboratory_id}:")

        if not missing:
            print("No missing submissions.")
            return

        for student in missing:
            print(f"{student.student_id} | {student.full_name}")

    def ranking_report(self):
        ranking = self.course.get_student_ranking()

        print("\nStudent ranking:")

        if not ranking:
            print("No submissions available.")
            return

        for position, item in enumerate(ranking, start=1):
            student = item["student"]
            average = item["average_score"]

            print(
                f"{position}. {student.full_name} | "
                f"{student.student_id} | Average: {average}"
            )
