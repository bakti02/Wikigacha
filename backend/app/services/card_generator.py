from __future__ import annotations

import random
from dataclasses import dataclass

from app.core.config import settings
from app.models.enums import Rarity

RARITY_TABLE = [
    (Rarity.C.value, 50),
    (Rarity.U.value, 25),
    (Rarity.R.value, 12),
    (Rarity.SR.value, 6),
    (Rarity.SSR.value, 4),
    (Rarity.UR.value, 2),
    (Rarity.LR.value, 1),
]

MULTIPLIER = {
    Rarity.C.value: 1.0,
    Rarity.U.value: 1.2,
    Rarity.R.value: 1.5,
    Rarity.SR.value: 2.0,
    Rarity.SSR.value: 3.0,
    Rarity.UR.value: 5.0,
    Rarity.LR.value: 10.0,
}


@dataclass
class GeneratedCard:
    title: str
    url: str
    rarity: str
    atk: int
    defense: int
    pageviews: int
    content_length: int


class CardGenerator:
    @staticmethod
    def roll_rarity(force_rare: bool = False) -> str:
        table = RARITY_TABLE[2:] if force_rare else RARITY_TABLE
        bucket = [r for r, w in table for _ in range(w)]
        return random.choice(bucket)

    @staticmethod
    def calculate_stats(pageviews: int, content_length: int, rarity: str) -> tuple[int, int]:
        mult = MULTIPLIER[rarity]
        atk = min(int(pageviews * mult), settings.max_card_stat)
        defense = min(int(content_length * mult), settings.max_card_stat)
        return atk, defense
