from abc import ABC, abstractmethod


class LegacySensor:
    """Adaptee returning temperature in Fahrenheit."""

    def __init__(self, fahrenheit: float) -> None:
        """Initialize sensor reading in Fahrenheit."""
        self._fahrenheit = float(fahrenheit)

    def read_fahrenheit(self) -> float:
        """Return temperature in Fahrenheit."""
        return self._fahrenheit


class OldLogger:
    """Adaptee writing formatted lines with explicit level."""

    def __init__(self) -> None:
        """Initialize line storage."""
        self.lines: list[str] = []

    def write_line(self, level: str, text: str) -> None:
        """Append formatted log line."""
        self.lines.append(f"[{level}] {text}")


class TemperatureSensor(ABC):
    """Target abstraction exposing Celsius temperature."""

    @abstractmethod
    def celsius(self) -> float:
        """Return temperature in degrees Celsius."""


class Logger(ABC):
    """Target abstraction for logging messages."""

    @abstractmethod
    def log(self, msg: str) -> None:
        """Log message string."""


class SensorAdapter(TemperatureSensor):
    """Adapter pattern: converts LegacySensor Fahrenheit output to Celsius."""

    def __init__(self, legacy: LegacySensor) -> None:
        """Wrap LegacySensor instance."""
        self._legacy = legacy

    def celsius(self) -> float:
        """Convert Fahrenheit reading to Celsius."""
        f = self._legacy.read_fahrenheit()
        return round((f - 32.0) * 5.0 / 9.0, 2)


class LoggerAdapter(Logger):
    """Adapter pattern: adapts OldLogger.write_line to Logger.log."""

    def __init__(self, legacy: OldLogger, level: str = "INFO") -> None:
        """Wrap OldLogger with default log level."""
        self._legacy = legacy
        self._level = level

    def log(self, msg: str) -> None:
        """Forward message to OldLogger.write_line."""
        self._legacy.write_line(self._level, msg)