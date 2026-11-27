def sift_down_min(arr, root):
    """Опустить элемент, если он больше меньшего из своих детей."""
    size = len(arr)
    while 2 * root + 1 < size:
        child = 2 * root + 1
        right = child + 1
        if right < size and arr[right] < arr[child]:
            child = right
        if arr[child] < arr[root]:
            arr[root], arr[child] = arr[child], arr[root]
            root = child
        else:
            break


def makeheap_n_log_n(arr):
    """Построить min-heap на месте последовательными вставками."""
    for index in range(1, len(arr)):
        child = index
        while child > 0:
            parent = (child - 1) // 2
            if arr[child] < arr[parent]:
                arr[child], arr[parent] = arr[parent], arr[child]
                child = parent
            else:
                break
    return arr


def makeheap(arr):
    """Построить min-heap на месте обходом от последнего родителя к корню."""
    for root in range(len(arr) // 2 - 1, -1, -1):
        sift_down_min(arr, root)
    return arr
