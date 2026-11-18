import itertools
import random
import unittest
from unittest.mock import patch

from homework_6.compare.source_compare import measure_time, mergesort, quicksort


class SortingTests(unittest.TestCase):
    def check_sorts(self, numbers):
        original = numbers.copy()
        expected = sorted(numbers)
        for function in (mergesort, quicksort):
            with self.subTest(function=function.__name__, numbers=numbers[:10]):
                result = function(numbers)
                self.assertEqual(result, expected)
                self.assertEqual(numbers, original)
                self.assertIsNot(result, numbers)

    def test_empty(self):
        self.check_sorts([])

    def test_one_element(self):
        self.check_sorts([5])

    def test_two_elements(self):
        for numbers in ([2, 1], [1, 2], [2, 2]):
            self.check_sorts(numbers)

    def test_example(self):
        self.check_sorts([6, 2, 5, 1, 4, 3])

    def test_duplicates_and_negative_values(self):
        self.check_sorts([0, -8, 3, 3, -8, 7, 0, 1, -2])

    def test_sorted_longer_than_default_recursion_limit(self):
        self.check_sorts(list(range(1500)))

    def test_reverse_longer_than_default_recursion_limit(self):
        self.check_sorts(list(range(1499, -1, -1)))

    def test_all_equal_longer_than_default_recursion_limit(self):
        self.check_sorts([4] * 1500)

    def test_all_small_arrays(self):
        for size in range(7):
            for values in itertools.product((-1, 0, 1), repeat=size):
                self.check_sorts(list(values))

    def test_random_arrays(self):
        generator = random.Random(42)
        for _ in range(100):
            numbers = [generator.randrange(-100, 101)
                       for _ in range(generator.randrange(300))]
            self.check_sorts(numbers)


class TimerTests(unittest.TestCase):
    def test_result_arguments_and_elapsed_time(self):
        @measure_time
        def add(first, second=0):
            """Сложение двух чисел."""
            return first + second

        with patch("homework_6.compare.source_compare.perf_counter",
                   side_effect=[10.0, 10.25]):
            self.assertEqual(add(4, second=3), (7, 0.25))
        self.assertEqual(add.__name__, "add")
        self.assertEqual(add.__doc__, "Сложение двух чисел.")

    def test_exception_is_not_hidden(self):
        @measure_time
        def fail():
            raise ValueError("ошибка")

        with self.assertRaisesRegex(ValueError, "ошибка"):
            fail()

    def test_sort_is_measured_once(self):
        for function in (mergesort, quicksort):
            with patch("homework_6.compare.source_compare.perf_counter",
                       side_effect=[1.0, 1.5]) as clock:
                result, elapsed = measure_time(function)([4, 1, 3, 2])
            self.assertEqual(result, [1, 2, 3, 4])
            self.assertEqual(elapsed, 0.5)
            self.assertEqual(clock.call_count, 2)


if __name__ == "__main__":
    unittest.main()
