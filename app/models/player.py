import uuid

from sqlalchemy import Column, String, Integer, Text, TIMESTAMP
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.db.base import Base


class Player(Base):

    __tablename__ = "players"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    user_name = Column(String(50), nullable=False)

    name = Column(String(100), nullable=False)

    age = Column(Integer, nullable=False)

    money = Column(Integer, default=0)

    current_luck = Column(Integer, default=10)

    current_day = Column(Integer, default=1)

    current_hour = Column(Integer, default=8)

    final_goal = Column(Text)

    category_id = Column(Integer, nullable=False)

    status = Column(String(1), nullable=False)

    created_at = Column(
        TIMESTAMP,
        server_default=func.now()
    )