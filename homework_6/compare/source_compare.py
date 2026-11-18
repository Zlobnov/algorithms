from functools import wraps
from time import perf_counter


def measure_time(function):
    """Вернуть результат функции и время её работы в секундах."""
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        result = function(*args, **kwargs)
        elapsed = perf_counter() - start
        return result, elapsed

    return wrapper


def mergesort(nums):
    """Рекурсивная сортировка слиянием без изменения исходного списка."""
    if len(nums) < 2:
        return list(nums)

    middle = len(nums) // 2
    left = mergesort(nums[:middle])
    right = mergesort(nums[middle:])
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quicksort(nums):
    """Быстрая сортировка копии списка с последним элементом в роли опорного."""
    result = list(nums)

    def partition(low, high):
        pivot = result[high]
        border = low
        for index in range(low, high):
            if result[index] <= pivot:
                result[border], result[index] = result[index], result[border]
                border += 1
        result[border], result[high] = result[high], result[border]
        return border

    def sort_part(low, high):
        while low < high:
            middle = partition(low, high)
            # Меньшую часть сортируем рекурсивно, большую — в этом же вызове.
            if middle - low < high - middle:
                sort_part(low, middle - 1)
                low = middle + 1
            else:
                sort_part(middle + 1, high)
                high = middle - 1

    sort_part(0, len(result) - 1)
    return result


if __name__ == "__main__":
    numbers = [6, 2, 5, 1, 4, 3]
    for function in (mergesort, quicksort):
        result, seconds = measure_time(function)(numbers)
        print(f"{function.__name__}: {result}, {seconds:.6f} с")
