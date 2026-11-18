import platform
import random
from statistics import median

from homework_6.compare.source_compare import measure_time, mergesort, quicksort


def compare(size=2000, repeats=5):
    generator = random.Random(42)
    cases = {
        "random": generator.sample(range(size * 10), size),
        "sorted": list(range(size)),
        "reverse": list(range(size - 1, -1, -1)),
        "all_equal": [7] * size,
    }
    functions = (measure_time(mergesort), measure_time(quicksort))
    print(f"Python {platform.python_version()}, n={size}, повторов={repeats}")
    print("Медиана времени, мс; отношение quicksort / mergesort")
    print(f"{'Массив':<12} {'mergesort':>12} {'quicksort':>12} {'Отношение':>12}")

    for name, numbers in cases.items():
        expected = sorted(numbers)
        durations = {function.__name__: [] for function in functions}
        for repeat in range(repeats):
            order = functions if repeat % 2 == 0 else functions[::-1]
            for function in order:
                result, elapsed = function(numbers)
                if result != expected:
                    raise AssertionError(f"Неверный результат: {function.__name__}")
                durations[function.__name__].append(elapsed * 1000)

        merge_ms = median(durations["mergesort"])
        quick_ms = median(durations["quicksort"])
        print(f"{name:<12} {merge_ms:12.3f} {quick_ms:12.3f} {quick_ms / merge_ms:12.2f}")


if __name__ == "__main__":
    compare()
