from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.ad_view import AdView
from app.models.user import User
from app.schemas.ads import RewardAdRequest, RewardAdResponse
from app.services.ad_manager import AdManager

router = APIRouter(prefix='/ads', tags=['ads'])


@router.post('/reward', response_model=RewardAdResponse)
def reward_ad(payload: RewardAdRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    manager = AdManager()
    if not manager.can_show_ad(str(user.id), payload.ad_type):
        raise HTTPException(status_code=429, detail='Ad cooldown or daily limit reached')

    if payload.reward_type == 'pack':
        user.extra_packs += payload.reward_amount

    manager.record_ad_view(str(user.id), payload.ad_type)
    db.add(AdView(user_id=user.id, ad_type=payload.ad_type, reward_given=True))
    db.commit()
    return RewardAdResponse(granted=True, message='Reward granted')
