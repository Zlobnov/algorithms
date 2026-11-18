import random
import unittest

from homework_6.iterative.source_iterative import (
    mergesort_iterative,
    quicksort_iterative,
)


class IterativeSortTests(unittest.TestCase):
    algorithms = (mergesort_iterative, quicksort_iterative)

    def check_sorts(self, nums):
        original = nums.copy()
        expected = sorted(nums)
        for algorithm in self.algorithms:
            with self.subTest(algorithm=algorithm.__name__, nums=nums[:20]):
                result = algorithm(nums)
                self.assertEqual(result, expected)
                self.assertEqual(nums, original)
                self.assertIsNot(result, nums)

    def test_empty(self):
        self.check_sorts([])

    def test_single_element(self):
        self.check_sorts([5])

    def test_two_elements(self):
        for nums in ([1, 2], [2, 1], [2, 2]):
            self.check_sorts(nums)

    def test_walkthrough(self):
        self.check_sorts([7, 2, 5, 1, 8, 3, 6, 4])

    def test_odd_length(self):
        self.check_sorts([9, 2, 7, 1, 8, 3, 5])

    def test_negative_values_and_duplicates(self):
        self.check_sorts([0, -5, 4, -5, 0, 2, -1, 4])

    def test_strings(self):
        self.check_sorts(["pear", "apple", "pear", "banana"])

    def test_sorted_long_array(self):
        self.check_sorts(list(range(1200)))

    def test_reversed_long_array(self):
        self.check_sorts(list(range(1199, -1, -1)))

    def test_equal_long_array(self):
        self.check_sorts([7] * 1200)

    def test_lengths_around_powers_of_two(self):
        generator = random.Random(17)
        for size in (3, 4, 5, 7, 8, 9, 15, 16, 17, 31, 32, 33, 63, 64, 65):
            self.check_sorts([generator.randrange(-50, 51) for _ in range(size)])

    def test_random_arrays(self):
        generator = random.Random(42)
        for _ in range(200):
            size = generator.randrange(100)
            self.check_sorts([generator.randrange(-20, 21) for _ in range(size)])

    def test_results_are_independent(self):
        for algorithm in self.algorithms:
            with self.subTest(algorithm=algorithm.__name__):
                nums = [3, 1, 2]
                first = algorithm(nums)
                second = algorithm(nums)
                first.append(100)
                self.assertEqual(second, [1, 2, 3])
                self.assertEqual(nums, [3, 1, 2])

    def test_mergesort_is_stable(self):
        class Item:
            def __init__(self, key, label):
                self.key = key
                self.label = label

            def __le__(self, other):
                return self.key <= other.key

        nums = [Item(2, "a"), Item(1, "b"), Item(2, "c"), Item(1, "d")]
        result = mergesort_iterative(nums)
        self.assertEqual([item.label for item in result], ["b", "d", "a", "c"])


if __name__ == "__main__":
    unittest.main()
