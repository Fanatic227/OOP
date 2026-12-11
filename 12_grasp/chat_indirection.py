class ChatRoom:
    """Indirection mediator routing messages between ChatUser instances.

    Decouples users from each other by mediating broadcasts through the room.
    """

    def __init__(self) -> None:
        """Initialize chat room with active users list."""
        self._users: list["ChatUser"] = []

    def join(self, user: "ChatUser") -> None:
        """Add user to room and bind user to this room."""
        if user not in self._users:
            self._users.append(user)
        user._bind_room(self)

    def leave(self, user: "ChatUser") -> None:
        """Remove user from room and unbind their room reference."""
        if user in self._users:
            self._users.remove(user)
        user._unbind_room()

    def broadcast(self, sender: "ChatUser", text: str) -> None:
        """Deliver message from sender to all other active users in room."""
        if sender not in self._users:
            raise RuntimeError("Sender is not in the chat room.")
        for member in list(self._users):
            if member is not sender:
                member._receive(sender.name, text)


class ChatUser:
    """Chat participant interacting only through ChatRoom indirection.

    Does not hold references to other users; sends and receives via ChatRoom.
    """

    def __init__(self, name: str) -> None:
        """Initialize ChatUser with name and inbox."""
        if not name or not name.strip():
            raise ValueError("User name must be non-empty.")
        self.name = name.strip()
        self._room: ChatRoom | None = None
        self.inbox: list[tuple[str, str]] = []

    def _bind_room(self, room: ChatRoom) -> None:
        """Set active chat room for this user."""
        self._room = room

    def _unbind_room(self) -> None:
        """Clear active chat room reference."""
        self._room = None

    def _receive(self, sender_name: str, text: str) -> None:
        """Append incoming message tuple (sender_name, text)."""
        self.inbox.append((sender_name, text))

    def say(self, text: str) -> None:
        """Send message to current room or raise RuntimeError if outside room."""
        if self._room is None:
            raise RuntimeError("Cannot say message outside a chat room.")
        self._room.broadcast(self, text)