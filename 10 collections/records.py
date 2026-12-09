from dataclasses import asdict, dataclass, field, replace


@dataclass(order=True)
class Point:
    """Ordered 2D point dataclass."""

    x: float
    y: float


@dataclass
class Student:
    """Student record dataclass with default group and mutable grades list."""

    name: str
    group: str = "КН-21"
    grades: list[int] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.name or not self.name.strip():
            raise ValueError("Student name must be non-empty.")
        self.name = self.name.strip()


def point_to_dict(pt: Point) -> dict[str, object]:
    """Convert Point instance to dictionary via dataclasses.asdict."""
    return asdict(pt)


def move_point(pt: Point, dx: float, dy: float) -> Point:
    """Return a shifted Point copy via dataclasses.replace."""
    return replace(pt, x=pt.x + dx, y=pt.y + dy)