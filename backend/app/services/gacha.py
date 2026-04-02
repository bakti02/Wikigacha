from __future__ import annotations

from datetime import datetime, timedelta
from sqlalchemy.orm import Session

from app.models.card import Card
from app.models.user import User
from app.models.user_card import UserCard
from app.services.card_generator import CardGenerator
from app.services.wikipedia import WikipediaService


class GachaService:
    def __init__(self, wiki_service: WikipediaService):
        self.wiki_service = wiki_service

    def _recover_and_reset(self, user: User) -> None:
        now = datetime.utcnow()
        if user.last_pack_reset.date() < now.date():
            user.daily_packs = 10
            user.extra_packs = 0
            user.last_pack_reset = now

        elapsed = now - user.last_pack_recovery
        recovered = elapsed // timedelta(minutes=10)
        if recovered:
            user.extra_packs += int(recovered)
            user.last_pack_recovery = user.last_pack_recovery + (timedelta(minutes=10) * int(recovered))

    async def open_pack(self, db: Session, user: User) -> tuple[list[Card], bool]:
        self._recover_and_reset(user)
        if user.daily_packs + user.extra_packs <= 0:
            raise ValueError('No packs available')

        if user.daily_packs > 0:
            user.daily_packs -= 1
        else:
            user.extra_packs -= 1

        force_rare = user.pity_counter >= 9
        cards: list[Card] = []
        has_rare_or_above = False

        for i in range(5):
            rarity = CardGenerator.roll_rarity(force_rare=(force_rare and i == 0))
            if rarity in {'R', 'SR', 'SSR', 'UR', 'LR'}:
                has_rare_or_above = True

            article = await self.wiki_service.random_article()
            views = await self.wiki_service.last_30d_pageviews(article['title'])
            atk, defense = CardGenerator.calculate_stats(views, article.get('length', 1000), rarity)
            card = Card(
                article_title=article['title'],
                article_url=article['fullurl'],
                pageviews=views,
                content_length=article.get('length', 1000),
                rarity=rarity,
                atk=atk,
                defense=defense,
            )
            db.add(card)
            db.flush()
            cards.append(card)

            existing = db.query(UserCard).filter(UserCard.user_id == user.id, UserCard.card_id == card.id).one_or_none()
            if existing:
                existing.quantity += 1
            else:
                db.add(UserCard(user_id=user.id, card_id=card.id, quantity=1))

        user.total_packs_opened += 1
        user.total_cards_collected += len(cards)
        user.pity_counter = 0 if has_rare_or_above else user.pity_counter + 1
        gold_pack_unlocked = user.total_packs_opened % 10 == 0

        db.commit()
        return cards, gold_pack_unlocked
