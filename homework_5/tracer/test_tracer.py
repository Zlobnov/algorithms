import io
import runpy
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from homework_5.tracer.source_tracer import fibonacci, tracer


FIBONACCI_TRACE = """-> fibonacci(3)
  -> fibonacci(2)
    -> fibonacci(1)
    <- fibonacci = 1
    -> fibonacci(0)
    <- fibonacci = 0
  <- fibonacci = 1
  -> fibonacci(1)
  <- fibonacci = 1
<- fibonacci = 2
"""


class TracerTests(unittest.TestCase):
    def capture(self, function, *args, **kwargs):
        output = io.StringIO()
        with redirect_stdout(output):
            result = function(*args, **kwargs)
        return result, output.getvalue()

    def test_branching_recursion(self):
        result, output = self.capture(fibonacci, 3)
        self.assertEqual(result, 2)
        self.assertEqual(output, FIBONACCI_TRACE)

    def test_base_cases(self):
        for n in (0, 1):
            with self.subTest(n=n):
                result, output = self.capture(fibonacci, n)
                self.assertEqual(result, n)
                self.assertEqual(output, f"-> fibonacci({n})\n<- fibonacci = {n}\n")

    def test_sequential_calls_restart_at_zero_depth(self):
        for n in (4, 2, 3):
            with self.subTest(n=n):
                result, output = self.capture(fibonacci, n)
                self.assertEqual(result, {2: 1, 3: 2, 4: 3}[n])
                self.assertTrue(output.startswith(f"-> fibonacci({n})\n"))
                self.assertTrue(output.endswith(f"<- fibonacci = {result}\n"))

    def test_linear_recursion(self):
        @tracer
        def factorial(n):
            return 1 if n == 0 else n * factorial(n - 1)

        result, output = self.capture(factorial, 4)
        self.assertEqual(result, 24)
        lines = output.splitlines()
        self.assertEqual(len(lines), 10)
        for depth, n in enumerate(range(4, -1, -1)):
            self.assertEqual(lines[depth], "  " * depth + f"-> factorial({n})")
        self.assertEqual(lines[5], "        <- factorial = 1")
        self.assertEqual(lines[-1], "<- factorial = 24")

    def test_positional_keyword_and_keyword_only_arguments(self):
        @tracer
        def calculate(first, *others, scale=1, **options):
            return (first + sum(others)) * scale + options.get("offset", 0)

        result, output = self.capture(calculate, 2, 3, 4, scale=2, offset=1)
        self.assertEqual(result, 19)
        self.assertEqual(
            output,
            "-> calculate(2, 3, 4, scale=2, offset=1)\n<- calculate = 19\n",
        )

    def test_no_arguments_and_none_result(self):
        @tracer
        def empty():
            return None

        result, output = self.capture(empty)
        self.assertIsNone(result)
        self.assertEqual(output, "-> empty()\n<- empty = None\n")

    def test_strings_use_repr(self):
        @tracer
        def identity(value):
            return value

        result, output = self.capture(identity, "a\nb")
        self.assertEqual(result, "a\nb")
        self.assertEqual(output, "-> identity('a\\nb')\n<- identity = 'a\\nb'\n")

    def test_result_identity_is_preserved(self):
        value = [1, 2, 3]

        @tracer
        def identity(item):
            return item

        result, _ = self.capture(identity, value)
        self.assertIs(result, value)
        self.assertEqual(value, [1, 2, 3])

    def test_metadata_is_preserved(self):
        def original(value):
            """Описание исходной функции."""
            return value

        wrapped = tracer(original)
        self.assertEqual(wrapped.__name__, original.__name__)
        self.assertEqual(wrapped.__doc__, original.__doc__)
        self.assertIs(wrapped.__wrapped__, original)

    def test_exception_propagates_and_depth_recovers(self):
        @tracer
        def descend(n, fail=False):
            if n:
                return descend(n - 1, fail=fail)
            if fail:
                raise ValueError("ошибка в базовом случае")
            return 7

        output = io.StringIO()
        with redirect_stdout(output):
            with self.assertRaisesRegex(ValueError, "ошибка в базовом случае"):
                descend(2, fail=True)
        self.assertEqual(
            output.getvalue(),
            "-> descend(2, fail=True)\n"
            "  -> descend(1, fail=True)\n"
            "    -> descend(0, fail=True)\n",
        )
        result, output = self.capture(descend, 1)
        self.assertEqual(result, 7)
        self.assertEqual(
            output,
            "-> descend(1)\n"
            "  -> descend(0, fail=False)\n"
            "  <- descend = 7\n"
            "<- descend = 7\n",
        )

    def test_different_decorators_have_independent_depth(self):
        @tracer
        def first(n):
            if n:
                return first(n - 1)
            raise RuntimeError("ошибка")

        @tracer
        def second(value):
            return value * 2

        with redirect_stdout(io.StringIO()):
            with self.assertRaises(RuntimeError):
                first(3)
        result, output = self.capture(second, 5)
        self.assertEqual(result, 10)
        self.assertEqual(output, "-> second(5)\n<- second = 10\n")

    def test_negative_fibonacci_argument(self):
        with redirect_stdout(io.StringIO()):
            with self.assertRaises(ValueError):
                fibonacci(-1)
        result, output = self.capture(fibonacci, 0)
        self.assertEqual(result, 0)
        self.assertEqual(output, "-> fibonacci(0)\n<- fibonacci = 0\n")

    def test_demo(self):
        output = io.StringIO()
        with redirect_stdout(output):
            runpy.run_path(
                str(Path(__file__).with_name("source_tracer.py")),
                run_name="__main__",
            )
        self.assertEqual(output.getvalue(), FIBONACCI_TRACE)


if __name__ == "__main__":
    unittest.main()
