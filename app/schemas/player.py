from pydantic import BaseModel, ConfigDict
from uuid import UUID 
from typing import Optional

class Player(BaseModel):
    id: UUID=None
    name: str
    user_name: str
    age: int
    money: int
    final_goal: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class PlayerCreate(BaseModel):
    name: str
    user_name: str
    age: int
    money: int = 0                  
    final_goal: Optional[str] = None