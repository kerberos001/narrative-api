from pydantic import BaseModel, ConfigDict

class LLMMemory(BaseModel):
    narrative_summary: str
    
    model_config = ConfigDict(from_attributes=True)