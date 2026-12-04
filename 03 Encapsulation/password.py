import hashlib
import os


class Password:
    """Password container storing a salted hash without exposing the raw password."""

    MIN_LENGTH: int = 8

    def __init__(self, initial_password: str) -> None:
        """Initialize Password by hashing a valid initial password."""
        self._salt: bytes = b""
        self._password_hash: str = ""
        self.set(initial_password)

    @staticmethod
    def _hash_with_salt(raw_password: str, salt: bytes) -> str:
        """Compute a PBKDF2-HMAC-SHA256 hex digest for the given password and salt."""
        digest = hashlib.pbkdf2_hmac(
            "sha256",
            raw_password.encode("utf-8"),
            salt,
            100_000,
        )
        return digest.hex()

    def set(self, new_password: str) -> None:
        """Validate and replace the stored password hash with a new salted hash."""
        if not isinstance(new_password, str) or len(new_password) < self.MIN_LENGTH:
            raise ValueError(f"Password must be at least {self.MIN_LENGTH} characters long.")

        new_salt = os.urandom(16)
        self._salt = new_salt
        self._password_hash = self._hash_with_salt(new_password, new_salt)

    def check(self, candidate: str) -> bool:
        """Return True if candidate matches the stored password hash, False otherwise."""
        if not isinstance(candidate, str):
            return False
        candidate_hash = self._hash_with_salt(candidate, self._salt)
        return candidate_hash == self._password_hash