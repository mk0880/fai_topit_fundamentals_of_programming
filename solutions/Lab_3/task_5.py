students = {
    "Анна": [78, 91, 84, 88],
    "Борис": [60, 72, 68],
    "Дарья": [95, 93, 97, 90],
    "Илья": [55, 61],
}


def mean(values):
    if not values:
        return 0.0
    total = 0
    for v in values:
        total += v
    return total / len(values)


def minimum(values):
    if not values:
        return None
    smallest = values[0]
    for v in values:
        if v < smallest:
            smallest = v
    return smallest


def maximum(values):
    if not values:
        return None
    largest = values[0]
    for v in values:
        if v > largest:
            largest = v
    return largest


def classify(score):
    if score >= 90:
        return "excellent"
    if score >= 75:
        return "good"
    if score >= 60:
        return "satisfactory"
    return "insufficient"


def student_summary(name, results):
    if not results:
        return {
            "name": name,
            "count": 0,
            "mean": None,
            "min": None,
            "max": None,
            "category": "no results",
        }
    avg = mean(results)
    return {
        "name": name,
        "count": len(results),
        "mean": avg,
        "min": minimum(results),
        "max": maximum(results),
        "category": classify(avg),
    }


def group_summary(students):
    if not students:
        return {
            "student_count": 0,
            "group_mean": None,
            "categories": {},
        }

    all_scores = []
    categories = {}
    for results in students.values():
        all_scores.extend(results)

    for name, results in students.items():
        s = student_summary(name, results)
        cat = s["category"]
        categories[cat] = categories.get(cat, 0) + 1

    return {
        "student_count": len(students),
        "group_mean": mean(all_scores),
        "categories": categories,
    }


def find_top_students(students):
    if not students:
        return []
    best = None
    top = []
    for name, results in students.items():
        s = student_summary(name, results)
        if s["mean"] is None:
            continue
        if best is None or s["mean"] > best:
            best = s["mean"]
            top = [name]
        elif s["mean"] == best:
            top.append(name)
    return top


def format_report(student_data, group_data):
    lines = []
    lines.append("=== Student Report ===")
    for s in student_data:
        if s["mean"] is None:
            lines.append(f"{s['name']}: no results")
        else:
            lines.append(
                f"{s['name']}: mean={s['mean']:.2f}, "
                f"min={s['min']}, max={s['max']}, category={s['category']}"
            )
    lines.append("")
    lines.append("=== Group Summary ===")
    lines.append(f"Students: {group_data['student_count']}")
    if group_data["group_mean"] is None:
        lines.append("Group mean: n/a")
    else:
        lines.append(f"Group mean: {group_data['group_mean']:.2f}")
    lines.append("Categories:")
    for cat, count in group_data["categories"].items():
        lines.append(f"  {cat}: {count}")
    return "\n".join(lines)


def build_rating(students):
    items = []
    for name, results in students.items():
        s = student_summary(name, results)
        items.append((name, s["mean"]))
    items.sort(key=lambda x: (x[1] is None, -(x[1] if x[1] is not None else 0)))
    return items


def main():
    student_data = [student_summary(n, r) for n, r in students.items()]
    group_data = group_summary(students)
    top = find_top_students(students)

    print(format_report(student_data, group_data))
    print()

    print("=== Top students ===")
    print(top)
    print()

    print("=== Rating (original dict unchanged) ===")
    rating = build_rating(students)
    for rank, (name, avg) in enumerate(rating, 1):
        if avg is None:
            print(f"{rank}. {name}: no results")
        else:
            print(f"{rank}. {name}: {avg:.2f}")
    print()

    print("=== Edge cases ===")
    cases = [
        ("single student", {"Один": [80]}),
        ("multiple leaders", {"A": [90, 90], "B": [90, 90]}),
        ("empty group", {}),
        ("student without results", {"Пусто": []}),
        ("boundary categories", {"X": [90], "Y": [89], "Z": [75], "W": [74], "V": [60], "U": [59]}),
    ]
    for title, data in cases:
        print(f"--- {title} ---")
        sd = [student_summary(n, r) for n, r in data.items()]
        gd = group_summary(data)
        print(format_report(sd, gd))
        print(f"top: {find_top_students(data)}")
        print()


if __name__ == "__main__":
    main()