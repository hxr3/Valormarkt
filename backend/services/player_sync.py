from datetime import datetime

from vlrdevapi.search import search_players
from vlrdevapi.players import profile

from backend.db.models import Player
from backend.db.database import SessionLocal

from backend.services.valuation import get_player_valuation


def sync_player(player_name: str):

    db = SessionLocal()

    try:

        results = search_players(player_name)

        if not results:
            return {
                "error": "Player not found"
            }


        vlr_player = profile(
            results[0].player_id
        )


        handle = vlr_player.handle
        player_id = vlr_player.player_id


        # Get current team
        team_name = None

        if vlr_player.current_teams:
            team_name = vlr_player.current_teams[0].name



        # Calculate valuation
        valuation = get_player_valuation(
            player_id,
            team_name
        )



        # Check if exists
        player = (
            db.query(Player)
            .filter(
                Player.vlr_id == player_id
            )
            .first()
        )



        # Create new player
        if not player:


            player = Player(

                vlr_id=player_id,

                ign=handle,

                real_name=vlr_player.real_name,

                country=vlr_player.country,

                current_team=team_name,

                rating=valuation["rating"],

                metric_score=valuation["metric_score"],

                valuation=valuation["value"],

                team_multiplier=valuation["team_multiplier"],

                updated_at=datetime.utcnow()

            )


            db.add(player)



        else:


            player.ign = handle

            player.real_name = vlr_player.real_name

            player.country = vlr_player.country

            player.current_team = team_name

            player.rating = valuation["rating"]

            player.metric_score = valuation["metric_score"]

            player.valuation = valuation["value"]

            player.team_multiplier = valuation["team_multiplier"]

            player.updated_at = datetime.utcnow()



        db.commit()

        db.refresh(player)



        return {


            "success": True,

            "player": player.ign,

            "team": player.current_team,

            "rating": player.rating,

            "metric_score": player.metric_score,

            "value": player.valuation,

            "multiplier": player.team_multiplier

        }


    finally:

        db.close()