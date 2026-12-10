def classify_level(score: int, absences: int) -> str:
    if score >= 90:
        level = "excellent"
    elif score >= 75:
        level = "good"
    elif score >= 60:
        level = "satisfactory"
    else:
        level = "insufficient"

    if absences > 3:
        order = ["insufficient", "satisfactory", "good", "excellent"]
        idx = order.index(level)
        if idx > 0:
            level = order[idx - 1]

    return level


def work_explanation(work_type: str) -> str:
    match work_type:
        case "exam":
            return "examination work"
        case "project":
            return "project work"
        case "practice":
            return "practical work"
        case _:
            return "unknown work type"


def process_record(score: int, work_type: str, absences: int) -> str:
    if not (0 <= score <= 100):
        return f"Error: score {score} is out of range 0-100"
    if not (0 <= absences <= 5):
        return f"Error: absences {absences} is out of range 0-5"

    level = classify_level(score, absences)
    explanation = work_explanation(work_type)
    return f"Score: {score}, Type: {explanation}, Absences: {absences}, Level: {level}"


def main():
    # Part 1-3: single record
    score = int(input("Enter score (0-100): "))
    work_type = input("Enter work type (exam/project/practice): ")
    absences = int(input("Enter absences (0-5): "))

    print(process_record(score, work_type, absences))
    print()

    # Part 4: test scenarios
    print("=== Test Scenarios ===")
    test_cases = [
        (0, "exam", 0),
        (59, "project", 2),
        (60, "practice", 0),
        (74, "exam", 5),
        (75, "project", 1),
        (89, "practice", 4),
        (90, "exam", 3),
        (100, "project", 0),
        (85, "unknown", 2),
        (70, "exam", 6),
        (101, "exam", 0),
    ]
    for s, w, a in test_cases:
        print(process_record(s, w, a))
    print()

    # Practical extension: list of records
    print("=== Batch Processing ===")
    records = [
        (95, "exam", 0),
        (82, "project", 2),
        (67, "practice", 4),
        (45, "exam", 1),
        (78, "project", 0),
        (91, "practice", 3),
        (59, "exam", 5),
        (88, "project", 1),
        (73, "practice", 2),
        (100, "exam", 0),
        (61, "project", 4),
    ]

    level_counts = {"excellent": 0, "good": 0, "satisfactory": 0, "insufficient": 0}

    for s, w, a in records:
        result = process_record(s, w, a)
        print(result)
        if "Level: " in result:
            level = result.split("Level: ")[1]
            level_counts[level] += 1

    print()
    print("=== Summary ===")
    for level, count in level_counts.items():
        print(f"{level}: {count}")


if __name__ == "__main__":
    main()