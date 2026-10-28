def is_balanced(root):
    """Проверить разницу высот поддеревьев у каждого узла без рекурсии."""
    if root is None:
        return True

    # Кадр: [узел, этап обхода, высота слева, высота справа].
    stack = [[root, 0, 0, 0]]
    while stack:
        node, stage, left_height, right_height = stack[-1]

        if stage == 0:
            stack[-1][1] = 1
            if node.left is not None:
                stack.append([node.left, 0, 0, 0])
        elif stage == 1:
            stack[-1][1] = 2
            if node.right is not None:
                stack.append([node.right, 0, 0, 0])
        else:
            if abs(left_height - right_height) > 1:
                return False

            height = 1 + max(left_height, right_height)
            stack.pop()
            if stack:
                # Этап родителя показывает, из какого ребёнка вернулись.
                if stack[-1][1] == 1:
                    stack[-1][2] = height
                else:
                    stack[-1][3] = height

    return True
