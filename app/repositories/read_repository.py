from __future__ import annotations
from sqlalchemy.orm import Session
from sqlalchemy.dialects.postgresql import UUID  # El tipo de dato específico de Postgres
from app.models.player import Player
from app.models.llm_memory import LLMMemory
from app.models.story_milestones import StoryMilestone
from app.models.llm_narrative import LLMNarrative
from app.models.llm_narrative_options import LLMNarrativeOptions
from app.models.physical_status import PhysicalStatus
from app.models.social_relationship import SocialRelationship
from app.models.npc import NPC
from app.models.category import Category
from typing import List

class ReadRepository:

    def __init__(self, session: Session):
        self.session = session

    def get_player_by_id(self, player_id:UUID)-> Player | None:
        return self.session.query(Player).filter(Player.id == player_id, Player.status == '1').first()

    def get_player_by_user_name(self, user_name: str)-> Player | None:
        return self.session.query(Player).filter(Player.user_name == user_name, Player.status == '1').first()
    
    def get_llm_memory(self, player_id:UUID)-> LLMMemory | None:
        return self.session.query(LLMMemory).filter(LLMMemory.player_id == player_id).first()
    
    def get_story_milestones(self, player_id:UUID)-> List[StoryMilestone] | None:
        return self.session.query(StoryMilestone).filter(StoryMilestone.player_id == player_id).all()
    
    def get_llm_narrative_options(self, player_id:UUID, description:str)->LLMNarrativeOptions:
        return self.session.query(LLMNarrativeOptions)\
            .join(LLMNarrative, LLMNarrative.id == LLMNarrativeOptions.narrative_id)\
            .filter(LLMNarrative.player_id == player_id, LLMNarrativeOptions.description == description).first()
    
    def get_physical_status(self, player_id:UUID):
        return self.session.query(PhysicalStatus).filter(PhysicalStatus.player_id == player_id).first()
    
    def get_npc(self, player_id:UUID)-> List[NPC]:
        return self.session.query(NPC)\
        .join(SocialRelationship, SocialRelationship.npc_id == NPC.id)\
        .filter(SocialRelationship.player_id == player_id).all()
    
    def get_llm_narrative_options_all(self, narrative_id:UUID)->List[LLMNarrativeOptions]:
        return self.session.query(LLMNarrativeOptions)\
            .filter(LLMNarrativeOptions.narrative_id == narrative_id).all()
    
    def get_story_milestones_one(self, player_id:UUID, milestone_name:str)-> List[StoryMilestone] | None:
        return self.session.query(StoryMilestone).filter(StoryMilestone.player_id == player_id, StoryMilestone.milestone_name == milestone_name).first()

    def get_npc_list(self, npc_names:List[str])-> List[NPC]:
            return self.session.query(NPC)\
            .filter(NPC.name.in_(npc_names)).all()
    
    def get_category_all(self)->List[Category]:
        return self.session.query(Category).all()
    
    def get_category(self, id:int)-> Category | None:
        return self.session.query(Category).filter(Category.id == id).first()