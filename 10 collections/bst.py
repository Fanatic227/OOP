from typing import Generic, Iterator, TypeVar

T = TypeVar("T")


class _Node(Generic[T]):
    """Internal binary search tree node."""

    def __init__(self, key: T) -> None:
        self.key: T = key
        self.left: _Node[T] | None = None
        self.right: _Node[T] | None = None


class BST(Generic[T]):
    """Binary search tree supporting insert, membership, traversal, min, and max."""

    def __init__(self, values: list[T] | None = None) -> None:
        self._root: _Node[T] | None = None
        self._size = 0
        if values:
            for val in values:
                self.insert(val)

    def insert(self, key: T) -> None:
        """Insert key into binary search tree."""
        if self._root is None:
            self._root = _Node(key)
            self._size += 1
            return
        cur = self._root
        while True:
            if key < cur.key:
                if cur.left is None:
                    cur.left = _Node(key)
                    self._size += 1
                    return
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = _Node(key)
                    self._size += 1
                    return
                cur = cur.right

    def __contains__(self, key: object) -> bool:
        cur = self._root
        while cur is not None:
            if key == cur.key:
                return True
            if key < cur.key:  # type: ignore[operator]
                cur = cur.left
            else:
                cur = cur.right
        return False

    def __len__(self) -> int:
        return self._size

    def height(self) -> int:
        """Return height of tree (0 for empty tree, 1 for single root node)."""

        def _h(node: _Node[T] | None) -> int:
            if node is None:
                return 0
            return 1 + max(_h(node.left), _h(node.right))

        return _h(self._root)

    def inorder(self) -> Iterator[T]:
        """Lazily yield keys in left-to-right (in-order) order using yield from."""

        def _walk(node: _Node[T] | None) -> Iterator[T]:
            if node is None:
                return
            yield from _walk(node.left)
            yield node.key
            yield from _walk(node.right)

        return _walk(self._root)

    def __iter__(self) -> Iterator[T]:
        return self.inorder()

    def min(self) -> T:
        """Return minimum key in tree or raise ValueError if empty."""
        if self._root is None:
            raise ValueError("Cannot find min of empty BST.")
        cur = self._root
        while cur.left is not None:
            cur = cur.left
        return cur.key

    def max(self) -> T:
        """Return maximum key in tree or raise ValueError if empty."""
        if self._root is None:
            raise ValueError("Cannot find max of empty BST.")
        cur = self._root
        while cur.right is not None:
            cur = cur.right
        return cur.key