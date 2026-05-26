from sqlalchemy import Column, Integer, Boolean, Text, ForeignKey
from sqlalchemy.dialects.postgresql import UUID

from app.db.base import Base


class SocialRelationship(Base):

    __tablename__ = "social_relationships"

    id = Column(Integer, primary_key=True)

    player_id = Column(
        UUID(as_uuid=True),
        ForeignKey("players.id", ondelete="CASCADE")
    )

    npc_id = Column(
        UUID(as_uuid=True),
        ForeignKey("npcs.id", ondelete="CASCADE")
    )

    affection_level = Column(Integer, default=0)

    is_acquainted = Column(Boolean, default=False)

    context_notes = Column(Text)