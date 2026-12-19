
def consume(iterable) -> list:
    """Собирает элементы iterable, вручную используя iter() и next()."""

    iterator = iter(iterable)
    result = []

    while True:
        try:
            value = next(iterator)
            result.append(value)
        except StopIteration:
            break

    return result


def my_enumerate(iterable, start=0):
    """Возвращает пары (индекс, значение) для элементов iterable."""

    index = start

    for value in iterable:
        yield index, value
        index += 1


def my_zip(first, second):
    """Объединяет два iterable в пары до окончания короткого."""

    iterator1 = iter(first)
    iterator2 = iter(second)

    while True:
        try:
            value1 = next(iterator1)
            value2 = next(iterator2)
            yield value1, value2
        except StopIteration:
            return


if __name__ == "__main__":

    # Part 1: Iteration protocol
    print("=== Part 1: Iteration protocol ===")

    values = [10, 20, 30]
    iterator = iter(values)

    print(iterator is values)          # False
    print(iter(iterator) is iterator)  # True

    print(next(iterator))  # 10
    print(next(iterator))  # 20
    print(next(iterator))  # 30

    # Fourth next() raises StopIteration:
    # print(next(iterator))

    # Part 2: consume()
    print("\n=== Part 2: consume() ===")

    print(consume([1, 2, 3]))
    print(consume((10, 20, 30)))
    print(consume("Python"))
    print(consume(range(1, 6)))

    iterator = iter([100, 200, 300, 400])
    print(next(iterator))
    print(consume(iterator))

    # Part 3: Repeated traversal
    print("\n=== Part 3: Repeated traversal ===")

    values = [1, 2, 3]
    iterator = iter(values)

    print(consume(values))
    print(consume(values))

    print(consume(iterator))
    print(consume(iterator))

    # Part 4: my_enumerate()
    print("\n=== Part 4: my_enumerate() ===")

    print(list(my_enumerate([10, 20, 30])))
    print(list(my_enumerate("ABC", start=1)))

    squares = (x ** 2 for x in range(1, 4))
    print(list(my_enumerate(squares)))

    # Part 5: my_zip()
    print("\n=== Part 5: my_zip() ===")

    print(list(my_zip([1, 2, 3], ["A", "B", "C"])))
    print(list(my_zip("Python", "ABC")))

    first = (x for x in range(1, 5))
    second = (x * 10 for x in range(1, 3))
    print(list(my_zip(first, second)))
