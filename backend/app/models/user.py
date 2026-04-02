import uuid
from datetime import datetime
from sqlalchemy import DateTime, Integer, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class User(Base):
    __tablename__ = 'users'

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    daily_packs: Mapped[int] = mapped_column(Integer, default=10)
    extra_packs: Mapped[int] = mapped_column(Integer, default=0)
    last_pack_reset: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    last_pack_recovery: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    pity_counter: Mapped[int] = mapped_column(Integer, default=0)
    total_packs_opened: Mapped[int] = mapped_column(Integer, default=0)
    total_cards_collected: Mapped[int] = mapped_column(Integer, default=0)
    battles_won: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    cards = relationship('UserCard', back_populates='user', cascade='all, delete-orphan')
