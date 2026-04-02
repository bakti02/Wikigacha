from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.models.user_card import UserCard

router = APIRouter(prefix='/collection', tags=['collection'])


@router.get('/')
def get_collection(db: Session = Depends(get_db), user: User = Depends(get_current_user), rarity: str | None = None):
    query = db.query(UserCard).filter(UserCard.user_id == user.id)
    if rarity:
        query = query.join(UserCard.card).filter_by(rarity=rarity)

    items = query.limit(300).all()
    return {
        'items': [
            {
                'card_id': str(i.card_id),
                'title': i.card.article_title,
                'rarity': i.card.rarity,
                'atk': i.card.atk,
                'defense': i.card.defense,
                'quantity': i.quantity,
                'article_url': i.card.article_url,
            }
            for i in items
        ],
        'progress': {'owned': len(items), 'total': '6.7M+'},
    }
