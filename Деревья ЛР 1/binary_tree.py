"""Построение бинарного дерева для варианта 1."""

from collections import deque, namedtuple
from typing import Any


Node = namedtuple("Node", "value left right")


def gen_bin_tree(height: int = 5, root: int = 1) -> dict[str, Any]:
    """Построить дерево рекурсивно; высота — число рёбер до листа."""
    if height < 0:
        raise ValueError("Высота дерева не может быть отрицательной")
    tree = {"root": root, "left": None, "right": None}
    if height > 0:
        tree["left"] = gen_bin_tree(height - 1, root * 2)
        tree["right"] = gen_bin_tree(height - 1, root + 3)
    return tree


def gen_bin_tree_iterative(
    height: int = 5, root: int = 1
) -> dict[str, Any]:
    """Построить такое же дерево без рекурсии с помощью очереди."""
    if height < 0:
        raise ValueError("Высота дерева не может быть отрицательной")
    tree = {"root": root, "left": None, "right": None}
    queue = deque([(tree, height)])
    while queue:
        node, remaining = queue.popleft()
        if remaining > 0:
            value = node["root"]
            node["left"] = {"root": value * 2, "left": None, "right": None}
            node["right"] = {"root": value + 3, "left": None, "right": None}
            queue.append((node["left"], remaining - 1))
            queue.append((node["right"], remaining - 1))
    return tree


def gen_namedtuple_tree(height: int = 5, root: int = 1) -> Node:
    """Построить дерево из неизменяемых узлов namedtuple."""
    if height < 0:
        raise ValueError("Высота дерева не может быть отрицательной")
    if height == 0:
        return Node(root, None, None)
    return Node(
        root,
        gen_namedtuple_tree(height - 1, root * 2),
        gen_namedtuple_tree(height - 1, root + 3),
    )


if __name__ == "__main__":
    from pprint import pprint

    pprint(gen_bin_tree())
