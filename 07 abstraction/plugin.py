from abc import ABC, abstractmethod


class Plugin(ABC):
    """Abstract plugin interface."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Return plugin name."""

    @abstractmethod
    def run(self, data: str) -> str:
        """Transform data and return result."""


class PluginManager:
    """Registry and runner for Plugin subclasses."""

    def __init__(self) -> None:
        self._plugins: list[Plugin] = []

    def register(self, cls: type[Plugin]) -> None:
        """Instantiate and register a Plugin subclass or raise TypeError."""
        if not isinstance(cls, type) or not issubclass(cls, Plugin):
            raise TypeError("Expected a Plugin subclass.")
        self._plugins.append(cls())

    def names(self) -> list[str]:
        """Return registered plugin names in order."""
        return [plugin.name for plugin in self._plugins]

    def run_all(self, data: str) -> str:
        """Apply all registered plugins sequentially."""
        current = data
        for plugin in self._plugins:
            current = plugin.run(current)
        return current