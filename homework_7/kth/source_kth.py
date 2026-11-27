from homework_7.makeheap.source_makeheap import makeheap, sift_down_min


def _first_k(nums, k):
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError("k должно быть целым числом")
    if not 1 <= k <= len(nums):
        raise ValueError("k должно быть от 1 до длины массива")
    return [nums[index] for index in range(k)]


def kth_largest(nums, k):
    """Найти k-й по величине элемент на собственной минимальной куче."""
    heap = makeheap(_first_k(nums, k))
    for index in range(k, len(nums)):
        value = nums[index]
        if value > heap[0]:
            heap[0] = value
            sift_down_min(heap, 0)
    return heap[0]


def kth_largest_heapq(nums, k):
    """Найти k-й по величине элемент с помощью heapq."""
    import heapq

    heap = _first_k(nums, k)
    heapq.heapify(heap)
    for index in range(k, len(nums)):
        value = nums[index]
        if value > heap[0]:
            heapq.heapreplace(heap, value)
    return heap[0]
