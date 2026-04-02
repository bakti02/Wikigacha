from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.gacha import CardOut, OpenPackResponse
from app.services.gacha import GachaService
from app.services.wikipedia import WikipediaService

router = APIRouter(prefix='/gacha', tags=['gacha'])


@router.post('/open', response_model=OpenPackResponse)
async def open_pack(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    service = GachaService(WikipediaService())
    try:
        cards, gold = await service.open_pack(db, user)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return OpenPackResponse(
        cards=[
            CardOut(
                id=str(c.id),
                article_title=c.article_title,
                article_url=c.article_url,
                rarity=c.rarity,
                atk=c.atk,
                defense=c.defense,
                flavor_text=c.flavor_text,
            )
            for c in cards
        ],
        pity_counter=user.pity_counter,
        gold_pack_unlocked=gold,
        packs_remaining=user.daily_packs + user.extra_packs,
    )
