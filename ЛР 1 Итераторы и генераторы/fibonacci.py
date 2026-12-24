"""Итераторы и сопрограмма для работы с числами Фибоначчи."""

from collections.abc import Generator, Iterator, Sequence
from itertools import islice


def is_fibonacci(number: int) -> bool:
    """Проверить, входит ли число в ряд Фибоначчи."""
    if number < 0:
        return False
    a, b = 0, 1
    while a < number:
        a, b = b, a + b
    return a == number


class FibonacchiLst:
    """Перебирать числа Фибоначчи из списка через протокол итератора."""

    def __init__(self, values: Sequence[int]) -> None:
        """Запомнить исходную последовательность."""
        self.values = values
        self.index = 0

    def __iter__(self) -> Iterator[int]:
        """Вернуть сам итератор."""
        return self

    def __next__(self) -> int:
        """Вернуть следующее подходящее число или остановить перебор."""
        while self.index < len(self.values):
            value = self.values[self.index]
            self.index += 1
            if is_fibonacci(value):
                return value
        raise StopIteration


class FibonacchiGetItem:
    """Перебирать числа Фибоначчи из списка с помощью __getitem__."""

    def __init__(self, values: Sequence[int]) -> None:
        """Сохранить подходящие элементы в исходном порядке."""
        self.values = [value for value in values if is_fibonacci(value)]

    def __getitem__(self, index: int) -> int:
        """Вернуть элемент по индексу; при выходе за границу вызвать IndexError."""
        return self.values[index]


def fib_elem_gen() -> Generator[int, None, None]:
    """Генерировать числа Фибоначчи, начиная с нуля."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def my_genn() -> Generator[list[int], int, None]:
    """Создать подготовленную сопрограмму для получения первых n чисел."""
    def coroutine() -> Generator[list[int], int, None]:
        number = yield []
        while True:
            if number < 0:
                raise ValueError("Количество чисел не может быть отрицательным")
            number = yield list(islice(fib_elem_gen(), number))

    result = coroutine()
    next(result)
    return result
