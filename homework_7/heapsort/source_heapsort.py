def _sift_down_max(arr, root, stop):
    """Восстановить max-heap под root. Граница stop в кучу не входит."""
    while 2 * root + 1 < stop:
        child = 2 * root + 1
        right = child + 1
        if right < stop and arr[child] < arr[right]:
            child = right
        if arr[root] < arr[child]:
            arr[root], arr[child] = arr[child], arr[root]
            root = child
        else:
            break


def heapsort(arr):
    """Отсортировать список по возрастанию на месте и вернуть его."""
    size = len(arr)
    for root in range(size // 2 - 1, -1, -1):
        _sift_down_max(arr, root, size)

    for last in range(size - 1, 0, -1):
        arr[0], arr[last] = arr[last], arr[0]
        _sift_down_max(arr, 0, last)
    return arr
