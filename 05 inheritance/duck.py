class MoverBase:
    """Cooperative base class terminating the super() chain."""

    def move(self) -> list[str]:
        """Base movement hook."""
        return []


class Flyer(MoverBase):
    """Mixin/class for flying movement."""

    def move(self) -> list[str]:
        return ["fly"] + super().move()


class Swimmer(MoverBase):
    """Mixin/class for swimming movement."""

    def move(self) -> list[str]:
        return ["swim"] + super().move()


class Walker(MoverBase):
    """Mixin/class for walking movement."""

    def move(self) -> list[str]:
        return ["walk"] + super().move()


class Duck(Flyer, Swimmer, Walker):
    """Duck combining flying, swimming, and walking."""

    def move(self) -> list[str]:
        return super().move()

    @classmethod
    def mro_names(cls) -> list[str]:
        """Return class names in MRO order."""
        return [item.__name__ for item in cls.__mro__]