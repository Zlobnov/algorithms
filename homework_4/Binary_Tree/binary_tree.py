class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        """Добавить значение; при повторе вернуть существующий узел."""
        if self.root is None:
            self.root = Node(value)
            return self.root

        current = self.root
        while True:
            if value == current.value:
                return current
            if value < current.value:
                if current.left is None:
                    current.left = Node(value)
                    return current.left
                current = current.left
            else:
                if current.right is None:
                    current.right = Node(value)
                    return current.right
                current = current.right


def _traverse(root, order, reverse=False):
    result = []
    if root is None:
        return result

    stack = [(root, False)]
    while stack:
        node, visit = stack.pop()
        if visit:
            result.append(node.value)
            continue

        first, second = node.left, node.right
        if reverse:
            first, second = second, first

        # Стек выполняет добавленные действия в обратном порядке.
        if order == "preorder":
            result.append(node.value)
        elif order == "postorder":
            stack.append((node, True))

        if second is not None:
            stack.append((second, False))
        if order == "inorder":
            stack.append((node, True))
        if first is not None:
            stack.append((first, False))

    return result


def preorder(root):
    """Корень, левое поддерево, правое поддерево."""
    return _traverse(root, "preorder")


def inorder(root):
    """Левое поддерево, корень, правое поддерево."""
    return _traverse(root, "inorder")


def postorder(root):
    """Левое поддерево, правое поддерево, корень."""
    return _traverse(root, "postorder")


def reverse_preorder(root):
    """Корень, правое поддерево, левое поддерево."""
    return _traverse(root, "preorder", reverse=True)


def reverse_inorder(root):
    """Правое поддерево, корень, левое поддерево."""
    return _traverse(root, "inorder", reverse=True)


def reverse_postorder(root):
    """Правое поддерево, левое поддерево, корень."""
    return _traverse(root, "postorder", reverse=True)
