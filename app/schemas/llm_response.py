from pydantic import BaseModel
from typing import List, Dict
from uuid import UUID 


class LlmResponse(BaseModel):
    player_id: UUID=None
    narrativa: str
    contexto_resumen: str=None
    reglas_del_mundo: str=None
    final_goal: str=None
    opciones:List[dict]
    story_milestone:List[str]=None
    npc:List[dict]=None

