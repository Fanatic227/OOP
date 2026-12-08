class Health:
    """Health component tracking hit points (composition inside Entity)."""

    def __init__(self, hp: int) -> None:
        if hp < 0:
            raise ValueError("HP cannot be negative.")
        self.hp = int(hp)

    def take_damage(self, amount: int) -> None:
        """Reduce hp by amount, clamping at zero."""
        if amount < 0:
            raise ValueError("Damage cannot be negative.")
        self.hp = max(0, self.hp - int(amount))


class Mover:
    """Movement component tracking position (composition inside Entity)."""

    def __init__(self, x: int = 0, y: int = 0) -> None:
        self.x = int(x)
        self.y = int(y)

    def move_by(self, dx: int, dy: int) -> None:
        """Shift position by (dx, dy)."""
        self.x += int(dx)
        self.y += int(dy)


class Attacker:
    """Attack component defining damage dealt (composition inside Entity)."""

    def __init__(self, damage: int) -> None:
        if damage < 0:
            raise ValueError("Damage cannot be negative.")
        self.damage = int(damage)


class Entity:
    """Game entity composed of modular components (composition)."""

    def __init__(
        self,
        name: str,
        health: Health | None = None,
        mover: Mover | None = None,
        attacker: Attacker | None = None,
    ) -> None:
        if not name or not name.strip():
            raise ValueError("Entity name must be non-empty.")
        self.name = name.strip()
        self.health = health
        self.mover = mover
        self.attacker = attacker


def make_orc(name: str = "Orc", hp: int = 100, damage: int = 20) -> Entity:
    """Build an Orc entity with Health, Mover, and Attacker components."""
    return Entity(name, health=Health(hp), mover=Mover(), attacker=Attacker(damage))


def make_tower(name: str = "Tower", hp: int = 250, damage: int = 35) -> Entity:
    """Build a Tower entity with Health and Attacker components."""
    return Entity(name, health=Health(hp), attacker=Attacker(damage))


def make_rock(name: str = "Rock", hp: int = 150) -> Entity:
    """Build a Rock entity with only Health component."""
    return Entity(name, health=Health(hp))


def attack(attacker_entity: Entity, target_entity: Entity) -> int:
    """Deal damage from attacker_entity to target_entity if components allow; return dealt damage."""
    if attacker_entity.attacker is None or target_entity.health is None:
        return 0
    dmg = attacker_entity.attacker.damage
    target_entity.health.take_damage(dmg)
    return dmg