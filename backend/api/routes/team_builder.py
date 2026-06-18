from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.db.dependencies import get_db
from backend.db.models import TeamRoster
from backend.services.team_builder import TeamBuilder


router = APIRouter(
    prefix="/team-builder",
    tags=["Team Builder"]
)


builder = TeamBuilder()



@router.post("/create")
def create_roster(
    db: Session = Depends(get_db)
):

    roster = TeamRoster(
        name="My Team"
    )


    db.add(roster)

    db.commit()

    db.refresh(roster)


    return {

        "id": roster.id,

        "name": roster.name

    }




@router.post("/add/{roster_id}/{player_name}")
def add_player(

    roster_id: int,

    player_name: str,

    role: str,

    db: Session = Depends(get_db)

):


    return builder.add_player(

        db=db,

        roster_id=roster_id,

        player_name=player_name,

        role=role

    )





@router.get("/roster/{roster_id}")
def get_roster(

    roster_id: int,

    db: Session = Depends(get_db)

):


    return builder.get_roster(

        db=db,

        roster_id=roster_id

    )





@router.delete("/remove/{roster_id}/{player_id}")
def remove_player(

    roster_id: int,

    player_id: int,

    db: Session = Depends(get_db)

):


    return builder.remove_player(

        db=db,

        roster_id=roster_id,

        player_id=player_id

    )





@router.get("/analysis/{roster_id}")
def analysis(

    roster_id: int,

    db: Session = Depends(get_db)

):


    return builder.analysis(

        db=db,

        roster_id=roster_id

    )

@router.delete("/delete/{roster_id}")
def delete_roster(

    roster_id: int,

    db: Session = Depends(get_db)

):

    return builder.delete_roster(

        db=db,

        roster_id=roster_id

    )