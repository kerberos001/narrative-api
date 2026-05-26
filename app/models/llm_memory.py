from __future__ import annotations
from typing import List
from sqlalchemy import Column, Text, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.ext.mutable import MutableList 

from app.db.base import Base


class LLMMemory(Base):

    __tablename__ = "llm_memory"

    player_id = Column(
        UUID(as_uuid=True),
        ForeignKey("players.id", ondelete="CASCADE"),
        primary_key=True
    )

    narrative_id = Column(
        UUID(as_uuid=True)
    )

    narrative = Column(Text)

    narrative_summary = Column(Text)

    world_rules = Column(Text)

    options: Mapped[List[str]] = mapped_column(MutableList.as_mutable(JSONB), default=list)
    
    recent_chat_window: Mapped[List[str]] = mapped_column(MutableList.as_mutable(JSONB), default=list)
