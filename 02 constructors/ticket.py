class Ticket:
    """Ticket with an auto-incrementing unique ID and class-level creation counter."""

    _last_id: int = 0
    _count: int = 0

    def __init__(self, title: str) -> None:
        """Initialize a ticket with a unique sequential ID and update counters."""
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Ticket title must be a non-empty string.")

        Ticket._last_id += 1
        Ticket._count += 1

        self.ticket_id: int = Ticket._last_id
        self.title: str = title.strip()

    @classmethod
    def created(cls) -> int:
        """Return the total number of created tickets."""
        return cls._count


def demo() -> None:
    """Demonstrate Ticket unique IDs and Ticket.created() counter."""
    Ticket._last_id = 0
    Ticket._count = 0

    t1 = Ticket("Concert")
    t2 = Ticket("Cinema")
    t3 = Ticket("Exhibition")

    for t in (t1, t2, t3):
        print(f"Ticket #{t.ticket_id}: {t.title}")
    print(f"Total created: {Ticket.created()}")


if __name__ == "__main__":
    demo()