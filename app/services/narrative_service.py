from __future__ import annotations
import json
import random
from collections import defaultdict
from fastapi.encoders import jsonable_encoder
from typing import Dict, List
from app.db.base import SessionLocal
from app.repositories.read_repository import ReadRepository
from app.repositories.insert_repository import InsertRepository
from app.repositories.update_repository import UpdateRepository
from app.models.player import Player
from app.models.physical_status import PhysicalStatus
from app.models.story_milestones import StoryMilestone
from app.models.llm_memory import LLMMemory
from app.models.llm_narrative import LLMNarrative
from app.models.llm_narrative_options import LLMNarrativeOptions
from app.models.npc import NPC
from app.models.social_relationship import SocialRelationship
from app.models.ai_logs import AILog
from app.models.category import Category
from app.schemas.physical_status import PhysicalStatus as PhysicalStatusShema
from app.schemas.story_milestones import StoryMilestone as StoryMilestoneShema
from app.schemas.player import Player as PlayerShema
from app.schemas.llm_response import LlmResponse
from app.schemas.llm_memory import LLMMemory as LLMMemoryShema
from app.api.routes.ai_router import AIRouter
from app.core.constants import MSG_LLM_001, MSG_LLM_002, STATUS_FALSE
from sqlalchemy.dialects.postgresql import UUID

class NarrativeService:

    def __init__(self):
        self.session = SessionLocal()
        self.read_repository = ReadRepository(self.session)
        self.insert_repository = InsertRepository(self.session)
        self.update_repository = UpdateRepository(self.session)


    def get_player(self, user_name:str) -> Player | None:
        player:Player = self.read_repository.get_player_by_user_name(user_name)
        if ( player is None ) :
            return None
    
        return player
    
    def get_status(self, player: PlayerShema):
        _player:Player = self.read_repository.get_player_by_id(player.id)
        physical_status:PhysicalStatus = self.read_repository.get_physical_status(player.id)
        story_milestones:List[StoryMilestone] = self.get_story_milestones(player)
        status:dict = {}
        status["final_goal"]= _player.final_goal
        status["money"] = _player.money
        status["energy"] = physical_status.energy
        status["hp"] = physical_status.hp
        status["is_sick"] = physical_status.is_sick
        status["story_milestone"] = story_milestones

        return status
    
    def get_category(self):
        categories:List[Category] = self.read_repository.get_category_all()        
        category_type:{str, Category} = { c.type: c for c in categories }

        categories_dict = defaultdict(list)

        for cat in categories:
            if cat.parent_type is not None:
                parent_cat = category_type.get(cat.parent_type)
                if parent_cat:
                    categories_dict[parent_cat].append(cat)
            else:
                if cat not in categories_dict:
                    categories_dict[cat] = []

        respuesta_serializable = []

        for parent, children in categories_dict.items():
            respuesta_serializable.append({
                "parent": parent,   
                "children": children 
            })
            
        return respuesta_serializable


    def create_player(self, player:PlayerShema) -> Player:
        try:
            physical_status = PhysicalStatusShema(
                hp=100,
                energy=100,
                is_sick=False
            )

            player_model = Player(**player.model_dump())
            self.insert_repository.create_player(player_model)
            self.session.refresh(player_model)

            category:Category = self.read_repository.get_category(player.category_id)

            llm_response:LlmResponse = self.__init_narative(player_model.id, player, physical_status, category)

            self.__create_physical_status(player_model.id, physical_status)
            self.__create_story_milestones(player_model.id, llm_response)
            self.__llm_memory(player_model.id, llm_response)

            self.update_repository.set_player_goal(player_model.id, llm_response.final_goal)

            self.session.commit()

            return player_model
            
        except Exception as e:
            self.session.rollback()
            print(f"Error detectado: {e}")
            raise e
 
    def get_narrative(self, player: PlayerShema) -> LlmResponse:
        llm_memory: LLMMemory = self.read_repository.get_llm_memory(player.id)
        llm_narrative_options:List[LLMNarrativeOptions] = self.read_repository.get_llm_narrative_options_all(llm_memory.narrative_id)

        options_list:List[dict] = [
            {k: v for k, v in opt.__dict__.items() if k != '_sa_instance_state'}
            for opt in llm_narrative_options
        ]

        if llm_memory == None:
            return None

        llm_response = LlmResponse(
            player_id= player.id,
            narrativa= llm_memory.narrative,
            opciones= options_list,
            contexto_resumen= "",
            reglas_del_mundo= "",            
            story_milestone=[]
        )
        return llm_response

    def build_narrative(self, ll_response:LlmResponse):
        llm_memory: LLMMemory = self.read_repository.get_llm_memory(ll_response.player_id)
        if llm_memory == None:
            return None
        
        option:dict = ll_response.opciones[0]
        description:str = option["description"]

        if description == None:
            return None

        data:dict =self.__llm_memory_narrative(ll_response, llm_memory, description)
        self.__build_narrative(ll_response.player_id, data, description)
        

    def get_story_milestones(self, player:PlayerShema)-> List[StoryMilestone]:
        story_milestones_list:List[StoryMilestone] = self.read_repository.get_story_milestones(player.id)
        return story_milestones_list

    def set_player_fin(self, player: PlayerShema):
        try:
            _player:Player = self.update_repository.set_player_fin(player.id, STATUS_FALSE)
            self.session.commit()

            return _player

        except Exception as e:
            self.session.rollback()
            print(f"Error detectado: {e}")
            raise e

    def __build_narrative(self, player_id:UUID, data:dict, description:str):
        try:
            status_dict:dict = data["status_dict"]
            llm_response: LlmResponse = data["llm_response"]

            llm_narrative:LLMNarrative = self.__llm_narrative(player_id, llm_response)

            self.update_repository.set_player(player_id, status_dict["money"], status_dict["current_luck"])
            self.update_repository.set_physical_status(player_id, status_dict["hp"], status_dict["energy"], status_dict["luck_debuff"], status_dict["is_sick"])
            self.update_repository.set_llm_memory(player_id, llm_narrative.id, llm_response.narrativa, llm_response.contexto_resumen, description)           

            
            self.__npcs(player_id, llm_response)
            self.__story_milestone(player_id, llm_response)

            self.session.commit()

        except Exception as e:
            self.session.rollback()
            print(f"Error detectado: {e}")
            raise e

    def __story_milestone(self, player_id:UUID, llm_response: LlmResponse):

        if llm_response.story_milestone is None:
            return

        for milestone_name in llm_response.story_milestone:
            story_milestones:StoryMilestone = self.read_repository.get_story_milestones_one(player_id, milestone_name)
            if story_milestones != None:
                self.update_repository.set_story_milestones(story_milestones.id, True)



    def __npcs(self, player_id:UUID, llm_response: LlmResponse):
        
        if llm_response.npc is None:
            return

        names:list[str] = [n["name"] for n in llm_response.npc]
        npc_list:List[NPC] = self.read_repository.get_npc_list(names)
        npc_dict:dict[str, NPC] = {}

        if npc_list is not None:
            npc_dict = {_npc.name:_npc for _npc in npc_list}

        for npc in llm_response.npc:

            if npc["name"] in npc_dict:

                _npc:NPC = npc_dict[npc["name"]]
                self.update_repository.set_social_relationship(player_id= player_id, 
                                                               npc_id=_npc.id, 
                                                               affection_level= npc["affection_level"], 
                                                               context_notes= npc["context_notes"])                
            else:
                npc_model:NPC = self.insert_repository.create_npc(NPC(
                    name= npc["name"],
                    occupation= npc["occupation"],
                    base_personality= npc["base_personality"]                
                ))
                self.session.refresh(npc_model)

                self.insert_repository.create_social_relationship(SocialRelationship(
                    player_id= player_id,
                    npc_id= npc_model.id,
                    affection_level= npc["affection_level"],
                    context_notes= npc["context_notes"],
                    is_acquainted= False
                ))




    def __llm_memory_narrative(self, ll_response:LlmResponse, llm_memory: LLMMemory, description:str) -> dict:
        
        player:Player = self.read_repository.get_player_by_id(ll_response.player_id)
        npc_list:List[NPC] = self.read_repository.get_npc(ll_response.player_id)        
        status_dict:dict = self.__build_physical_status(description, player)
        milestones:str = self.__get_milestones(ll_response.player_id)
        category:Category = self.read_repository.get_category(player.category_id)

        npc_list_encoded = jsonable_encoder(npc_list, exclude={"id"})

        prompt:str = MSG_LLM_002.format(name= player.name, 
                                  age= player.age, money= status_dict["money"], goal= player.final_goal, 
                                  hp= status_dict["hp"], energy= status_dict["energy"], is_sick= status_dict["is_sick"],
                                  milestones= milestones, contexto_resumen= llm_memory.narrative_summary,
                                  reglas_del_mundo= llm_memory.world_rules, opcion= description, options= json.dumps(llm_memory.options),
                                  npc= json.dumps(npc_list_encoded), history =category.description
                                  )  
        print(prompt)
        ai_router = AIRouter() 
        response = ai_router.generate(prompt, 0)

        json_limpio = response.replace("```json", "").replace("```", "").strip()
        print(json_limpio)

        self.insert_repository.create_ai_logs(AILog(player_id=ll_response.player_id, prompt=prompt, response= json_limpio))

        diccionario_datos = json.loads(json_limpio)        
        return {
            "status_dict": status_dict,
            "llm_response": LlmResponse(**diccionario_datos)
            }

    def __get_milestones(self, player_id:UUID):
        story_milestones:List[StoryMilestone] = self.read_repository.get_story_milestones(player_id) 

        if story_milestones == None:
            return ""
        
        milestones:list[str] = [m.milestone_name for m in story_milestones]
        return json.dumps(milestones)

    def __build_physical_status(self, description:str, player:Player) -> dict:
        physical_status: PhysicalStatus = self.read_repository.get_physical_status(player.id)
        llm_narrative_options:LLMNarrativeOptions = self.read_repository.get_llm_narrative_options(player.id, description)

        hp:int = self.__calculate_total(physical_status.hp, llm_narrative_options.hp)
        hp= 100 if hp >100 else hp
        hp= 0 if hp <0 else hp
        energy:int = self.__calculate_total(physical_status.energy, llm_narrative_options.energy)
        money:int = self.__calculate_total(player.money, llm_narrative_options.money)
        lucks:dict = self.__get_luck()
        is_sick:bool = self.__get_sick(energy, lucks["luck_debuff"], hp)      

        return {
            "hp":hp,
            "energy":energy,
            "money":money,
            "current_luck": lucks["current_luck"],
            "luck_debuff": lucks["luck_debuff"],
            "is_sick":is_sick
        }

    def __calculate_total(self, value_bd:int, value_change:int):
        return value_change + value_bd if value_change > 0 else value_bd - abs(value_change)



    def __get_sick(self, energy:int, luck_debuff:int, hp:int):
        energy_ran:int = self.__get_value_random(0, energy, 0)
        luck_debuff_ran:int = self.__get_value_random(0, luck_debuff, 0)

        if hp < 10:
            return True

        return luck_debuff_ran > energy_ran
        

    def __get_luck(self):
        current_luck:int = self.__get_value_random(0, 100, 0)

        if current_luck > 50:
            luck_debuff:int = self.__get_value_random(0, current_luck, 0)
        else :
            luck_debuff:int = self.__get_value_random(0, 100, 0)

        lucks:dict = {
            "current_luck": current_luck,
            "luck_debuff": luck_debuff
        }

        return lucks
             

    def __get_value_random(self, min:int, max:int, value:int):
        aux:int = abs(max)
        ran:int = int( random.randint(min, aux) )
        if value == 0:
            return ran
        return ran + value if max > 0 else value - ran



    def __llm_memory(self, player_id:UUID, llm_response: LlmResponse):
        
        options:list = []
        
        llm_narrative:LLMNarrative = self.__llm_narrative(player_id, llm_response)
        llm_memory_model = LLMMemory(
            player_id = player_id, 
            narrative_id= llm_narrative.id,
            narrative = llm_response.narrativa,
            options = options,
            narrative_summary=llm_response.contexto_resumen,
            world_rules=llm_response.reglas_del_mundo
            )
        self.insert_repository.create_llm_memory(llm_memory_model)
        


    def __llm_narrative(self, player_id:UUID, llm_response: LlmResponse) -> LLMNarrative:
        llm_narrative:LLMNarrative = self.insert_repository.create_llm_narrative(LLMNarrative(player_id=player_id, narrative=llm_response.narrativa))
        self.session.refresh(llm_narrative)

        for option in llm_response.opciones:
            self.insert_repository.create_llm_narrative_options(LLMNarrativeOptions(
                narrative_id=llm_narrative.id,
                description= option["description"],
                hp= option["hp"],
                energy= option["energy"],
                money= option["money"],
            ))
        return llm_narrative

    def __create_physical_status(self, player_id:UUID, physical_status: PhysicalStatusShema) -> PhysicalStatus:        
        physical_status_model = PhysicalStatus(**physical_status.model_dump())
        physical_status_model.player_id = player_id
        self.insert_repository.create_physical_status(physical_status_model)
        return physical_status_model


    def __create_story_milestones(self, player_id:UUID,  llm_response: LlmResponse):

        for milestone_name in llm_response.story_milestone:
            story_milestone = StoryMilestoneShema(milestone_name = milestone_name, is_completed = False)
            
            story_milestone_model = StoryMilestone(**story_milestone.model_dump())
            story_milestone_model.player_id = player_id
            self.insert_repository.create_story_milestones(story_milestone_model)


    def __init_narative(self, player_id:UUID, player:PlayerShema, physical_status: PhysicalStatusShema, category:Category) -> LlmResponse:
        prompt = MSG_LLM_001.format(name= player.name, age= player.age, money= player.money, goal= player.final_goal, 
                                   hp= physical_status.hp, energy= physical_status.energy, is_sick= physical_status.is_sick, history= category.description)       
        print(prompt)
        ai_router = AIRouter() 
        response = ai_router.generate(prompt, 0)
        
        json_limpio = response.replace("```json", "").replace("```", "").strip()

        print(json_limpio)

        self.insert_repository.create_ai_logs(AILog(player_id=player_id, prompt=prompt, response= json_limpio))

        diccionario_datos = json.loads(json_limpio)        
        return LlmResponse(**diccionario_datos)
        
