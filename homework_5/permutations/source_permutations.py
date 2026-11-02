from homework_5.tracer.source_tracer import tracer


def permutations(nums):
    """Вернуть перестановки элементов по позициям и вывести стек вызовов."""
    result = []

    @tracer
    def backtrack(path, remaining):
        if not remaining:
            result.append(path)
            return

        for index, value in enumerate(remaining):
            backtrack(
                path + [value],
                remaining[:index] + remaining[index + 1:],
            )

    backtrack([], list(nums))
    return result


if __name__ == "__main__":
    print("Перестановки:", permutations([1, 2, 3]))
