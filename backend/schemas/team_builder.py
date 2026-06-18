from vlrdevapi.search import search_players
from vlrdevapi.players import profile

from backend.services.valuation import get_player_valuation
from backend.db.models import TeamRosterPlayer

from sqlalchemy.orm import Session



class TeamBuilder:



    def add_player(
        self,
        db: Session,
        roster_id: int,
        player_name: str,
    ):


        results = search_players(player_name)


        if not results:
            return {
                "error": "Player not found"
            }



        vlr_player = results[0]


        player = profile(
            vlr_player.player_id
        )


        current_team = None


        if player.current_teams:

            current_team = player.current_teams[0].name



        valuation = get_player_valuation(

            vlr_player.player_id,

            current_team

        )


        roster_player = TeamRosterPlayer(

            roster_id=roster_id,

            player_id=vlr_player.player_id,

            valuation=valuation["value"],

            role=None

        )


        db.add(roster_player)

        db.commit()

        db.refresh(roster_player)



        return {

            "success": True,

            "player": player_name,

            "team": current_team,

            "rating": valuation["rating"],

            "metric_score": valuation["metric_score"],

            "value": valuation["value"],

            "multiplier": valuation["team_multiplier"]

        }





    def get_roster(

        self,

        db: Session,

        roster_id: int,

    ):


        players = db.query(

            TeamRosterPlayer

        ).filter(

            TeamRosterPlayer.roster_id == roster_id

        ).all()



        return {

            "roster_id": roster_id,

            "players": [

                {

                    "player_id": p.player_id,

                    "value": p.valuation,

                    "role": p.role

                }

                for p in players

            ]

        }





    def remove_player(

        self,

        db: Session,

        roster_id: int,

        player_id: int,

    ):


        player = db.query(

            TeamRosterPlayer

        ).filter(

            TeamRosterPlayer.roster_id == roster_id,

            TeamRosterPlayer.player_id == player_id

        ).first()



        if not player:

            return {

                "error": "Player not found in roster"

            }



        db.delete(player)

        db.commit()



        return {

            "success": True,

            "removed_player": player_id

        }





    def analysis(

        self,

        db: Session,

        roster_id: int,

    ):



        players = db.query(

            TeamRosterPlayer

        ).filter(

            TeamRosterPlayer.roster_id == roster_id

        ).all()



        if not players:

            return {

                "error": "Roster empty"

            }



        total_value = sum(

            p.valuation

            for p in players

        )



        average_value = (

            total_value / len(players)

        )



        return {


            "roster_id": roster_id,


            "players": len(players),


            "total_value": total_value,


            "average_player_value": round(

                average_value

            ),


            "status": "Analyzed"

        }