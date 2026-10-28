"""Проверки BST, включая глобальные ограничения и глубокие деревья."""

import random
import unittest

from binary_tree import Node
from source_validate_bst import is_valid_bst


def bounds_oracle(node, lower=None, upper=None):
    """Независимый эталон через допустимый интервал каждого узла."""
    if node is None:
        return True
    if lower is not None and node.value <= lower:
        return False
    if upper is not None and node.value >= upper:
        return False
    return (bounds_oracle(node.left, lower, node.value)
            and bounds_oracle(node.right, node.value, upper))


def snapshot(root):
    """Значения и идентичность всех узлов и связей без рекурсии."""
    state = []
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        state.append((id(node), node.value, id(node.left), id(node.right)))
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    return state


def random_shape(values, rng):
    if not values:
        return None
    root = Node(values[0])
    slots = [(root, "left"), (root, "right")]
    for value in values[1:]:
        parent, side = slots.pop(rng.randrange(len(slots)))
        node = Node(value)
        setattr(parent, side, node)
        slots.extend(((node, "left"), (node, "right")))
    return root


def ordered_tree(values):
    """Строит BST рекурсивным разбиением; только для небольших тестов."""
    if not values:
        return None
    middle = len(values) // 2
    return Node(values[middle], ordered_tree(values[:middle]),
                ordered_tree(values[middle + 1:]))


class ValidateBSTTests(unittest.TestCase):
    def assert_validity(self, root, expected):
        original = snapshot(root)
        self.assertIs(is_valid_bst(root), expected)
        self.assertEqual(snapshot(root), original)

    def test_empty_tree(self):
        self.assert_validity(None, True)

    def test_single_node(self):
        for value in (0, -1, 1, 10**1000, -10**1000):
            with self.subTest(value=value):
                self.assert_validity(Node(value), True)

    def test_valid_balanced_tree(self):
        root = Node(8, Node(3, Node(1), Node(6, Node(4), Node(7))),
                    Node(10, None, Node(14, Node(13))))
        self.assert_validity(root, True)

    def test_valid_negative_values_and_zero(self):
        root = Node(-5, Node(-10, Node(-20), Node(-6)),
                    Node(0, Node(-1), Node(5)))
        self.assert_validity(root, True)

    def test_direct_child_violations(self):
        for root in (Node(5, Node(6)), Node(5, None, Node(4)),
                     Node(5, Node(7), Node(3))):
            with self.subTest(tree=snapshot(root)):
                self.assert_validity(root, False)

    def test_duplicate_direct_children(self):
        for root in (Node(5, Node(5)), Node(5, None, Node(5)),
                     Node(5, Node(5), Node(5))):
            with self.subTest(tree=snapshot(root)):
                self.assert_validity(root, False)

    def test_global_violation_in_right_subtree(self):
        root = Node(10, Node(5), Node(15, Node(6), Node(20)))
        self.assert_validity(root, False)

    def test_global_violation_in_left_subtree(self):
        root = Node(10, Node(5, Node(1), Node(12)), Node(15))
        self.assert_validity(root, False)

    def test_violation_of_distant_ancestor_bound(self):
        root = Node(20, Node(10, None, Node(15, None, Node(25))), Node(30))
        self.assert_validity(root, False)

    def test_nonlocal_duplicate(self):
        for root in (Node(10, Node(5, None, Node(10)), Node(15)),
                     Node(10, Node(5), Node(15, Node(10)))):
            with self.subTest(tree=snapshot(root)):
                self.assert_validity(root, False)

    def test_arbitrarily_large_signed_integers(self):
        huge = 10**1000
        root = Node(0, Node(-huge, Node(-huge * 2), Node(-1)),
                    Node(huge, Node(1), Node(huge * 2)))
        self.assert_validity(root, True)
        root.right.left.value = -huge * 3
        self.assert_validity(root, False)

    def test_deep_right_chain(self):
        root = Node(0)
        tail = root
        for value in range(1, 6000):
            tail.right = Node(value)
            tail = tail.right
        self.assert_validity(root, True)
        tail.value = -1
        self.assert_validity(root, False)

    def test_deep_left_chain(self):
        root = Node(6000)
        tail = root
        for value in range(5999, 0, -1):
            tail.left = Node(value)
            tail = tail.left
        self.assert_validity(root, True)
        tail.value = 6001
        self.assert_validity(root, False)

    def test_repeated_calls_do_not_share_state(self):
        valid = Node(2, Node(1), Node(3))
        invalid = Node(2, Node(3), Node(1))
        for _ in range(3):
            self.assert_validity(valid, True)
            self.assert_validity(invalid, False)
            self.assert_validity(None, True)
            self.assert_validity(Node(-100), True)

    def test_random_arbitrary_trees_against_bounds_oracle(self):
        rng = random.Random(2659700)
        for case in range(1200):
            values = [rng.randrange(-20, 21) for _ in range(rng.randrange(31))]
            root = random_shape(values, rng)
            with self.subTest(case=case, values=values):
                self.assert_validity(root, bounds_oracle(root))

    def test_random_valid_trees_and_changed_values_against_oracle(self):
        rng = random.Random(2699620)
        for case in range(250):
            values = sorted(rng.sample(range(-500, 501), rng.randrange(1, 40)))
            root = ordered_tree(values)
            self.assert_validity(root, True)
            nodes, pending = [], [root]
            while pending:
                node = pending.pop()
                nodes.append(node)
                if node.left is not None:
                    pending.append(node.left)
                if node.right is not None:
                    pending.append(node.right)
            rng.choice(nodes).value = rng.randrange(-1000, 1001)
            with self.subTest(case=case):
                self.assert_validity(root, bounds_oracle(root))


if __name__ == "__main__":
    unittest.main()
