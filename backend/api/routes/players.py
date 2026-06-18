from fastapi import APIRouter

from backend.services.player_sync import sync_player
from backend.db.database import SessionLocal
from backend.db.models import Player


router = APIRouter(
    prefix="/team_builder/players",
    tags=["Players"]
)



@router.get("/{name}")
def get_player(name: str):

    return sync_player(name)



@router.get("/")
def get_all_players():

    db = SessionLocal()

    try:

        players = db.query(Player).all()


        return [

            {
                "id": p.id,
                "vlr_id": p.vlr_id,
                "player": p.ign,
                "team": p.current_team,
                "rating": p.rating,
                "metric_score": p.metric_score,
                "value": p.valuation,
                "multiplier": p.team_multiplier

            }

            for p in players

        ]


    finally:

        db.close()