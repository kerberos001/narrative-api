from __future__ import annotations
from sqlalchemy.orm import Session
from sqlalchemy.dialects.postgresql import UUID  # El tipo de dato específico de Postgres
from app.models.player import Player
from app.models.physical_status import PhysicalStatus
from app.models.llm_memory import LLMMemory
from app.models.story_milestones import StoryMilestone

class UpdateRepository:
    

    def __init__(self, session: Session):
            self.session = session

    def set_player(self, player_id:UUID, money:str, current_luck:int)-> Player | None:
        player:Player = self.session.query(Player).filter(Player.id == player_id).first()
        if player == None:
            return None
        
        player.money = money
        player.current_luck = current_luck        
        
        return player


    def set_physical_status(self, player_id:UUID, hp:int, energy:int, luck_debuff:int, is_sick:bool) -> PhysicalStatus| None:
        physical_status:PhysicalStatus = self.session.query(PhysicalStatus).filter(PhysicalStatus.player_id == player_id).first()
        if physical_status == None:
            return None
        physical_status.hp = hp
        physical_status.energy = energy
        physical_status.luck_debuff = luck_debuff
        physical_status.is_sick = is_sick

        return physical_status


    def set_llm_memory(self, narrative_id:UUID, player_id:UUID, narrative:str, narrative_summary:str, option:str)-> LLMMemory | None:
        llm_memory:LLMMemory = self.session.query(LLMMemory).filter(LLMMemory.player_id == player_id).first()
        if llm_memory == None:
             return None
        
        llm_memory.narrative_id = narrative_id
        llm_memory.narrative = narrative
        llm_memory.narrative_summary = narrative_summary
        llm_memory.options.append(option)

        return llm_memory
    
    def set_story_milestones(self, id:int, is_completed:bool):
        story_milestones: StoryMilestone =self.session.query(StoryMilestone).filter(StoryMilestone.id == id).first()

        if story_milestones == None:
             return None
        story_milestones.is_completed = is_completed
        return story_milestones