from sqlalchemy import Column, ForeignKey, Integer, String, Boolean
from sqlalchemy.dialects.postgresql import UUID
from app.db.base import Base

class StoryMilestone(Base):
    __tablename__ = "story_milestones"

    id = Column(Integer, primary_key=True, autoincrement=True)
    player_id = Column(
        UUID(as_uuid=True), 
        ForeignKey("players.id", ondelete="CASCADE"), 
        nullable=False
    )
    milestone_name = Column(String(100), nullable=False)
    is_completed = Column(Boolean, default=False)
    money_required = Column(Integer, default=0)
    blocks_ending = Column(Boolean, default=True)

    