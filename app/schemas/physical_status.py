from pydantic import BaseModel, ConfigDict


class PhysicalStatus(BaseModel):
    hp: int
    energy: int
    is_sick: bool
    

    model_config = ConfigDict(from_attributes=True)