from __future__ import annotations

import uuid

from sqlalchemy import Column, Text, ForeignKey
from sqlalchemy.dialects.postgresql import UUID

from app.db.base import Base


class LLMNarrative(Base):

    __tablename__ = "llm_narrative"

    id = Column(
            UUID(as_uuid=True),
            primary_key=True,
            default=uuid.uuid4
        )

    player_id = Column(
        UUID(as_uuid=True),
        ForeignKey("players.id", ondelete="CASCADE"),
        primary_key=True
    )

    narrative = Column(Text)
