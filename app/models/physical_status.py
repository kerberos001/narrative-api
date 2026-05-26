from sqlalchemy import Column, Integer, Boolean, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID

from app.db.base import Base


class PhysicalStatus(Base):

    __tablename__ = "physical_status"

    player_id = Column(
        UUID(as_uuid=True),
        ForeignKey("players.id", ondelete="CASCADE"),
        primary_key=True
    )

    hp = Column(Integer, default=100)

    energy = Column(Integer, default=100)

    is_sick = Column(Boolean, default=False)

    illness_type = Column(String(50))

    luck_debuff = Column(Integer, default=0)

    last_meal_day = Column(Integer, default=1)