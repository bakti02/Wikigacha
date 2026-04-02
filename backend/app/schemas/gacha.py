from pydantic import BaseModel


class CardOut(BaseModel):
    id: str
    article_title: str
    article_url: str
    rarity: str
    atk: int
    defense: int
    flavor_text: str | None = None


class OpenPackResponse(BaseModel):
    cards: list[CardOut]
    pity_counter: int
    gold_pack_unlocked: bool
    packs_remaining: int
