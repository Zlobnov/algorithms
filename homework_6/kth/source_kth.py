def _partition(values, left, right):
    pivot = values[(left + right) // 2]
    less = left
    current = left
    greater = right

    while current <= greater:
        if values[current] < pivot:
            values[less], values[current] = values[current], values[less]
            less += 1
            current += 1
        elif values[current] > pivot:
            values[current], values[greater] = values[greater], values[current]
            greater -= 1
        else:
            current += 1

    return less, greater


def kth_largest(nums, k):
    """Найти k-й по величине элемент, считая повторы отдельно."""
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("k должно быть целым числом")
    if not 1 <= k <= len(nums):
        raise ValueError("k должно быть от 1 до длины массива")

    values = list(nums)
    target = len(values) - k
    left = 0
    right = len(values) - 1

    while left <= right:
        less, greater = _partition(values, left, right)
        if target < less:
            right = less - 1
        elif target > greater:
            left = greater + 1
        else:
            return values[target]


if __name__ == "__main__":
    print(kth_largest([3, 2, 1, 5, 6, 4], 2))
    print(kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))
