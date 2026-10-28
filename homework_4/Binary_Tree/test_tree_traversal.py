import itertools
import random
import unittest

from binary_tree import (
    BinarySearchTree,
    Node,
    inorder,
    postorder,
    preorder,
    reverse_inorder,
    reverse_postorder,
    reverse_preorder,
)


TRAVERSALS = (
    (preorder, "NLR"),
    (inorder, "LNR"),
    (postorder, "LRN"),
    (reverse_preorder, "NRL"),
    (reverse_inorder, "RNL"),
    (reverse_postorder, "RLN"),
)


def recursive_traversal(node, order):
    """Независимый эталон для небольших деревьев."""
    if node is None:
        return []
    result = []
    for action in order:
        if action == "N":
            result.append(node.value)
        else:
            child = node.left if action == "L" else node.right
            result.extend(recursive_traversal(child, order))
    return result


def make_tree(values):
    tree = BinarySearchTree()
    for value in values:
        tree.insert(value)
    return tree


def structure(root):
    """Сохранить значения, личности узлов и связи без рекурсии."""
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


class TreeTraversalTests(unittest.TestCase):
    def assert_all_traversals(self, root):
        before = structure(root)
        for traversal, order in TRAVERSALS:
            with self.subTest(traversal=traversal.__name__):
                self.assertEqual(traversal(root), recursive_traversal(root, order))
                self.assertEqual(structure(root), before)

    def test_node_initializes_children(self):
        left, right = Node(1), Node(3)
        root = Node(2, left, right)
        self.assertEqual(root.value, 2)
        self.assertIs(root.left, left)
        self.assertIs(root.right, right)
        self.assertIsNone(left.left)
        self.assertIsNone(left.right)

    def test_empty_tree(self):
        tree = BinarySearchTree()
        self.assertIsNone(tree.root)
        self.assert_all_traversals(tree.root)

    def test_single_node(self):
        tree = BinarySearchTree()
        node = tree.insert(5)
        self.assertIs(tree.root, node)
        for traversal, _ in TRAVERSALS:
            self.assertEqual(traversal(tree.root), [5])

    def test_insertion_paths(self):
        tree = make_tree([8, 3, 10, 1, 6, 14, 4, 7])
        inserted = tree.insert(13)
        self.assertEqual(tree.root.left.value, 3)
        self.assertEqual(tree.root.left.left.value, 1)
        self.assertEqual(tree.root.left.right.left.value, 4)
        self.assertEqual(tree.root.left.right.right.value, 7)
        self.assertEqual(tree.root.right.value, 10)
        self.assertEqual(tree.root.right.right.value, 14)
        self.assertIs(tree.root.right.right.left, inserted)
        self.assertEqual(inserted.value, 13)
        self.assertIsNone(inserted.left)
        self.assertIsNone(inserted.right)

    def test_duplicate_insertion_returns_existing_node(self):
        tree = BinarySearchTree()
        nodes = {value: tree.insert(value) for value in [8, 3, 10, 6]}
        before = structure(tree.root)
        for value in [8, 3, 10, 6, 6, 8]:
            self.assertIs(tree.insert(value), nodes[value])
            self.assertEqual(structure(tree.root), before)
        self.assertEqual(inorder(tree.root), [3, 6, 8, 10])

    def test_negative_values_and_zero(self):
        values = [0, -4, 8, -6, -1, 3, -4]
        tree = make_tree(values)
        self.assertEqual(inorder(tree.root), [-6, -4, -1, 0, 3, 8])
        self.assert_all_traversals(tree.root)

    def test_all_six_example_orders(self):
        root = make_tree([8, 3, 10, 1, 6, 14, 4, 7, 13]).root
        expected = {
            preorder: [8, 3, 1, 6, 4, 7, 10, 14, 13],
            inorder: [1, 3, 4, 6, 7, 8, 10, 13, 14],
            postorder: [1, 4, 7, 6, 3, 13, 14, 10, 8],
            reverse_preorder: [8, 10, 14, 13, 3, 6, 7, 4, 1],
            reverse_inorder: [14, 13, 10, 8, 7, 6, 4, 3, 1],
            reverse_postorder: [13, 14, 10, 7, 4, 6, 1, 3, 8],
        }
        before = structure(root)
        for traversal, values in expected.items():
            with self.subTest(traversal=traversal.__name__):
                self.assertEqual(traversal(root), values)
                self.assertEqual(structure(root), before)

    def test_reverse_order_swaps_children_not_output(self):
        root = Node(2, Node(1), Node(3))
        self.assertEqual(reverse_preorder(root), [2, 3, 1])
        self.assertNotEqual(reverse_preorder(root), preorder(root)[::-1])

    def test_traversals_do_not_require_search_tree_order(self):
        root = Node(4, Node(8, right=Node(8)), Node(1, Node(9)))
        self.assert_all_traversals(root)

    def test_sorted_insertions(self):
        for values in (list(range(100)), list(range(99, -1, -1))):
            with self.subTest(first=values[0]):
                tree = make_tree(values)
                self.assertEqual(inorder(tree.root), list(range(100)))
                self.assert_all_traversals(tree.root)

    def test_deep_right_chain(self):
        tree = BinarySearchTree()
        tree.root = Node(0)
        current = tree.root
        for value in range(1, 6001):
            current.right = Node(value)
            current = current.right
        self.assertIs(tree.insert(6001), current.right)
        before = structure(tree.root)
        ascending = list(range(6002))
        for traversal in (preorder, inorder, reverse_preorder):
            self.assertEqual(traversal(tree.root), ascending)
        for traversal in (postorder, reverse_inorder, reverse_postorder):
            self.assertEqual(traversal(tree.root), ascending[::-1])
        self.assertEqual(structure(tree.root), before)

    def test_deep_left_chain(self):
        tree = BinarySearchTree()
        tree.root = Node(6000)
        current = tree.root
        for value in range(5999, -1, -1):
            current.left = Node(value)
            current = current.left
        self.assertIs(tree.insert(-1), current.left)
        before = structure(tree.root)
        ascending = list(range(-1, 6001))
        for traversal in (preorder, reverse_preorder, reverse_inorder):
            self.assertEqual(traversal(tree.root), ascending[::-1])
        for traversal in (inorder, postorder, reverse_postorder):
            self.assertEqual(traversal(tree.root), ascending)
        self.assertEqual(structure(tree.root), before)

    def test_all_small_insertion_permutations(self):
        for values in itertools.permutations(range(6)):
            with self.subTest(values=values):
                root = make_tree(values).root
                self.assertEqual(inorder(root), list(range(6)))
                self.assert_all_traversals(root)

    def test_random_trees_against_recursive_oracle(self):
        randomizer = random.Random(42)
        for _ in range(200):
            values = [
                randomizer.randrange(-30, 31)
                for _ in range(randomizer.randrange(51))
            ]
            with self.subTest(values=values):
                root = make_tree(values).root
                self.assertEqual(inorder(root), sorted(set(values)))
                self.assert_all_traversals(root)


if __name__ == "__main__":
    unittest.main()
