class Book:
    """Book with title, author, total page count, and current page."""

    def __init__(self, title: str, author: str, pages: int) -> None:
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Book title cannot be empty.")
        if not isinstance(author, str) or not author.strip():
            raise ValueError("Book author cannot be empty.")
        if isinstance(pages, bool) or not isinstance(pages, int) or pages <= 0:
            raise ValueError("Page count must be a positive integer.")

        self.title = title.strip()
        self.author = author.strip()
        self.pages = pages
        self.current_page = 0

    def read(self, n: int) -> int:
        """Advance current page by n (up to the last page) and return it."""
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            raise ValueError("Number of pages to read must be a non-negative integer.")
        self.current_page = min(self.pages, self.current_page + n)
        return self.current_page

    def progress(self) -> float:
        """Return reading progress percentage from 0.0 to 100.0."""
        return (self.current_page / self.pages) * 100.0

    def is_finished(self) -> bool:
        """Return True if all pages of the book have been read."""
        return self.current_page >= self.pages