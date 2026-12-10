submissions = [
    ("anna", "lab_01", 5),
    ("boris", "lab_01", 4),
    ("anna", "lab_02", 5),
    ("daria", "lab_01", 3),
    ("boris", "lab_02", 5),
    ("anna", "lab_01", 4),
]


def build_structures(data):
    students = set()
    labs = set()
    attempts_by_student = {}
    best = {}
    counts = {}

    for student, lab, score in data:
        students.add(student)
        labs.add(lab)

        attempts_by_student.setdefault(student, []).append((lab, score))

        key = (student, lab)
        if key not in best or score > best[key]:
            best[key] = score

        counts[key] = counts.get(key, 0) + 1

    return students, labs, attempts_by_student, best, counts


def add_submission(data, student, lab, score, structures):
    students, labs, attempts_by_student, best, counts = structures
    data.append((student, lab, score))

    students.add(student)
    labs.add(lab)
    attempts_by_student.setdefault(student, []).append((lab, score))

    key = (student, lab)
    if key not in best or score > best[key]:
        best[key] = score
    counts[key] = counts.get(key, 0) + 1

    return structures


def students_with_both_labs(data, lab_a, lab_b):
    a = {s for s, l, _ in data if l == lab_a}
    b = {s for s, l, _ in data if l == lab_b}
    return a & b


def handle_query(query, data, structures):
    students, labs, attempts_by_student, best, counts = structures
    parts = query.strip().split()
    if not parts:
        return "empty query"

    cmd = parts[0]

    match cmd:
        case "student":
            if len(parts) != 2:
                return "usage: student <name>"
            name = parts[1]
            if name not in attempts_by_student:
                return f"no data for student {name}"
            return f"{name}: {attempts_by_student[name]}"

        case "best":
            if len(parts) != 3:
                return "usage: best <student> <lab>"
            key = (parts[1], parts[2])
            if key not in best:
                return f"no result for {key}"
            return f"best {key}: {best[key]}"

        case "attempts":
            if len(parts) != 3:
                return "usage: attempts <student> <lab>"
            key = (parts[1], parts[2])
            if key not in counts:
                return f"no attempts for {key}"
            return f"attempts {key}: {counts[key]}"

        case "completed":
            if len(parts) != 2:
                return "usage: completed <lab>"
            lab = parts[1]
            names = {s for s, l, _ in data if l == lab}
            if not names:
                return f"no submissions for {lab}"
            return f"completed {lab}: {sorted(names)}"

    return f"unknown command: {cmd}"


def main():
    students, labs, attempts_by_student, best, counts = build_structures(submissions)

    print("=== Students ===")
    print(students)
    print()

    print("=== Labs ===")
    print(labs)
    print()

    print("=== Attempts by student ===")
    for name, attempts in attempts_by_student.items():
        print(f"{name}: {attempts}")
    print()

    print("=== Best results ===")
    for key, score in best.items():
        print(f"{key}: {score}")
    print()

    print("=== Attempt counts ===")
    for key, count in counts.items():
        print(f"{key}: {count}")
    print()

    print("=== Students who did both labs ===")
    both = students_with_both_labs(submissions, "lab_01", "lab_02")
    print(both)
    print()

    print("=== Adding new submission ===")
    structures = (students, labs, attempts_by_student, best, counts)
    add_submission(submissions, "daria", "lab_02", 5, structures)
    print(f"Updated best for ('daria', 'lab_02'): {best[('daria', 'lab_02')]}")
    print(f"Updated attempts for ('daria', 'lab_02'): {counts[('daria', 'lab_02')]}")
    print()

    print("=== Queries ===")
    queries = [
        "student anna",
        "best anna lab_01",
        "attempts boris lab_02",
        "completed lab_01",
        "student unknown",
        "best unknown lab_01",
        "unknowncmd test",
    ]
    for q in queries:
        print(f"> {q}")
        print(handle_query(q, submissions, structures))
        print()


if __name__ == "__main__":
    main()