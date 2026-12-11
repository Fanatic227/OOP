class LibraryError(Exception):
    """Base exception for library operations."""


class MemberNotRegisteredError(LibraryError):
    """Raised when a member is not registered in the library."""


class BookNotFoundError(LibraryError):
    """Raised when no book with the given title exists in the library."""


class BookUnavailableError(LibraryError):
    """Raised when the requested book is already lent out."""


class InvalidLoanError(LibraryError):
    """Raised when a loan does not belong to the library or is already closed."""


class Member:
    """Library member."""

    def __init__(self, name: str) -> None:
        if not name or not name.strip():
            raise ValueError("Member name must be non-empty.")
        self.name = name.strip()


class Book:
    """Book with public title/author and private availability state."""

    def __init__(self, title: str, author: str) -> None:
        if not title or not title.strip():
            raise ValueError("Book title must be non-empty.")
        if not author or not author.strip():
            raise ValueError("Book author must be non-empty.")
        self.title = title.strip()
        self.author = author.strip()
        self._available: bool = True

    @property
    def available(self) -> bool:
        """Return whether the book is currently available for lending."""
        return self._available

    def _mark_lent(self) -> None:
        """Mark book as unavailable."""
        self._available = False

    def _mark_returned(self) -> None:
        """Mark book as available."""
        self._available = True


class Loan:
    """Loan record linking a Member and a Book."""

    def __init__(self, member: Member, book: Book) -> None:
        self.member: Member = member
        self.book: Book = book
        self.returned: bool = False


class Library:
    """Library managing members, books, and its own loan log."""

    def __init__(self) -> None:
        self._members: list[Member] = []
        self._books: list[Book] = []
        self._loans: list[Loan] = []

    def add_book(self, book: Book) -> None:
        """Add a Book instance to the library."""
        if not isinstance(book, Book):
            raise TypeError("Expected a Book instance.")
        if book not in self._books:
            self._books.append(book)

    def register(self, member: Member) -> None:
        """Register a Member in the library."""
        if not isinstance(member, Member):
            raise TypeError("Expected a Member instance.")
        if member not in self._members:
            self._members.append(member)

    def lend(self, member: Member, title: str) -> Loan:
        """Lend book by title to registered member and record Loan in library log."""
        if member not in self._members:
            raise MemberNotRegisteredError(f"Member {member.name!r} is not registered.")

        matched_book: Book | None = None
        for book in self._books:
            if book.title == title:
                matched_book = book
                break

        if matched_book is None:
            raise BookNotFoundError(f"Book with title {title!r} not found.")
        if not matched_book.available:
            raise BookUnavailableError(f"Book {title!r} is already lent out.")

        matched_book._mark_lent()
        loan = Loan(member=member, book=matched_book)
        self._loans.append(loan)
        return loan

    def return_book(self, loan: Loan) -> None:
        """Return a book using its Loan record owned by this library."""
        if not isinstance(loan, Loan) or loan not in self._loans:
            raise InvalidLoanError("Loan does not belong to this library.")
        if loan.returned:
            raise InvalidLoanError("Loan has already been returned.")
        loan.returned = True
        loan.book._mark_returned()

    def loans(self) -> tuple[Loan, ...]:
        """Return read-only tuple of loans in the library log."""
        return tuple(self._loans)