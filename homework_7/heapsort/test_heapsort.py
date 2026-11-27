import itertools
import random
import unittest

from homework_7.heapsort.source_heapsort import heapsort


class HeapsortTests(unittest.TestCase):
    def check_sort(self, values):
        arr = list(values)
        expected = sorted(arr)
        self.assertIs(heapsort(arr), arr)
        self.assertEqual(arr, expected)

    def test_empty_single_and_pair(self):
        for values in ([], [4], [4, 1], [1, 4]):
            with self.subTest(values=values):
                self.check_sort(values)

    def test_walkthrough(self):
        self.check_sort([4, 10, 3, 5, 1, 8])

    def test_negative_and_repeated_values(self):
        self.check_sort([0, -9, 4, -9, 4, 1, -3, 0])
        self.check_sort([8] * 32)

    def test_left_child_without_right_sibling(self):
        for size in (2, 6, 8, 10, 32, 64):
            with self.subTest(size=size):
                self.check_sort(list(range(size)))

    def test_large_ordered_arrays(self):
        self.check_sort(list(range(2000)))
        self.check_sort(list(range(2000, 0, -1)))

    def test_all_small_arrays(self):
        for size in range(7):
            for values in itertools.product((-1, 0, 1), repeat=size):
                with self.subTest(values=values):
                    self.check_sort(values)

    def test_random_arrays(self):
        rng = random.Random(7)
        for _ in range(100):
            values = [rng.randint(-70, 70) for _ in range(rng.randrange(160))]
            with self.subTest(values=values):
                self.check_sort(values)


if __name__ == "__main__":
    unittest.main()
