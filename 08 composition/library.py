class Book:
    """Independent book entity that can outlive a Library (aggregation)."""

    def __init__(self, title: str, author: str) -> None:
        if not title or not title.strip():
            raise ValueError("Title must be non-empty.")
        if not author or not author.strip():
            raise ValueError("Author must be non-empty.")
        self.title = title.strip()
        self.author = author.strip()


class Library:
    """Library aggregating independent Book objects (aggregation)."""

    def __init__(self, books: list[Book] | None = None) -> None:
        self._books: list[Book] = []
        if books:
            for book in books:
                self.add_book(book)

    def add_book(self, book: Book) -> None:
        """Add an existing Book to the library."""
        if not isinstance(book, Book):
            raise TypeError("Expected a Book instance.")
        if book not in self._books:
            self._books.append(book)

    def has_book(self, title: str) -> bool:
        """Check whether a book with title is currently in library."""
        return any(b.title == title for b in self._books)

    def _take_book(self, title: str) -> Book:
        """Remove and return book by title or raise LookupError."""
        for idx, book in enumerate(self._books):
            if book.title == title:
                return self._books.pop(idx)
        raise LookupError(f"Book not available in library: {title!r}")


class Reader:
    """Reader borrowing and returning independent Book objects (aggregation)."""

    def __init__(self, name: str) -> None:
        if not name or not name.strip():
            raise ValueError("Reader name must be non-empty.")
        self.name = name.strip()
        self._borrowed: list[Book] = []

    @property
    def borrowed_titles(self) -> list[str]:
        """Return titles of books currently held by the reader."""
        return [b.title for b in self._borrowed]

    def borrow(self, library: Library, title: str) -> Book:
        """Transfer book by title from library to reader."""
        book = library._take_book(title)
        self._borrowed.append(book)
        return book

    def give_back(self, library: Library, title: str) -> None:
        """Return borrowed book back to library."""
        for idx, book in enumerate(self._borrowed):
            if book.title == title:
                returned = self._borrowed.pop(idx)
                library.add_book(returned)
                return
        raise LookupError(f"Reader does not hold book: {title!r}")