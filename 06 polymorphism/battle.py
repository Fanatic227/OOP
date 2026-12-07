from abc import ABC, abstractmethod
from typing import Callable


class Character(ABC):
    """Abstract combat character."""

    def __init__(self, name: str, power: int) -> None:
        if power < 0:
            raise ValueError("Power cannot be negative.")
        self.name = name
        self.power = power

    @abstractmethod
    def attack(self) -> int:
        """Compute damage dealt in one turn."""


class Warrior(Character):
    """Melee fighter dealing full power damage."""

    def attack(self) -> int:
        """Return warrior attack damage."""
        return self.power


class Mage(Character):
    """Spellcaster spending mana for bonus damage."""

    def __init__(self, name: str, power: int, mana: int, mana_cost: int = 10, bonus: int = 15) -> None:
        super().__init__(name, power)
        if mana < 0 or mana_cost <= 0 or bonus < 0:
            raise ValueError("Invalid mana or bonus configuration.")
        self.mana = mana
        self.mana_cost = mana_cost
        self.bonus = bonus

    def attack(self) -> int:
        """Deal boosted damage if mana is available, otherwise weak hit."""
        if self.mana >= self.mana_cost:
            self.mana -= self.mana_cost
            return self.power + self.bonus
        return max(1, self.power // 4)


class Archer(Character):
    """Ranged fighter using a dice function to determine misses."""

    def __init__(self, name: str, power: int, miss_fn: Callable[[], bool]) -> None:
        super().__init__(name, power)
        self.miss_fn = miss_fn

    def attack(self) -> int:
        """Return 0 on miss, otherwise full power damage."""
        if self.miss_fn():
            return 0
        return self.power


def battle(team: list[Character], hp: int) -> int:
    """Return number of rounds needed for team to defeat enemy with hp."""
    if hp <= 0:
        return 0
    if not team:
        raise ValueError("Team cannot be empty.")
    remaining = hp
    rounds = 0
    while remaining > 0:
        rounds += 1
        round_damage = sum(member.attack() for member in team)
        remaining -= round_damage
        if round_damage == 0 and remaining > 0:
            raise RuntimeError("Team deals zero damage; enemy cannot be defeated.")
    return rounds