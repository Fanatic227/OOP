from typing import Any


class AppConfig:
    """Singleton pattern: single configuration store across the application."""

    _instance: "AppConfig | None" = None
    _data: dict[str, Any]

    def __new__(cls) -> "AppConfig":
        """Return existing AppConfig instance or create it once."""
        if cls._instance is None:
            instance = super().__new__(cls)
            instance._data = {}
            cls._instance = instance
        return cls._instance

    def set(self, key: str, value: Any) -> None:
        """Set configuration value for non-empty key."""
        if not key or not key.strip():
            raise ValueError("Config key must be non-empty.")
        self._data[key.strip()] = value

    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value by key or return default."""
        return self._data.get(key.strip(), default)

    def reset(self) -> None:
        """Clear all stored configuration entries for test isolation."""
        self._data.clear()