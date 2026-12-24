"""Проверки итераторов и сопрограммы."""

import unittest

from fibonacci import FibonacchiGetItem, FibonacchiLst, my_genn


class TestFibonacci(unittest.TestCase):
    """Проверить примеры и крайние случаи из задания."""

    def test_iterators(self) -> None:
        """Проверить порядок, повторы и неподходящие числа."""
        values = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 1, -1]
        for cls in (FibonacchiLst, FibonacchiGetItem):
            with self.subTest(iterator=cls.__name__):
                self.assertEqual(list(cls(values)), [0, 1, 2, 3, 5, 8, 1])
                self.assertEqual(list(cls([])), [])
                self.assertEqual(list(cls([4, 6, -2])), [])
                self.assertEqual(list(cls([1, 1])), [1, 1])

    def test_iterator_exhaustion(self) -> None:
        """Проверить завершение обычного итератора."""
        iterator = FibonacchiLst([2, 4])
        self.assertEqual(next(iterator), 2)
        with self.assertRaises(StopIteration):
            next(iterator)
        with self.assertRaises(StopIteration):
            next(iterator)

    def test_getitem_bounds(self) -> None:
        """Проверить выход за границу упрощённого итератора."""
        values = FibonacchiGetItem([0, 4, 1])
        self.assertEqual(values[1], 1)
        with self.assertRaises(IndexError):
            _ = values[2]

    def test_coroutine(self) -> None:
        """Проверить несколько запросов к одной сопрограмме."""
        gen = my_genn()
        self.assertEqual(gen.send(3), [0, 1, 1])
        self.assertEqual(gen.send(5), [0, 1, 1, 2, 3])
        self.assertEqual(gen.send(8), [0, 1, 1, 2, 3, 5, 8, 13])
        self.assertEqual(gen.send(0), [])
        self.assertEqual(gen.send(1), [0])
        gen.close()

    def test_negative_count(self) -> None:
        """Отрицательное количество вызывает ошибку."""
        gen = my_genn()
        with self.assertRaises(ValueError):
            gen.send(-1)


if __name__ == "__main__":
    unittest.main()
