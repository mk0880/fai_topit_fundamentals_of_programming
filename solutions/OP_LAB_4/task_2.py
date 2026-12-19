
class StepRange:

    def __init__(self, start: int, stop: int, step: int) -> None:
        """Создает диапазон с началом, концом и шагом."""
        if step == 0:
            raise ValueError("Step cannot be zero")

        self.start = start
        self.stop = stop
        self.step = step

    def __iter__(self) -> StepRangeIterator:
        """Создает новый независимый итератор."""
        return StepRangeIterator(self.start, self.stop, self.step)

    def __len__(self) -> int:
        """Возвращает количество элементов диапазона."""
        if self.step > 0:
            if self.start >= self.stop:
                return 0
            return (self.stop - self.start - 1) // self.step + 1

        if self.start <= self.stop:
            return 0
        return (self.start - self.stop - 1) // (-self.step) + 1

    def __contains__(self, value: int) -> bool:
        """Проверяет принадлежность числа диапазону без перебора."""
        if not isinstance(value, int):
            return False

        if self.step > 0:
            return (
                self.start <= value < self.stop
                and (value - self.start) % self.step == 0
            )

        return (
            self.start >= value > self.stop
            and (self.start - value) % (-self.step) == 0
        )

    def __repr__(self) -> str:
        """Возвращает отладочное представление диапазона."""
        return f"StepRange({self.start}, {self.stop}, {self.step})"


class StepRangeIterator:
    """Итератор для последовательности StepRange."""

    def __init__(self, start: int, stop: int, step: int) -> None:
        """Сохраняет параметры и начальное состояние обхода."""
        self.current = start
        self.stop = stop
        self.step = step

    def __iter__(self) -> StepRangeIterator:
        """Возвращает сам итератор."""
        return self

    def __next__(self) -> int:
        """Возвращает следующее число или вызывает StopIteration."""

        if self.step > 0:
            if self.current >= self.stop:
                raise StopIteration
        else:
            if self.current <= self.stop:
                raise StopIteration

        value = self.current
        self.current += self.step
        return value


if __name__ == "__main__":

    # Part 1: Basic tests
    print("=== Basic tests ===")

    print(list(StepRange(0, 5, 1)))
    print(list(StepRange(5, 0, -1)))
    print(list(StepRange(0, 0, 1)))
    print(list(StepRange(0, 5, -1)))

    # Part 2: Zero step
    print("\n=== Zero step ===")

    try:
        numbers = StepRange(0, 10, 0)
    except ValueError as error:
        print(error)

    # Part 3: Independent iterators
    print("\n=== Independent iterators ===")

    numbers = StepRange(0, 6, 2)

    first = iter(numbers)
    second = iter(numbers)

    print(next(first))   # 0
    print(next(first))   # 2
    print(next(second))  # 0

    print("First current:", first.current)    # 4
    print("Second current:", second.current)  # 2

    print(next(first))   # 4
    print(next(second))  # 2

    # Part 4: Additional methods
    print("\n=== Additional methods ===")

    numbers = StepRange(2, 11, 3)

    print(repr(numbers))
    print(len(numbers))
    print(8 in numbers)
    print(9 in numbers)

    # Part 5: Membership comparison
    print("\n=== Membership comparison ===")

    large_range = StepRange(0, 1_000_000, 1)
    target = 999_999

    print(target in large_range)
    print(large_range.__contains__(target))

    operations = 0

    for value in large_range:
        operations += 1
        if value == target:
            break

    print("Sequential iterations:", operations)

    # Part 6: Integration with Task 1
    print("\n=== Task 1 integration ===")

    from task_1 import my_enumerate, my_zip

    numbers = StepRange(2, 11, 3)

    print(list(my_enumerate(numbers)))
    print(list(my_zip(numbers, "ABC")))
