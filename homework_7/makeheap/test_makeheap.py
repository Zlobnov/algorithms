import itertools
import random
import unittest

from homework_7.makeheap.source_makeheap import makeheap, makeheap_n_log_n


class MakeheapTests(unittest.TestCase):
    def check_both(self, values):
        for build in (makeheap_n_log_n, makeheap):
            with self.subTest(build=build.__name__, values=values):
                arr = list(values)
                self.assertIs(build(arr), arr)
                self.assertCountEqual(arr, values)
                for child in range(1, len(arr)):
                    self.assertLessEqual(arr[(child - 1) // 2], arr[child])

    def test_empty_single_and_pair(self):
        for values in ([], [7], [2, 1], [1, 2]):
            self.check_both(values)

    def test_walkthrough(self):
        self.check_both([9, 4, 7, 1, 3, 6, 2, 8])

    def test_negative_and_repeated_values(self):
        self.check_both([0, -4, 3, -4, -2, 0, 9, -7])
        self.check_both([5] * 20)

    def test_complete_and_incomplete_levels(self):
        for size in (7, 8, 9, 15, 16, 17, 63, 64, 65):
            self.check_both(list(range(size)))
            self.check_both(list(range(size, 0, -1)))

    def test_all_small_arrays(self):
        for size in range(7):
            for values in itertools.product((-1, 0, 1), repeat=size):
                self.check_both(values)

    def test_random_arrays(self):
        rng = random.Random(17)
        for _ in range(80):
            values = [rng.randint(-50, 50) for _ in range(rng.randrange(150))]
            self.check_both(values)

    def test_linear_build_comparison_bound(self):
        comparisons = 0

        class Key:
            def __init__(self, value):
                self.value = value

            def __lt__(self, other):
                nonlocal comparisons
                comparisons += 1
                return self.value < other.value

        for size in (1, 2, 3, 15, 16, 17, 511, 512, 513):
            comparisons = 0
            values = [Key(i) for i in range(size, 0, -1)]
            makeheap(values)
            with self.subTest(size=size):
                self.assertLess(comparisons, 2 * size)
                self.assertEqual(values[0].value, 1)


if __name__ == "__main__":
    unittest.main()
