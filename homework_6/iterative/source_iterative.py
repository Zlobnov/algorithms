def mergesort_iterative(nums):
    """Вернуть отсортированную копию массива слиянием снизу вверх."""
    values = list(nums)
    size = len(values)
    buffer = [None] * size
    width = 1

    while width < size:
        for left in range(0, size, 2 * width):
            middle = min(left + width, size)
            right = min(left + 2 * width, size)
            first, second, position = left, middle, left

            while first < middle and second < right:
                if values[first] <= values[second]:
                    buffer[position] = values[first]
                    first += 1
                else:
                    buffer[position] = values[second]
                    second += 1
                position += 1

            while first < middle:
                buffer[position] = values[first]
                first += 1
                position += 1
            while second < right:
                buffer[position] = values[second]
                second += 1
                position += 1

        values, buffer = buffer, values
        width *= 2

    return values


def quicksort_iterative(nums):
    """Вернуть отсортированную копию массива, используя стек границ."""
    values = list(nums)
    stack = [(0, len(values) - 1)]

    while stack:
        left, right = stack.pop()
        while left < right:
            pivot = values[right]
            boundary = left
            for index in range(left, right):
                if values[index] <= pivot:
                    values[boundary], values[index] = values[index], values[boundary]
                    boundary += 1
            values[boundary], values[right] = values[right], values[boundary]

            # Меньшую часть обрабатываю сразу, большую откладываю в стек.
            if boundary - left < right - boundary:
                if boundary + 1 < right:
                    stack.append((boundary + 1, right))
                right = boundary - 1
            else:
                if left < boundary - 1:
                    stack.append((left, boundary - 1))
                left = boundary + 1

    return values


if __name__ == "__main__":
    nums = [7, 2, 5, 1, 8, 3, 6, 4]
    print("Исходный массив:", nums)
    print("Mergesort:", mergesort_iterative(nums))
    print("Quicksort:", quicksort_iterative(nums))
