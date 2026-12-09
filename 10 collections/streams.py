from collections import deque
from itertools import islice
from typing import Iterable, Iterator, TypeVar

T = TypeVar("T")


def chunks(seq: Iterable[T], n: int) -> Iterator[list[T]]:
    """Lazily yield consecutive chunks of size n from an iterable."""
    if n <= 0:
        raise ValueError("Chunk size n must be positive.")
    iterator = iter(seq)
    while True:
        batch = list(islice(iterator, n))
        if not batch:
            return
        yield batch


def windows(seq: Iterable[T], k: int) -> Iterator[tuple[T, ...]]:
    """Lazily yield sliding windows of length k over an iterable."""
    if k <= 0:
        raise ValueError("Window size k must be positive.")
    iterator = iter(seq)
    buf: deque[T] = deque(islice(iterator, k), maxlen=k)
    if len(buf) < k:
        return
    yield tuple(buf)
    for item in iterator:
        buf.append(item)
        yield tuple(buf)


def take(iterable: Iterable[T], n: int) -> Iterator[T]:
    """Lazily yield at most n items from iterable."""
    if n < 0:
        raise ValueError("Count n cannot be negative.")
    return islice(iterable, n)


def primes() -> Iterator[int]:
    """Lazily generate an infinite sequence of prime numbers."""
    candidate = 2
    known_primes: list[int] = []
    while True:
        is_prime = True
        for p in known_primes:
            if p * p > candidate:
                break
            if candidate % p == 0:
                is_prime = False
                break
        if is_prime:
            known_primes.append(candidate)
            yield candidate
        candidate += 1