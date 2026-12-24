from course_tracker.reports import Reports
from course_tracker.services import Course
from course_tracker.storage import Storage, SnapshotManager
from course_tracker.models import Student, Laboratory
from course_tracker.exceptions import CourseTrackerError, StorageError
from course_tracker.utils import setup_logging
from course_tracker.utils import setup_logging, show_memory_usage

class CLI:
    
    def __init__(self):
        self.running = True
        self.storage = Storage("data/course.json")
        self.snapshots = SnapshotManager()
        self.logger = setup_logging()
        self.logger.info("CourseTracker started")

        try:
            self.course = self.storage.load()
            print("Course data loaded.")
        except StorageError:
            self.course = Course()
            print("Starting with an empty course.")

        self.reports = Reports(self.course)


    def show_help(self):
        print("""
CourseTracker commands:
  help
  save
  student add
  student list
  student show
  student search
  student activate
  student deactivate
  lab add
  lab list
  lab show
  lab search
  submit
  submission accept
  submission reject
  submission history
  report student
  report group
  report missing
  report ranking
  data export
  data import
  data snapshot
  data restore
  data undo
  exit
  memory
""")

    def run(self):
        print("Welcome to CourseTracker!")
        self.show_help()

        while self.running:
            command = input("CourseTracker> ").strip()

            if not command:
                continue

            try:
                self.execute(command)
            except CourseTrackerError as error:
                self.logger.error("Application error: %s", error)
                print(f"Error: {error}")

            except ValueError as error:
                self.logger.error("Invalid input: %s", error)
                print("Invalid input.")

    def execute(self, command):
        parts = command.split()
        action = parts[0].lower()

        if action == "help":
            self.show_help()

        elif action == "save":
            self.storage.save(self.course)
            print("Course data saved.")

        elif action == "student":
            self.handle_student(parts[1:])
            
        elif action == "lab":
                    self.handle_lab(parts[1:])
                    
        elif action == "submit":
            self.handle_submit()

        elif action == "submission":
            self.handle_submission(parts[1:])
            
        elif action == "report":
            self.handle_report(parts[1:])
            
        elif action == "data":
            self.handle_data(parts[1:])
            
        elif command == "memory":
            show_memory_usage()

        elif action == "exit":
            self.running = False
            print("Goodbye!")

        else:
            print("Unknown command. Type 'help' for help.")

    def handle_student(self, args):
        if not args:
            print("Specify a student command.")
            return

        action = args[0].lower()

        if action == "add":
            student_id = input("Student ID: ")
            full_name = input("Full name: ")
            group = input("Group: ")

            student = Student(student_id, full_name, group)
            self.course.add_student(student)
            self.logger.info("Student added: %s", student.student_id)

            print("Student added.")

        elif action == "list":
            students = self.course.list_students()

            if not students:
                print("No students registered.")
                return

            for student in students:
                status = "Active" if student.is_active else "Inactive"
                print(
                    f"{student.student_id} | "
                    f"{student.full_name} | "
                    f"{student.group} | {status}"
                )

        elif action == "show":
            student_id = input("Student ID: ")
            student = self.course.get_student(student_id)

            print(f"ID: {student.student_id}")
            print(f"Name: {student.full_name}")
            print(f"Group: {student.group}")
            print(f"Active: {student.is_active}")
            print(f"Registered: {student.registration_date}")

        elif action == "search":
            query = input("Name to search: ")
            students = self.course.search_students(query)

            for student in students:
                print(f"{student.student_id} | {student.full_name}")

            if not students:
                print("No students found.")

        elif action == "activate":
            student_id = input("Student ID: ")
            self.course.activate_student(student_id)
            print("Student activated.")

        elif action == "deactivate":
            student_id = input("Student ID: ")
            self.course.deactivate_student(student_id)
            print("Student deactivated.")

        else:
            print("Unknown student command.")

    def handle_lab(self, args):
        if not args:
            print("Specify a laboratory command.")
            return

        action = args[0].lower()

        if action == "add":
            laboratory_id = input("Laboratory ID: ")
            title = input("Title: ")
            description = input("Description: ")
            max_score = float(input("Maximum score: "))
            deadline = input("Deadline (YYYY-MM-DD): ")
            tags = input("Tags (comma-separated): ").split(",")

            from datetime import date

            laboratory = Laboratory(
                laboratory_id,
                title,
                max_score,
                date.fromisoformat(deadline),
                description,
                tags
            )

            self.course.add_laboratory(laboratory)
            self.logger.info("Laboratory added: %s", laboratory.laboratory_id)
            print("Laboratory added.")

        elif action == "list":
            laboratories = self.course.list_laboratories()

            if not laboratories:
                print("No laboratories registered.")
                return

            for lab in laboratories:
                print(
                    f"{lab.laboratory_id} | "
                    f"{lab.title} | "
                    f"{lab.max_score} points | "
                    f"{lab.deadline}"
                )

        elif action == "show":
            laboratory_id = input("Laboratory ID: ")
            lab = self.course.get_laboratory(laboratory_id)

            print(f"ID: {lab.laboratory_id}")
            print(f"Title: {lab.title}")
            print(f"Description: {lab.description}")
            print(f"Maximum score: {lab.max_score}")
            print(f"Deadline: {lab.deadline}")
            print(f"Tags: {', '.join(sorted(lab.tags))}")

        elif action == "search":
            query = input("Search query: ")
            laboratories = self.course.search_laboratories(query)

            for lab in laboratories:
                print(f"{lab.laboratory_id} | {lab.title}")

            if not laboratories:
                print("No laboratories found.")

        else:
            print("Unknown laboratory command.")

    def handle_submission(self, args):
        if not args:
            print("Specify a submission command.")
            return

        action = args[0].lower()

        if action == "accept":
            student_id = input("Student ID: ")
            laboratory_id = input("Laboratory ID: ")
            attempt = int(input("Attempt number: "))

            self.course.accept_submission(
                student_id, laboratory_id, attempt
            )
            self.logger.info(
                "Submission accepted: %s, %s, attempt %s",
                student_id, laboratory_id, attempt
            )
            print("Submission accepted.")

        elif action == "reject":
            student_id = input("Student ID: ")
            laboratory_id = input("Laboratory ID: ")
            attempt = int(input("Attempt number: "))
            comment = input("Rejection comment: ")

            self.course.reject_submission(
                student_id, laboratory_id, attempt, comment
            )
            self.logger.info(
                "Submission rejected: %s, %s, attempt %s",
                student_id, laboratory_id, attempt
            )
            print("Submission rejected.")

        elif action == "history":
            student_id = input("Student ID: ")
            submissions = self.course.get_student_history(student_id)

            if not submissions:
                print("No submissions found.")
                return

            for submission in submissions:
                print(
                    f"{submission.laboratory_id} | "
                    f"Attempt {submission.attempt} | "
                    f"{submission.score} points | "
                    f"{submission.status} | "
                    f"{submission.submitted_at}"
                )

        else:
            print("Unknown submission command.")

    def handle_submit(self):
        student_id = input("Student ID: ")
        laboratory_id = input("Laboratory ID: ")
        score = float(input("Score: "))
        comment = input("Comment: ")

        submission = self.course.submit(
            student_id, laboratory_id, score, comment
        )

        print(f"Submission created. Attempt: {submission.attempt}")

    def handle_report(self, args):
        if not args:
            print("Specify a report command.")
            return

        action = args[0].lower()

        if action == "student":
            student_id = input("Student ID: ")
            self.reports.student_report(student_id)

        elif action == "group":
            group_name = input("Group: ")
            self.reports.group_report(group_name)

        elif action == "missing":
            laboratory_id = input("Laboratory ID: ")
            self.reports.missing_report(laboratory_id)

        elif action == "ranking":
            self.reports.ranking_report()

        else:
            print("Unknown report command.")

    def handle_data(self, args):
        if not args:
            print("Specify a data command.")
            return

        action = args[0].lower()

        if action == "export":
            filename = input("CSV filename: ")
            self.storage.export_csv(self.course, filename)
            print("CSV exported.")

        elif action == "import":
            filename = input("CSV filename: ")
            self.storage.import_csv(self.course, filename)
            print("CSV imported.")

        elif action == "snapshot":
            number = self.snapshots.create(self.course)
            print(f"Snapshot {number} created.")

        elif action == "restore":
            number = int(input("Snapshot number: "))
            self.course = self.snapshots.restore(number)
            self.reports = Reports(self.course)
            print("Snapshot restored.")

        elif action == "undo":
            self.course = self.snapshots.undo(self.course)
            self.reports = Reports(self.course)
            print("Last snapshot restored.")

        else:
            print("Unknown data command.")
