from book import Book
from typing import Optional

class Library:
    """Library holding a collection of Book objects."""

    def __init__(self, books: Optional[list[Book]] = None) -> None:
        self._books: list[Book] = []
        if books is not None:
            for book in books:
                self.add(book)

    def add(self, book: Book) -> None:
        """Add a Book instance to the library."""
        if not isinstance(book, Book):
            raise TypeError("Item must be a Book instance.")
        self._books.append(book)

    def find(self, author: str) -> list[Book]:
        """Return books by the given author (case-insensitive)."""
        if not isinstance(author, str) or not author.strip():
            raise ValueError("Author name cannot be empty.")
        target = author.strip().casefold()
        return [book for book in self._books if book.author.casefold() == target]

    def total_pages(self) -> int:
        """Return total number of pages across all books in the library."""
        return sum(book.pages for book in self._books)

    def longest(self) -> Optional[Book]:
        """Return the book with the most pages, or None if the library is empty."""
        if not self._books:
            return None
        return max(self._books, key=lambda book: book.pages)
