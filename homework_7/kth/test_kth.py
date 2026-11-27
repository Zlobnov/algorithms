import itertools
import random
import unittest

from homework_7.kth.source_kth import kth_largest, kth_largest_heapq


class KthLargestTests(unittest.TestCase):
    def check_rank(self, values, k, expected):
        for select in (kth_largest, kth_largest_heapq):
            with self.subTest(select=select.__name__, values=values, k=k):
                nums = list(values)
                self.assertEqual(select(nums, k), expected)
                self.assertEqual(nums, list(values))

    def test_stepik_examples(self):
        self.check_rank([3, 2, 1, 5, 6, 4], 2, 5)
        self.check_rank([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4)

    def test_singleton_and_extreme_ranks(self):
        self.check_rank([-7], 1, -7)
        self.check_rank([0, -9, 3, 8, -1], 1, 8)
        self.check_rank([0, -9, 3, 8, -1], 5, -9)

    def test_ties_at_cutoff(self):
        self.check_rank([8, 8, 8, 3, 3], 3, 8)
        self.check_rank([8, 8, 8, 3, 3], 4, 3)
        self.check_rank([4] * 100, 52, 4)

    def test_ordered_arrays(self):
        for values in (list(range(200)), list(range(199, -1, -1))):
            for k in (1, 2, 117, 199, 200):
                self.check_rank(values, k, 200 - k)

    def test_invalid_ranks(self):
        for select in (kth_largest, kth_largest_heapq):
            for nums, k in (([], 1), ([1, 2], 0), ([1, 2], -2), ([1, 2], 3)):
                with self.subTest(select=select.__name__, nums=nums, k=k):
                    with self.assertRaises(ValueError):
                        select(nums, k)

    def test_noninteger_ranks(self):
        for select in (kth_largest, kth_largest_heapq):
            for k in (True, 2.5, "1"):
                with self.subTest(select=select.__name__, k=k):
                    with self.assertRaises(TypeError):
                        select([1, 2, 3], k)

    def test_all_small_arrays_and_ranks(self):
        for size in range(1, 6):
            for values in itertools.product((-1, 0, 1), repeat=size):
                for k, expected in enumerate(sorted(values, reverse=True), 1):
                    self.check_rank(values, k, expected)

    def test_random_arrays(self):
        rng = random.Random(73)
        for _ in range(60):
            size = rng.randint(1, 100)
            values = [rng.randint(-80, 80) for _ in range(size)]
            k = rng.randint(1, size)
            self.check_rank(values, k, sorted(values, reverse=True)[k - 1])


if __name__ == "__main__":
    unittest.main()
