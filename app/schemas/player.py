from pydantic import BaseModel, ConfigDict
from uuid import UUID 

class Player(BaseModel):
    id: UUID
    name: str
    user_name: str
    age: int
    money: int
    final_goal: str=None

    model_config = ConfigDict(from_attributes=True)