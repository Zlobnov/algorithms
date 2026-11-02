import io
import itertools
import math
import random
import unittest
from contextlib import redirect_stdout

from homework_5.permutations.source_permutations import permutations


class PermutationsTests(unittest.TestCase):
    def solve(self, nums):
        output = io.StringIO()
        with redirect_stdout(output):
            result = permutations(nums)
        return result, output.getvalue()

    def test_three_elements(self):
        result, _ = self.solve([1, 2, 3])
        self.assertEqual(result, [
            [1, 2, 3], [1, 3, 2], [2, 1, 3],
            [2, 3, 1], [3, 1, 2], [3, 2, 1],
        ])

    def test_two_elements(self):
        self.assertEqual(self.solve([0, 1])[0], [[0, 1], [1, 0]])

    def test_one_element(self):
        self.assertEqual(self.solve([1])[0], [[1]])

    def test_empty_input(self):
        self.assertEqual(self.solve([])[0], [[]])

    def test_negative_and_zero(self):
        nums = [-2, 0, 5]
        self.assertEqual(
            self.solve(nums)[0],
            [list(item) for item in itertools.permutations(nums)],
        )

    def test_equal_values_keep_position_multiplicity(self):
        self.assertEqual(self.solve([1, 1, 2])[0], [
            [1, 1, 2], [1, 2, 1], [1, 1, 2],
            [1, 2, 1], [2, 1, 1], [2, 1, 1],
        ])

    def test_all_values_equal(self):
        self.assertEqual(self.solve([7, 7, 7])[0], [[7, 7, 7]] * 6)

    def test_input_is_unchanged_and_result_lists_are_independent(self):
        nums = [3, 1, 2]
        result, _ = self.solve(nums)
        self.assertEqual(nums, [3, 1, 2])
        self.assertEqual(len({id(item) for item in result}), 6)
        result[0][0] = 100
        result[0].append(200)
        self.assertEqual(nums, [3, 1, 2])
        self.assertEqual(result[1], [3, 2, 1])

    def test_strings(self):
        self.assertEqual(self.solve(["a", "b"])[0], [["a", "b"], ["b", "a"]])

    def test_results_and_depth_do_not_leak_between_calls(self):
        first, first_trace = self.solve([0, 1])
        second, second_trace = self.solve([0, 1])
        self.assertEqual(first, second)
        self.assertIsNot(first, second)
        self.assertEqual(first_trace, second_trace)
        self.assertTrue(second_trace.startswith("-> backtrack([], [0, 1])\n"))

    def test_trace_for_two_elements(self):
        _, trace = self.solve([0, 1])
        self.assertEqual(trace, (
            "-> backtrack([], [0, 1])\n"
            "  -> backtrack([0], [1])\n"
            "    -> backtrack([0, 1], [])\n"
            "    <- backtrack = None\n"
            "  <- backtrack = None\n"
            "  -> backtrack([1], [0])\n"
            "    -> backtrack([1, 0], [])\n"
            "    <- backtrack = None\n"
            "  <- backtrack = None\n"
            "<- backtrack = None\n"
        ))

    def test_trace_matches_recursive_tree(self):
        _, trace = self.solve([1, 2, 3])
        stack = []
        calls = 0
        for line in trace.splitlines():
            depth = (len(line) - len(line.lstrip())) // 2
            if line.lstrip().startswith("->"):
                self.assertEqual(depth, len(stack))
                stack.append(depth)
                calls += 1
            else:
                self.assertTrue(stack)
                self.assertEqual(depth, stack.pop())
        self.assertEqual(stack, [])
        self.assertEqual(calls, 16)

    def test_six_distinct_elements(self):
        result, _ = self.solve(list(range(6)))
        self.assertEqual(len(result), math.factorial(6))
        self.assertEqual(len({tuple(item) for item in result}), math.factorial(6))
        self.assertTrue(all(sorted(item) == list(range(6)) for item in result))

    def test_random_inputs_against_itertools(self):
        generator = random.Random(42)
        for case in range(60):
            nums = [generator.randrange(-3, 4) for _ in range(generator.randrange(7))]
            with self.subTest(case=case, nums=nums):
                result, _ = self.solve(nums)
                self.assertEqual(
                    result,
                    [list(item) for item in itertools.permutations(nums)],
                )


if __name__ == "__main__":
    unittest.main()
