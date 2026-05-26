from __future__ import annotations

from sqlalchemy import Column, Text, ForeignKey, Integer
from sqlalchemy.dialects.postgresql import UUID

from app.db.base import Base


class LLMNarrativeOptions(Base):

    __tablename__ = "llm_narrative_options"

    id = Column(Integer, primary_key=True, autoincrement=True)

    narrative_id = Column(
        UUID(as_uuid=True),
        ForeignKey("llm_narrative.id", ondelete="CASCADE"),
        primary_key=True
    )

    description = Column(Text)

    hp = Column(Integer)

    energy = Column(Integer)

    money = Column(Integer)
