import random
import unittest

from homework_5.AVL.source_avl import AVL


class AVLTests(unittest.TestCase):
    def make_tree(self, keys):
        tree = AVL()
        expected = set()
        for key in keys:
            tree.insert(key)
            expected.add(key)
            self.assert_tree(tree, expected)
        return tree

    def assert_tree(self, tree, expected):
        seen = set()

        def check(node, lower=None, upper=None):
            if node is None:
                return 0
            self.assertNotIn(id(node), seen)
            seen.add(id(node))
            if lower is not None:
                self.assertGreater(node.key, lower)
            if upper is not None:
                self.assertLess(node.key, upper)
            left_height = check(node.left, lower, node.key)
            right_height = check(node.right, node.key, upper)
            self.assertLessEqual(abs(left_height - right_height), 1)
            actual_height = 1 + max(left_height, right_height)
            self.assertEqual(node.height, actual_height)
            return actual_height

        check(tree.root)
        self.assertEqual(tree.inorder(), sorted(expected))
        self.assertEqual(len(seen), len(expected))

    def test_empty_tree(self):
        tree = AVL()
        self.assertIsNone(tree.root)
        self.assertIsNone(tree.search(1))
        tree.delete(1)
        self.assert_tree(tree, set())
        self.assertEqual(tree.visualize(), "(empty)")

    def test_single_node(self):
        tree = self.make_tree([7])
        self.assertIs(tree.search(7), tree.root)
        self.assertEqual(tree.root.height, 1)
        tree.delete(7)
        self.assertIsNone(tree.root)
        self.assert_tree(tree, set())

    def test_duplicate_insert(self):
        tree = self.make_tree([4, 2, 6, 4, 2, 6])
        self.assert_tree(tree, {2, 4, 6})

    def test_insert_ll_rotation(self):
        tree = self.make_tree([30, 20, 10])
        self.assertEqual(tree.root.key, 20)

    def test_insert_rr_rotation(self):
        tree = self.make_tree([10, 20, 30])
        self.assertEqual(tree.root.key, 20)

    def test_insert_lr_rotation(self):
        tree = self.make_tree([30, 10, 20])
        self.assertEqual(tree.root.key, 20)

    def test_insert_rl_rotation(self):
        tree = self.make_tree([10, 30, 20])
        self.assertEqual(tree.root.key, 20)

    def test_ascending_insert(self):
        tree = self.make_tree(range(250))
        self.assert_tree(tree, set(range(250)))

    def test_descending_insert(self):
        tree = self.make_tree(range(249, -1, -1))
        self.assert_tree(tree, set(range(250)))

    def test_negative_and_zero_keys(self):
        tree = self.make_tree([0, -10, -5, 10, 5])
        for key in [0, -10, -5, 10, 5]:
            self.assertEqual(tree.search(key).key, key)
        self.assertIsNone(tree.search(-11))
        self.assertIsNone(tree.search(6))
        self.assertIsNone(tree.search(11))

    def test_string_keys(self):
        tree = self.make_tree(["pear", "apple", "orange", "banana"])
        tree.delete("orange")
        self.assert_tree(tree, {"pear", "apple", "banana"})

    def test_search_does_not_change_tree(self):
        tree = self.make_tree([30, 10, 20, 40, 50, 25])
        before = tree.visualize()
        for key in [30, 10, 20, 40, 50, 25]:
            self.assertEqual(tree.search(key).key, key)
        self.assertIsNone(tree.search(100))
        self.assertEqual(tree.visualize(), before)
        self.assert_tree(tree, {30, 10, 20, 40, 50, 25})

    def test_delete_missing_key(self):
        tree = self.make_tree([4, 2, 6])
        before = tree.visualize()
        for key in [0, 3, 5, 10]:
            tree.delete(key)
            self.assert_tree(tree, {4, 2, 6})
        self.assertEqual(tree.visualize(), before)

    def test_delete_leaf(self):
        tree = self.make_tree([4, 2, 6])
        tree.delete(2)
        self.assert_tree(tree, {4, 6})

    def test_delete_node_with_one_child(self):
        tree = self.make_tree([4, 2, 6, 5])
        tree.delete(6)
        self.assert_tree(tree, {4, 2, 5})
        self.assertEqual(tree.root.right.key, 5)

    def test_delete_root_with_one_child(self):
        for keys in ([4, 2], [4, 6]):
            with self.subTest(keys=keys):
                tree = self.make_tree(keys)
                tree.delete(4)
                self.assertEqual(tree.root.key, keys[1])
                self.assert_tree(tree, {keys[1]})

    def test_delete_root_with_two_children(self):
        tree = self.make_tree([4, 2, 6, 5, 7])
        tree.delete(4)
        self.assertEqual(tree.root.key, 5)
        self.assert_tree(tree, {2, 5, 6, 7})

    def test_delete_node_with_two_children(self):
        tree = self.make_tree([8, 4, 12, 2, 6, 10, 14, 5, 7])
        tree.delete(4)
        self.assert_tree(tree, {8, 12, 2, 6, 10, 14, 5, 7})

    def test_delete_with_successor_right_child(self):
        keys = [20, 10, 40, 5, 15, 30, 50, 35]
        tree = self.make_tree(keys)
        tree.delete(20)
        self.assert_tree(tree, set(keys) - {20})
        self.assertEqual(tree.search(35).key, 35)

    def test_delete_ll_rotation(self):
        tree = self.make_tree([5, 3, 8, 2])
        tree.delete(8)
        self.assertEqual(tree.root.key, 3)
        self.assert_tree(tree, {5, 3, 2})

    def test_delete_rr_rotation(self):
        tree = self.make_tree([5, 2, 7, 8])
        tree.delete(2)
        self.assertEqual(tree.root.key, 7)
        self.assert_tree(tree, {5, 7, 8})

    def test_delete_lr_rotation(self):
        tree = self.make_tree([5, 2, 8, 3])
        tree.delete(8)
        self.assertEqual(tree.root.key, 3)
        self.assert_tree(tree, {5, 2, 3})

    def test_delete_rl_rotation(self):
        tree = self.make_tree([5, 2, 8, 7])
        tree.delete(2)
        self.assertEqual(tree.root.key, 7)
        self.assert_tree(tree, {5, 8, 7})

    def test_delete_when_left_child_balance_is_zero(self):
        tree = self.make_tree([5, 3, 8, 2, 4])
        tree.delete(8)
        self.assertEqual(tree.root.key, 3)
        self.assert_tree(tree, {5, 3, 2, 4})

    def test_delete_when_right_child_balance_is_zero(self):
        tree = self.make_tree([5, 2, 7, 6, 8])
        tree.delete(2)
        self.assertEqual(tree.root.key, 7)
        self.assert_tree(tree, {5, 7, 6, 8})

    def test_delete_all_in_different_orders(self):
        keys = list(range(80))
        shuffled = keys.copy()
        random.Random(42).shuffle(shuffled)
        for order in (keys, keys[::-1], shuffled):
            with self.subTest(first=order[0]):
                tree = self.make_tree(keys)
                expected = set(keys)
                for key in order:
                    tree.delete(key)
                    expected.remove(key)
                    self.assert_tree(tree, expected)
                self.assertIsNone(tree.root)

    def test_delete_twice_and_insert_again(self):
        tree = self.make_tree([2, 1, 3])
        for key in [2, 1, 3]:
            tree.delete(key)
            tree.delete(key)
        self.assert_tree(tree, set())
        for key in [2, 1, 3]:
            tree.insert(key)
        self.assert_tree(tree, {1, 2, 3})

    def test_independent_trees(self):
        first = self.make_tree([1, 2, 3])
        second = self.make_tree([4, 5, 6])
        first.delete(2)
        self.assert_tree(first, {1, 3})
        self.assert_tree(second, {4, 5, 6})

    def test_random_operations_against_set(self):
        for seed in range(5):
            rng = random.Random(seed)
            tree = AVL()
            expected = set()
            for step in range(600):
                key = rng.randrange(-75, 76)
                operation = rng.choice(["insert", "delete", "search"])
                with self.subTest(seed=seed, step=step, operation=operation, key=key):
                    if operation == "insert":
                        tree.insert(key)
                        expected.add(key)
                    elif operation == "delete":
                        tree.delete(key)
                        expected.discard(key)
                    else:
                        found = tree.search(key)
                        self.assertEqual(found is not None, key in expected)
                        if found is not None:
                            self.assertEqual(found.key, key)
                    self.assert_tree(tree, expected)

    def test_visualization(self):
        tree = self.make_tree([20, 10, 30, 25])
        self.assertEqual(tree.visualize(), "20\n  L: 10\n  R: 30\n    L: 25")


if __name__ == "__main__":
    unittest.main()
