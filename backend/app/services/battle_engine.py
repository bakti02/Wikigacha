from __future__ import annotations

from app.models.card import Card


class BattleEngine:
    @staticmethod
    def single_battle(user_card: Card, enemy_card: Card) -> str:
        user_total = user_card.atk + user_card.defense
        enemy_total = enemy_card.atk + enemy_card.defense
        return 'win' if user_total >= enemy_total else 'loss'

    @staticmethod
    def team_battle(user_cards: list[Card], enemy_cards: list[Card]) -> str:
        user_total = sum(c.atk + c.defense for c in user_cards)
        enemy_total = sum(c.atk + c.defense for c in enemy_cards)
        return 'win' if user_total >= enemy_total else 'loss'
