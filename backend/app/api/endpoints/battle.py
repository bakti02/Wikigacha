from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.battle import Battle
from app.models.card import Card
from app.models.user import User
from app.services.battle_engine import BattleEngine

router = APIRouter(prefix='/battle', tags=['battle'])


class SingleBattleIn(BaseModel):
    user_card_id: str
    enemy_card_id: str


@router.post('/single')
def single_battle(payload: SingleBattleIn, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    user_card = db.get(Card, payload.user_card_id)
    enemy_card = db.get(Card, payload.enemy_card_id)
    if not user_card or not enemy_card:
        raise HTTPException(404, 'Card not found')

    result = BattleEngine.single_battle(user_card, enemy_card)
    db.add(Battle(user_id=user.id, battle_type='single', opponent_type='ai', result=result, user_card_ids=[user_card.id]))
    if result == 'win':
        user.battles_won += 1
    db.commit()
    return {'result': result}
