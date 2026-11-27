import platform
import random
from statistics import median
from time import perf_counter_ns

from homework_6.compare.source_compare import mergesort
from homework_7.heapsort.source_heapsort import heapsort
from homework_7.makeheap.source_makeheap import makeheap, makeheap_n_log_n


FUNCTIONS = (makeheap_n_log_n, makeheap, heapsort, sorted, mergesort)
REPEATS = 7


def measure(numbers):
    expected = sorted(numbers)
    durations = {function: [] for function in FUNCTIONS}
    for repeat in range(REPEATS):
        first = repeat % len(FUNCTIONS)
        for function in FUNCTIONS[first:] + FUNCTIONS[:first]:
            values = numbers.copy()
            start = perf_counter_ns()
            result = function(values)
            elapsed = perf_counter_ns() - start
            durations[function].append(elapsed / 1_000_000)

            if function in (makeheap_n_log_n, makeheap):
                if any(result[(i - 1) // 2] > result[i] for i in range(1, len(result))):
                    raise AssertionError(f"Нарушен порядок кучи: {function.__name__}")
                if sorted(result) != expected:
                    raise AssertionError(f"Изменился набор элементов: {function.__name__}")
            elif result != expected:
                raise AssertionError(f"Ошибка сортировки: {function.__name__}")
            del result  # Освобождаем список до следующего замера.

    return [median(durations[function]) for function in FUNCTIONS]


def main():
    generator = random.Random(42)
    print(f"Python {platform.python_version()}, {platform.system()} {platform.machine()}")
    print(f"Медиана {REPEATS} запусков в миллисекундах")
    print("n\tПорядок\t" + "\t".join(function.__name__ for function in FUNCTIONS))
    for size in (1_000, 10_000, 50_000):
        ascending = list(range(size))
        shuffled = ascending.copy()
        generator.shuffle(shuffled)
        for name, numbers in (("случайный", shuffled),
                              ("возрастание", ascending),
                              ("убывание", ascending[::-1])):
            times = measure(numbers)
            print(f"{size}\t{name}\t" + "\t".join(f"{value:.3f}" for value in times))


if __name__ == "__main__":
    main()
