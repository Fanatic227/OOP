class Email:
    """Validated email address with read-only user and domain properties."""

    def __init__(self, address: str) -> None:
        """Initialize an Email instance using the validated address property."""
        self._address: str = ""
        self._user: str = ""
        self._domain: str = ""
        self.address = address

    @property
    def address(self) -> str:
        """Return the full email address."""
        return self._address

    @address.setter
    def address(self, value: str) -> None:
        """Validate and set email address (single '@', non-empty parts, dot in domain)."""
        if not isinstance(value, str):
            raise ValueError("Email address must be a string.")

        cleaned = value.strip()
        if not cleaned or cleaned.count("@") != 1:
            raise ValueError("Email address must contain exactly one '@' character.")

        local_part, domain_part = cleaned.split("@")
        if not local_part or not domain_part:
            raise ValueError("Both user and domain parts must be non-empty.")
        if "." not in domain_part or domain_part.startswith(".") or domain_part.endswith("."):
            raise ValueError("Domain part must contain a dot and cannot start or end with a dot.")

        self._address = cleaned
        self._user = local_part
        self._domain = domain_part

    @property
    def user(self) -> str:
        """Return the local user part before '@' (read-only)."""
        return self._user

    @property
    def domain(self) -> str:
        """Return the domain part after '@' (read-only)."""
        return self._domain