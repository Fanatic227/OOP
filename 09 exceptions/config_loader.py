class ConfigError(Exception):
    """Exception raised when loading configuration fails."""

    def __init__(self, key: str, message: str) -> None:
        self.key = key
        self.message = message
        super().__init__(f"Config error for {key!r}: {message}")


def load_port(config: dict[str, object], key: str = "port") -> int:
    """Parse and validate a network port in range 1..65535 from config."""
    try:
        raw_value = config[key]
        if isinstance(raw_value, bool):
            raise ValueError("Boolean is not a valid port.")
        port = int(raw_value)  # type: ignore[arg-type]
    except KeyError as exc:
        raise ConfigError(key, "Missing required port key.") from exc
    except (ValueError, TypeError) as exc:
        raise ConfigError(key, "Port must be an integer.") from exc

    if not (1 <= port <= 65535):
        raise ConfigError(key, f"Port out of range (1..65535): {port}")
    return port