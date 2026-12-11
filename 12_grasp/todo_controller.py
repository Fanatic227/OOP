from typing import Iterable


class TodoList:
    """Domain model holding todo items without any UI knowledge."""

    def __init__(self) -> None:
        """Initialize empty todo list."""
        self._items: list[tuple[str, bool]] = []

    def add_item(self, text: str) -> int:
        """Add new task text and return its 1-based index."""
        clean = text.strip()
        if not clean:
            raise ValueError("Task text cannot be empty.")
        self._items.append((clean, False))
        return len(self._items)

    def mark_done(self, index: int) -> str:
        """Mark 1-based task index as done and return its text."""
        if index < 1 or index > len(self._items):
            raise IndexError("Task index out of range.")
        text, _ = self._items[index - 1]
        self._items[index - 1] = (text, True)
        return text

    def snapshot(self) -> list[tuple[int, str, bool]]:
        """Return indexed list of (number, text, done) entries."""
        return [(i + 1, text, done) for i, (text, done) in enumerate(self._items)]


class TodoController:
    """Controller receiving system UI commands and delegating to TodoList.

    Acts as the coordination boundary between UI events and the domain model.
    """

    def __init__(self, todo_list: TodoList) -> None:
        """Bind controller to a TodoList model."""
        self._todo = todo_list

    def handle(self, command: str) -> str:
        """Handle 'add <text>', 'done <N>', or 'list' and return text response."""
        parts = command.strip().split(maxsplit=1)
        if not parts:
            return "Empty command"
        action = parts[0].lower()

        if action == "add":
            if len(parts) < 2 or not parts[1].strip():
                return "Error: missing task text"
            try:
                idx = self._todo.add_item(parts[1])
                return f"Added #{idx}: {parts[1].strip()}"
            except ValueError as exc:
                return f"Error: {exc}"

        if action == "done":
            if len(parts) < 2:
                return "Error: missing task number"
            try:
                num = int(parts[1].strip())
                title = self._todo.mark_done(num)
                return f"Done #{num}: {title}"
            except (ValueError, IndexError) as exc:
                return f"Error: {exc}"

        if action == "list":
            entries = self._todo.snapshot()
            if not entries:
                return "No tasks"
            return "\n".join(
                f"{num}. [{'x' if done else ' '}] {text}" for num, text, done in entries
            )

        return f"Unknown command: {action}"


def run_ui(controller: TodoController, lines: Iterable[str]) -> list[str]:
    """Thin UI loop passing lines to controller and collecting text outputs."""
    outputs: list[str] = []
    for line in lines:
        outputs.append(controller.handle(line))
    return outputs