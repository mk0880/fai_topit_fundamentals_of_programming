# task_4.py

def arithmetic_mean(values: list[float]) -> float:
    if not values:
        return 0.0
    total = 0
    for v in values:
        total += v
    return total / len(values)


def normalize_name(name: str) -> str:
    parts = name.split()
    if not parts:
        return ""
    return " ".join(part.capitalize() for part in parts)


def build_report(
    student: str,
    results: list[int],
    *,
    precision: int = 2,
    prefix: str = "Result",
) -> str:
    if not results:
        return f"{prefix} for {student}: no results"
    mean = arithmetic_mean(results)
    return f"{prefix} for {student}: {mean:.{precision}f}"


def collect_tags(*tags: str, lowercase: bool = True) -> tuple[str, ...]:
    cleaned = []
    for tag in tags:
        t = tag.strip()
        if not t:
            continue
        if lowercase:
            t = t.lower()
        if t not in cleaned:
            cleaned.append(t)
    return tuple(cleaned)


def demonstrate_legb():
    course = "Python"

    def outer():
        course = "Outer"

        def inner():
            nonlocal course
            course = "Inner"
            return course

        result = inner()
        return course, result

    return course, outer()


def add_result(value, results=None):
    if results is None:
        results = []
    results.append(value)
    return results


def apply_to_results(operation, values):
    return [operation(v) for v in values]


def make_threshold_checker(threshold):
    def check(value):
        return value >= threshold
    return check


def main():
    # arithmetic_mean
    assert arithmetic_mean([1, 2, 3]) == 2.0
    assert arithmetic_mean([5]) == 5.0
    assert arithmetic_mean([]) == 0.0
    print(f"mean([78, 91, 84, 88]) = {arithmetic_mean([78, 91, 84, 88])}")
    print()

    # normalize_name
    assert normalize_name("  anna  maria  ") == "Anna Maria"
    assert normalize_name("BORIS") == "Boris"
    assert normalize_name("") == ""
    print(f"normalize_name('  anna  maria  ') = '{normalize_name('  anna  maria  ')}'")
    print()

    # build_report
    assert build_report("Anna", [78, 91, 84, 88]) == "Result for Anna: 85.25"
    assert build_report("Boris", [60, 72, 68], precision=1, prefix="Average") == "Average for Boris: 66.7"
    assert build_report("Daria", []) == "Result for Daria: no results"
    print(build_report("Anna", [78, 91, 84, 88]))
    print(build_report("Boris", [60, 72, 68], precision=1, prefix="Average"))
    print(build_report("Daria", []))
    print()

    # collect_tags
    assert collect_tags("Python", " python ", "LAB", "", "lab") == ("python", "lab")
    assert collect_tags("A", "B", "A", lowercase=False) == ("A", "B")
    assert collect_tags() == ()
    print(f"collect_tags('Python', ' python ', 'LAB', '', 'lab') = {collect_tags('Python', ' python ', 'LAB', '', 'lab')}")
    print()

    # positional and keyword arguments
    print(build_report("Anna", [78, 91, 84, 88], precision=3, prefix="Score"))
    print()

    # unpacking list and dict
    args = ["Anna", [78, 91, 84, 88]]
    kwargs = {"precision": 1, "prefix": "Mean"}
    print(build_report(*args, **kwargs))
    print()

    # LEGB
    print("=== LEGB ===")
    global_course, (outer_course, inner_result) = demonstrate_legb()
    print(f"global course: {global_course}")
    print(f"outer course after inner: {outer_course}")
    print(f"inner returned: {inner_result}")
    print()

    # mutable default
    print("=== Mutable default ===")
    print(add_result(1))
    print(add_result(2))
    print(add_result(3))
    print()

    # apply_to_results
    print("=== apply_to_results ===")
    values = [78, 91, 84, 88]
    print(apply_to_results(lambda v: v + 5, values))
    print(apply_to_results(abs, [-3, 4, -5]))
    print()

    # make_threshold_checker
    print("=== Threshold checkers ===")
    check_60 = make_threshold_checker(60)
    check_90 = make_threshold_checker(90)
    for v in [55, 60, 75, 90, 95]:
        print(f"{v}: pass60={check_60(v)}, pass90={check_90(v)}")


if __name__ == "__main__":
    main()