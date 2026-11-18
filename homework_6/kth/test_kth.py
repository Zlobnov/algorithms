import itertools
import random
import unittest

from homework_6.kth.source_kth import kth_largest


class KthLargestTests(unittest.TestCase):
    def test_first_example(self):
        self.assertEqual(kth_largest([3, 2, 1, 5, 6, 4], 2), 5)

    def test_second_example(self):
        self.assertEqual(kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4)

    def test_single_element(self):
        self.assertEqual(kth_largest([8], 1), 8)

    def test_first_and_last_positions(self):
        values = [4, -7, 9, 0, 2]
        self.assertEqual(kth_largest(values, 1), 9)
        self.assertEqual(kth_largest(values, len(values)), -7)

    def test_repeated_values_count_separately(self):
        values = [5, 2, 5, 1, 5, 2]
        self.assertEqual(
            [kth_largest(values, k) for k in range(1, 7)],
            [5, 5, 5, 2, 2, 1],
        )

    def test_negative_values_and_zero(self):
        values = [-9, -1, -4, 0, -1]
        self.assertEqual(kth_largest(values, 3), -1)
        self.assertEqual(kth_largest(values, 4), -4)

    def test_input_is_unchanged(self):
        values = [3, 2, 1, 5, 6, 4]
        original = values.copy()
        for k in range(1, len(values) + 1):
            kth_largest(values, k)
            self.assertEqual(values, original)

    def test_large_equal_input(self):
        values = [7] * 5000
        for k in (1, 2500, 5000):
            with self.subTest(k=k):
                self.assertEqual(kth_largest(values, k), 7)

    def test_sorted_and_reversed_inputs(self):
        ascending = list(range(5000))
        descending = ascending[::-1]
        for values in (ascending, descending):
            for k in (1, 2, 2500, 4999, 5000):
                with self.subTest(first=values[0], k=k):
                    self.assertEqual(kth_largest(values, k), 5000 - k)

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            kth_largest([], 1)

    def test_k_out_of_range(self):
        for k in (-3, 0, 4):
            with self.subTest(k=k), self.assertRaises(ValueError):
                kth_largest([3, 1, 2], k)

    def test_noninteger_k(self):
        for k in (1.0, "1", None, True, False):
            with self.subTest(k=k), self.assertRaises(TypeError):
                kth_largest([3, 1, 2], k)

    def test_all_small_arrays(self):
        for size in range(1, 6):
            for values in itertools.product((-1, 0, 1), repeat=size):
                expected = sorted(values, reverse=True)
                for k in range(1, size + 1):
                    with self.subTest(values=values, k=k):
                        self.assertEqual(kth_largest(values, k), expected[k - 1])

    def test_random_arrays(self):
        generator = random.Random(42)
        for case in range(100):
            values = [generator.randrange(-100, 101)
                      for _ in range(generator.randrange(1, 81))]
            expected = sorted(values, reverse=True)
            for k in range(1, len(values) + 1):
                with self.subTest(case=case, k=k):
                    self.assertEqual(kth_largest(values, k), expected[k - 1])


if __name__ == "__main__":
    unittest.main()
