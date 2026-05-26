from sqlalchemy.orm import Session

from app.models.player import Player
from app.models.physical_status import PhysicalStatus
from app.models.npc import NPC
from app.models.social_relationship import SocialRelationship
from app.models.story_milestones import StoryMilestone
from app.models.ai_logs import AILog
from app.models.llm_memory import LLMMemory
from app.models.llm_narrative import LLMNarrative
from app.models.llm_narrative_options import LLMNarrativeOptions

class InsertRepository:
    

    def __init__(self, session: Session):
            self.session = session

    def create_player(self, new_player: Player):
        print("create_player")
        self.session.add(new_player)
        self.session.flush()
        return new_player
    
    def create_physical_status(self, new_physical_status: PhysicalStatus):
        print("create_physical_status")
        self.session.add(new_physical_status)
        self.session.flush()
        return new_physical_status
    
    def create_npc(self, new_npc: NPC):
        print("create_npc")
        self.session.add(new_npc)
        self.session.flush()
        return new_npc
    
    def create_social_relationship(self, new_social_relationship: SocialRelationship):
        print("create_social_relationship")
        self.session.add(new_social_relationship)
        self.session.flush()
        return new_social_relationship
    
    def create_story_milestones(self, new_story_milestones: StoryMilestone):
        print("create_story_milestones")
        self.session.add(new_story_milestones)
        self.session.flush()
        return new_story_milestones

    def create_ai_logs(self, new_ai_logs: AILog):
        print("create_ai_logs")
        self.session.add(new_ai_logs)
        self.session.flush()
        return new_ai_logs
    
    def create_llm_memory(self, new_llm_memory: LLMMemory):
        print("create_llm_memory")
        self.session.add(new_llm_memory)
        self.session.flush()
        return new_llm_memory
    
    def create_llm_narrative(self, new_llm_narrative: LLMNarrative):
        print("create_llm_narrative")
        self.session.add(new_llm_narrative)
        self.session.flush()
        return new_llm_narrative
    
    def create_llm_narrative_options(self, new_llm_narrative_options: LLMNarrativeOptions):
        print("create_llm_narrative_options")
        self.session.add(new_llm_narrative_options)
        self.session.flush()
        return new_llm_narrative_options