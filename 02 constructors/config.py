from typing import Any


class Config:
    """Configuration container with class-level defaults and instance overrides."""

    defaults: dict[str, Any] = {}

    def __init__(self, settings: dict[str, Any] | None = None) -> None:
        """Initialize an isolated configuration instance from optional settings."""
        if settings is None:
            self.settings: dict[str, Any] = {}
        elif isinstance(settings, dict):
            self.settings = dict(settings)
        else:
            raise ValueError("Initial settings must be a dictionary or None.")

    def set(self, key: str, value: Any) -> None:
        """Set or override a configuration value on this instance only."""
        if not isinstance(key, str) or not key.strip():
            raise ValueError("Configuration key must be a non-empty string.")
        self.settings[key.strip()] = value

    def get(self, key: str) -> Any:
        """Return the instance setting if present, otherwise fall back to defaults."""
        if not isinstance(key, str) or not key.strip():
            raise ValueError("Configuration key must be a non-empty string.")
        clean_key = key.strip()
        if clean_key in self.settings:
            return self.settings[clean_key]
        return type(self).defaults.get(clean_key)


def demo() -> None:
    """Demonstrate Config defaults, lookups, and per-instance isolation."""
    Config.defaults = {"host": "localhost", "port": 8080, "debug": False}

    cfg_dev = Config({"debug": True})
    cfg_prod = Config({"port": 443})
    cfg_empty = Config()

    print("Before change -> dev debug:", cfg_dev.get("debug"), "| prod debug:", cfg_prod.get("debug"))
    cfg_dev.set("port", 9000)
    print("After change -> dev port:", cfg_dev.get("port"), "| prod port:", cfg_prod.get("port"), "| empty port:", cfg_empty.get("port"))


if __name__ == "__main__":
    demo()