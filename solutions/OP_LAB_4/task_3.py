from collections import deque
from collections.abc import Iterable, Iterator
import tracemalloc
import gc


def read_measurements(lines: Iterable[str]) -> Iterator[float]:
    """Преобразует непустые строки в вещественные числа."""

    for line in lines:
        if line.strip():
            yield float(line)


def filter_range(
    values: Iterable[float],
    minimum: float,
    maximum: float
) -> Iterator[float]:
    """Пропускает значения из закрытого диапазона."""

    if minimum > maximum:
        raise ValueError("Minimum cannot exceed maximum")

    for value in values:
        if minimum <= value <= maximum:
            yield value



def moving_average(
    values: Iterable[float],
    window_size: int
) -> Iterator[float]:
    """Выдает скользящее среднее заданного размера окна."""

    if window_size <= 0:
        raise ValueError("Window size must be positive")

    window = deque()
    total = 0.0

    for value in values:
        if len(window) == window_size:
            total -= window.popleft()

        window.append(value)
        total += value

        if len(window) == window_size:
            yield total / window_size


def take(n: int, iterable: Iterable) -> Iterator:
    """Выдает первые n элементов."""

    if n < 0:
        raise ValueError("n cannot be negative")

    for index, value in enumerate(iterable):
        if index >= n:
            break
        yield value


def drop(n: int, iterable: Iterable) -> Iterator:
    """Пропускает первые n элементов."""

    if n < 0:
        raise ValueError("n cannot be negative")

    for index, value in enumerate(iterable):
        if index >= n:
            yield value


def batch(iterable: Iterable, size: int) -> Iterator[list]:
    """Разбивает последовательность на пакеты заданного размера."""

    if size <= 0:
        raise ValueError("Batch size must be positive")

    current_batch = []

    for value in iterable:
        current_batch.append(value)

        if len(current_batch) == size:
            yield current_batch
            current_batch = []

    if current_batch:
        yield current_batch


def create_pipeline(lines: Iterable[str]) -> Iterator[float]:
    """Создает конвейер обработки измерений."""

    numbers = read_measurements(lines)
    filtered = filter_range(numbers, 10.0, 20.0)
    return moving_average(filtered, 2)


def memory_test(size: int = 100_000) -> None:
    """Сравнивает пиковую память ленивой и списочной обработки."""

    # Lazy pipeline
    tracemalloc.start()

    source = range(size)
    stage1 = (x for x in source if x % 2 == 0)
    stage2 = (x * 2 for x in stage1)
    stage3 = (x + 1 for x in stage2)

    lazy_result = sum(stage3)

    lazy_peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()

    # List-based pipeline
    gc.collect()
    tracemalloc.start()

    source = list(range(size))
    stage1 = [x for x in source if x % 2 == 0]
    stage2 = [x * 2 for x in stage1]
    stage3 = [x + 1 for x in stage2]

    list_result = sum(stage3)

    list_peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()

    print("Lazy result:", lazy_result)
    print("List result:", list_result)
    print("Lazy peak memory:", lazy_peak, "bytes")
    print("List peak memory:", list_peak, "bytes")


if __name__ == "__main__":

    # Part 1: Measurement pipeline
    print("=== Measurement pipeline ===")

    raw_lines = [
        "10.0", "", "12.5", "100.0",
        "11.5", "13.0", "9.5"
    ]

    pipeline = create_pipeline(raw_lines)

    print(next(pipeline))
    #print(next(pipeline)) error stopiteration

    remaining = list(pipeline)
    print("Remaining:", remaining)

    print("Exhausted:", list(pipeline))

    new_pipeline = create_pipeline(raw_lines)
    print("New pipeline:", list(new_pipeline))

    # Part 2: Comprehensions
    print("\n=== Comprehensions ===")

    even_squares = [x ** 2 for x in range(1, 21) if x % 2 == 0]
    print("Even squares:", even_squares)

    words = ["Python", "", "Iterator", "Code", ""]
    lengths = {len(word) for word in words if word}
    print("String lengths:", lengths)

    squares = {x: x ** 2 for x in range(1, 11)}
    print("Dictionary:", squares)

    # Generator expression
    square_generator = (x ** 2 for x in range(1_000_000))
    print("Sum of squares:", sum(square_generator))

    # Part 3: take(), drop(), batch()
    print("\n=== Generator utilities ===")

    numbers = range(1, 11)

    print("Take:", list(take(3, numbers)))
    print("Drop:", list(drop(3, numbers)))
    print("Batch:", list(batch(numbers, 3)))

    # Combining utilities with the pipeline
    pipeline = create_pipeline(raw_lines)
    print("Pipeline batches:", list(batch(pipeline, 2)))

    # Part 4: Memory comparison
    print("\n=== Memory comparison ===")

    memory_test()
