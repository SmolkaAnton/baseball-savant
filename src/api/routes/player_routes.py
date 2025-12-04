from fastapi import APIRouter
from ..schemas.player import PlayerRequest, PlayerResponse
from ...ml.predict import predict_player_stats

router = APIRouter()

@router.post("/predict-player-stats", response_model=PlayerResponse)
def predict_stats(request: PlayerRequest):
    return predict_player_stats(request.player_id, request.start_year)
