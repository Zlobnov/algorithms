class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVL:
    def __init__(self):
        self.root = None

    @staticmethod
    def _height(node):
        return node.height if node is not None else 0

    def _update_height(self, node):
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _balance(self, node):
        return self._height(node.left) - self._height(node.right)

    def _rotate_right(self, node):
        new_root = node.left
        node.left = new_root.right
        new_root.right = node
        self._update_height(node)
        self._update_height(new_root)
        return new_root

    def _rotate_left(self, node):
        new_root = node.right
        node.right = new_root.left
        new_root.left = node
        self._update_height(node)
        self._update_height(new_root)
        return new_root

    def _rebalance(self, node):
        self._update_height(node)
        balance = self._balance(node)
        if balance > 1:
            if self._balance(node.left) < 0:
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        if balance < -1:
            if self._balance(node.right) > 0:
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        return node

    def insert(self, key):
        """Добавить ключ. Повторная вставка не меняет множество ключей."""
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node
        return self._rebalance(node)

    def delete(self, key):
        """Удалить ключ, если он присутствует в дереве."""
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.key = successor.key
            node.right = self._delete(node.right, successor.key)
        return self._rebalance(node)

    def search(self, key):
        """Вернуть узел с ключом или None, если ключ не найден."""
        node = self.root
        while node is not None:
            if key < node.key:
                node = node.left
            elif key > node.key:
                node = node.right
            else:
                return node
        return None

    def inorder(self):
        """Вернуть ключи в возрастающем порядке."""
        result = []

        def visit(node):
            if node is not None:
                visit(node.left)
                result.append(node.key)
                visit(node.right)

        visit(self.root)
        return result

    def visualize(self):
        """Показать структуру дерева: L — левый, R — правый ребёнок."""
        if self.root is None:
            return "(empty)"
        lines = []

        def visit(node, depth, label):
            lines.append("  " * depth + label + str(node.key))
            if node.left is not None:
                visit(node.left, depth + 1, "L: ")
            if node.right is not None:
                visit(node.right, depth + 1, "R: ")

        visit(self.root, 0, "")
        return "\n".join(lines)


if __name__ == "__main__":
    tree = AVL()
    for key in [30, 10, 20, 40, 50, 25]:
        tree.insert(key)
        print(f"insert({key})\n{tree.visualize()}\n")
    for key in [10, 20, 25]:
        tree.delete(key)
        print(f"delete({key})\n{tree.visualize()}\n")
    for key in [30, 25]:
        node = tree.search(key)
        print(f"search({key}) -> {node.key if node is not None else None}")
