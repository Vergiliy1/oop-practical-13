"""Чисті дані: без команд, правил гри, файлів і консольного виведення."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ItemModel:
    name: str
    attack_bonus: int = 0
    armor_bonus: int = 0
    description: str = ''
    weapon_type: str = ''
    rarity: int = 0
    source_id: str = ''

@dataclass(frozen=True)
class AbilityModel:
    name: str
    power_bonus: int
    mana_cost: int = 0
    description: str = ''

@dataclass
class CharacterModel:
    name: str
    max_health: int
    health: int
    base_armor: int
    base_attack_power: int
    is_defending: bool = False
    mana: int | None = None
    description: str = ''
    element: str = ''
    weapon_type: str = ''
    rarity: int = 0
    source_id: str = ''

@dataclass
class GameModel:
    turn_index: int = 0
