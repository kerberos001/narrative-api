from pydantic import BaseModel, ConfigDict


class StoryMilestone(BaseModel):
    milestone_name: str
    is_completed: bool
    
    model_config = ConfigDict(from_attributes=True)