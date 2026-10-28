import random
import unittest

from binary_tree import Node
from source_balanced_tree import is_balanced


def height(root):
    """Простой рекурсивный эталон высоты для небольших деревьев."""
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))


def recursive_oracle(root):
    if root is None:
        return True
    return (
        abs(height(root.left) - height(root.right)) <= 1
        and recursive_oracle(root.left)
        and recursive_oracle(root.right)
    )


def snapshot(root):
    """Зафиксировать значения и ссылки, не меняя исходное дерево."""
    result = []
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        result.append((node, node.value, node.left, node.right))
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return result


class BalancedTreeTests(unittest.TestCase):
    def test_empty_tree(self):
        self.assertIs(is_balanced(None), True)

    def test_leaf(self):
        self.assertIs(is_balanced(Node(7)), True)

    def test_one_child_is_allowed(self):
        for root in (Node(1, Node(2)), Node(1, None, Node(2))):
            with self.subTest(left=root.left is not None):
                self.assertIs(is_balanced(root), True)

    def test_complete_tree(self):
        root = Node(4, Node(2, Node(1), Node(3)), Node(6, Node(5), Node(7)))
        self.assertIs(is_balanced(root), True)

    def test_balanced_but_not_complete(self):
        root = Node(8, Node(3, Node(1), Node(6, Node(4))), Node(10, None, Node(14)))
        self.assertIs(is_balanced(root), True)

    def test_root_imbalance_on_either_side(self):
        roots = (Node(1, Node(2, Node(3))), Node(1, None, Node(2, None, Node(3))))
        for root in roots:
            with self.subTest(left=root.left is not None):
                self.assertIs(is_balanced(root), False)

    def test_descendant_imbalance_with_equal_root_heights(self):
        left = Node(20, Node(30, Node(40)))
        right = Node(50, Node(60, Node(70)), Node(80))
        root = Node(10, left, right)
        self.assertEqual(height(root.left), height(root.right))
        self.assertIs(is_balanced(root), False)

    def test_imbalance_in_right_descendant(self):
        root = Node(0, Node(1, Node(2)), Node(3, None, Node(4, None, Node(5))))
        self.assertLessEqual(abs(height(root.left) - height(root.right)), 1)
        self.assertIs(is_balanced(root), False)

    def test_negative_duplicate_and_non_bst_values(self):
        root = Node(-5, Node(100, Node(-5)), Node(-100, Node(100), Node(-5)))
        self.assertIs(is_balanced(root), True)

    def test_input_is_unchanged(self):
        roots = (
            Node(3, Node(9), Node(2, Node(2), Node(-1))),
            Node(3, Node(9, Node(2)), None),
        )
        for root in roots:
            before = snapshot(root)
            with self.subTest(balanced=recursive_oracle(root)):
                is_balanced(root)
                self.assertEqual(snapshot(root), before)

    def test_chains_of_5000_nodes_without_recursion(self):
        for direction in ("left", "right"):
            root = Node(0)
            node = root
            for value in range(1, 5_000):
                child = Node(value)
                setattr(node, direction, child)
                node = child
            with self.subTest(direction=direction):
                self.assertIs(is_balanced(root), False)

    def test_large_complete_tree(self):
        nodes = [Node(index) for index in range(8_191)]
        for index in range(len(nodes) // 2):
            nodes[index].left = nodes[2 * index + 1]
            nodes[index].right = nodes[2 * index + 2]
        self.assertIs(is_balanced(nodes[0]), True)

    def test_random_trees_against_independent_oracle(self):
        generator = random.Random(42)
        for case in range(300):
            size = generator.randrange(81)
            root = Node(generator.randrange(-3, 4)) if size else None
            free_slots = [(root, "left"), (root, "right")] if root else []
            for _ in range(1, size):
                index = generator.randrange(len(free_slots))
                parent, side = free_slots.pop(index)
                child = Node(generator.randrange(-3, 4))
                setattr(parent, side, child)
                free_slots.extend([(child, "left"), (child, "right")])
            with self.subTest(case=case, size=size):
                self.assertIs(is_balanced(root), recursive_oracle(root))


if __name__ == "__main__":
    unittest.main()
