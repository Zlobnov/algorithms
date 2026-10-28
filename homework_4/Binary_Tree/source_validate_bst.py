def is_valid_bst(root):
    """Проверить строгий порядок BST, не изменяя исходное дерево."""
    stack = []
    current = root
    previous = None
    has_previous = False

    while current is not None or stack:
        while current is not None:
            stack.append(current)
            current = current.left

        current = stack.pop()
        if has_previous and not previous < current.value:
            return False

        previous = current.value
        has_previous = True
        current = current.right

    return True
