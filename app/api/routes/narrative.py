from fastapi import APIRouter, HTTPException, status
from app.schemas.player import Player, PlayerCreate
from app.schemas.llm_response import LlmResponse
from app.services.narrative_service import NarrativeService

router = APIRouter(
    prefix="/narrative",
    tags=["Narrative"]
)

service = NarrativeService()

@router.get("/player/{username}", response_model=Player)
def get_player(username: str):
    
    player = service.get_player(username)
    
    if player is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"El jugador con el username '{username}' no existe en la base de datos."
        )
        
    return player


@router.post("/create_player/")
def create_user(player: PlayerCreate) -> Player:
    return service.create_player(player)


@router.post("/narrative/")
def get_narrative(player: Player):
    return service.get_narrative(player)


@router.post("/continue_narrative/")
def get_narrative(ll_response:LlmResponse):
    return service.build_narrative(ll_response)

@router.post("/story_milestones/")
def get_story_milestones(player: Player):
    return service.get_story_milestones(player)

@router.post("/status/")
def get_status(player: Player):
    return service.get_status(player)

@router.post("/category/")
def get_category():
    return service.get_category()

@router.post("/finish/")
def set_player_fin(player: Player):
    return service.set_player_fin(player)
