"""Проверки построения бинарного дерева."""

import unittest

from binary_tree import gen_bin_tree, gen_bin_tree_iterative, gen_namedtuple_tree


class TestBinaryTree(unittest.TestCase):
    """Проверить структуру и значения узлов."""

    def test_small_tree(self) -> None:
        """Проверить оба потомка и их потомков."""
        expected = {
            "root": 1,
            "left": {
                "root": 2,
                "left": {"root": 4, "left": None, "right": None},
                "right": {"root": 5, "left": None, "right": None},
            },
            "right": {
                "root": 4,
                "left": {"root": 8, "left": None, "right": None},
                "right": {"root": 7, "left": None, "right": None},
            },
        }
        self.assertEqual(gen_bin_tree(2, 1), expected)
        self.assertEqual(gen_bin_tree_iterative(2, 1), expected)

    def test_empty_height_and_custom_root(self) -> None:
        """При нулевой высоте дерево состоит только из корня."""
        expected = {"root": 10, "left": None, "right": None}
        self.assertEqual(gen_bin_tree(0, 10), expected)
        self.assertEqual(gen_bin_tree_iterative(0, 10), expected)
        self.assertEqual(gen_namedtuple_tree(0, 10).value, 10)

    def test_default_and_other_heights(self) -> None:
        """Рекурсивный и нерекурсивный способы дают один результат."""
        self.assertEqual(gen_bin_tree(), gen_bin_tree_iterative())
        for height in range(5):
            with self.subTest(height=height):
                self.assertEqual(gen_bin_tree(height, -2),
                                 gen_bin_tree_iterative(height, -2))

    def test_negative_height(self) -> None:
        """Отрицательная высота вызывает ошибку."""
        for function in (gen_bin_tree, gen_bin_tree_iterative,
                         gen_namedtuple_tree):
            with self.subTest(function=function.__name__):
                with self.assertRaises(ValueError):
                    function(-1)

    def test_namedtuple(self) -> None:
        """Узлы namedtuple содержат те же значения."""
        tree = gen_namedtuple_tree(1, 3)
        self.assertEqual((tree.value, tree.left.value, tree.right.value),
                         (3, 6, 6))
        self.assertIsNone(tree.left.left)


if __name__ == "__main__":
    unittest.main()
