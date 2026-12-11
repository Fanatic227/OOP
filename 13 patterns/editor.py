from abc import ABC, abstractmethod


class TextEditor:
    """Receiver holding editable text buffer."""

    def __init__(self, text: str = "") -> None:
        """Initialize editor with optional initial text."""
        self.text: str = text


class Command(ABC):
    """Command pattern interface supporting execution and undo."""

    @abstractmethod
    def execute(self) -> None:
        """Apply command to editor."""

    @abstractmethod
    def undo(self) -> None:
        """Revert command changes on editor."""


class InsertCommand(Command):
    """Command inserting text at a given position."""

    def __init__(self, editor: TextEditor, pos: int, text: str) -> None:
        """Initialize InsertCommand with target editor, position, and inserted text."""
        self._editor = editor
        self._pos = pos
        self._text = text

    def execute(self) -> None:
        """Insert text at valid position."""
        if self._pos < 0 or self._pos > len(self._editor.text):
            raise IndexError("Insert position out of range.")
        buf = self._editor.text
        self._editor.text = buf[: self._pos] + self._text + buf[self._pos :]

    def undo(self) -> None:
        """Remove inserted text slice."""
        buf = self._editor.text
        end = self._pos + len(self._text)
        self._editor.text = buf[: self._pos] + buf[end:]


class DeleteCommand(Command):
    """Command deleting length characters starting at pos."""

    def __init__(self, editor: TextEditor, pos: int, length: int) -> None:
        """Initialize DeleteCommand with editor, start position, and length."""
        self._editor = editor
        self._pos = pos
        self._length = length
        self._deleted: str = ""

    def execute(self) -> None:
        """Delete slice of length characters from pos."""
        if self._pos < 0 or self._length < 0 or self._pos + self._length > len(self._editor.text):
            raise IndexError("Delete range out of bounds.")
        buf = self._editor.text
        self._deleted = buf[self._pos : self._pos + self._length]
        self._editor.text = buf[: self._pos] + buf[self._pos + self._length :]

    def undo(self) -> None:
        """Restore deleted text at original position."""
        buf = self._editor.text
        self._editor.text = buf[: self._pos] + self._deleted + buf[self._pos :]


class History:
    """Invoker managing executed commands with undo and redo stacks."""

    def __init__(self) -> None:
        """Initialize undo and redo history stacks."""
        self._undo_stack: list[Command] = []
        self._redo_stack: list[Command] = []

    def execute(self, cmd: Command) -> None:
        """Execute command, push to undo history, and clear redo history."""
        cmd.execute()
        self._undo_stack.append(cmd)
        self._redo_stack.clear()

    def undo(self) -> bool:
        """Undo last command if available."""
        if not self._undo_stack:
            return False
        cmd = self._undo_stack.pop()
        cmd.undo()
        self._redo_stack.append(cmd)
        return True

    def redo(self) -> bool:
        """Redo last undone command if available."""
        if not self._redo_stack:
            return False
        cmd = self._redo_stack.pop()
        cmd.execute()
        self._undo_stack.append(cmd)
        return True