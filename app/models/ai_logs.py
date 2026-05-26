import uuid
from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from app.db.base import Base

class AILog(Base):
    __tablename__ = "ai_logs"

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )
    
    # Opcional: Relación con el jugador
    player_id = Column(
        UUID(as_uuid=True), 
        ForeignKey("players.id", ondelete="CASCADE"), 
        nullable=True
    )

    # Campos en formato JSONB
    prompt = Column(JSONB, nullable=False)
    response = Column(JSONB, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)