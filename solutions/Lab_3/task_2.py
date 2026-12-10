measurements = [12, 15, 11, 18, 18, 9, 21, 15, 7, 18]

def compute_sum(values):
    total = 0
    for v in values:
        total += v
    return total


def find_min(values):
    smallest = values[0]
    for v in values:
        if v < smallest:
            smallest = v
    return smallest


def find_max(values):
    largest = values[0]
    for v in values:
        if v > largest:
            largest = v
    return largest


def count_even(values):
    count = 0
    for v in values:
        if v % 2 == 0:
            count += 1
    return count


def count_above_mean(values):
    mean = compute_sum(values) / len(values)
    count = 0
    for v in values:
        if v > mean:
            count += 1
    return count


def linear_search(values, target):
    for i in range(len(values)):
        if values[i] == target:
            return i
    return -1


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def selection_sort(values):
    arr = values[:]
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def binary_search(values, target):
    low = 0
    high = len(values) - 1
    comparisons = 0
    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        if values[mid] == target:
            return mid, comparisons
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, comparisons


def linear_search_counted(values, target):
    comparisons = 0
    for i in range(len(values)):
        comparisons += 1
        if values[i] == target:
            return i, comparisons
    return -1, comparisons


def main():
    print("=== One-pass statistics ===")
    total = compute_sum(measurements)
    minimum = find_min(measurements)
    maximum = find_max(measurements)
    evens = count_even(measurements)
    above = count_above_mean(measurements)

    print(f"Sum: {total}")
    print(f"Min: {minimum}")
    print(f"Max: {maximum}")
    print(f"Even count: {evens}")
    print(f"Above mean: {above}")
    print()

    print("=== Linear search ===")
    target = int(input("Enter number to search: "))
    index = linear_search(measurements, target)
    print(f"First occurrence index: {index}")
    print()

    print("=== Prime check ===")
    n = int(input("Enter positive integer: "))
    print(f"Is {n} prime? {is_prime(n)}")
    print()

    print("=== Selection sort ===")
    sorted_measurements = selection_sort(measurements)
    print(f"Original: {measurements}")
    print(f"Sorted:   {sorted_measurements}")
    print()

    print("=== Search comparison ===")
    print(f"{'Size':>6} | {'Linear comps':>12} | {'Binary comps':>12}")
    print("-" * 36)
    for size in (10, 100, 1000):
        data = sorted_measurements * (size // len(sorted_measurements)) + sorted_measurements[:size % len(sorted_measurements)]
        data = data[:size]
        data.sort()
        target = data[-1]
        _, lin = linear_search_counted(data, target)
        _, bin_c = binary_search(data, target)
        print(f"{size:>6} | {lin:>12} | {bin_c:>12}")


if __name__ == "__main__":
    main()