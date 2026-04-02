from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User


def get_current_user(db: Session) -> User:
    user = db.query(User).first()
    if user:
        return user
    seed = User(username='demo', password_hash='demo')
    db.add(seed)
    db.commit()
    db.refresh(seed)
    return seed
