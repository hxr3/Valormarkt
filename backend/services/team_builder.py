from vlrdevapi.search import search_players
from vlrdevapi.players import profile, agent_stats

from backend.services.valuation import get_player_valuation
from backend.db.models import TeamRosterPlayer, TeamRoster

from sqlalchemy.orm import Session


MAX_PLAYERS = 5
MAX_BUDGET = 500000
MAX_AVERAGE_RATING = 1.00
MAX_TIER_2_PLAYERS = 2


class TeamBuilder:


    def add_player(
        self,
        db: Session,
        roster_id: int,
        player_name: str,
        role: str
    ):

        current_players = db.query(
            TeamRosterPlayer
        ).filter(
            TeamRosterPlayer.roster_id == roster_id
        ).count()


        if current_players >= MAX_PLAYERS:
            return {
                "error": "Roster is full. Maximum 5 players."
            }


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


        value = valuation["value"]



        existing_value = db.query(
            TeamRosterPlayer.valuation
        ).filter(
            TeamRosterPlayer.roster_id == roster_id
        ).all()



        total_value = sum(
            p[0]
            for p in existing_value
            if p[0]
        )



        if total_value + value > MAX_BUDGET:

            return {
                "error": "Over budget",
                "current_budget": total_value,
                "player_value": value,
                "cap": MAX_BUDGET
            }




        tier = valuation.get("tier")



        if tier == "tier_2":

            tier2_players = 0


            existing_players = db.query(
                TeamRosterPlayer
            ).filter(
                TeamRosterPlayer.roster_id == roster_id
            ).all()



            for existing in existing_players:

                existing_data = get_player_valuation(
                    existing.player_id,
                    None
                )


                if existing_data.get("tier") == "tier_2":
                    tier2_players += 1



            if tier2_players >= MAX_TIER_2_PLAYERS:

                return {
                    "error": "Maximum of 2 Tier 2 players allowed"
                }




        role_count = db.query(
            TeamRosterPlayer
        ).filter(
            TeamRosterPlayer.roster_id == roster_id,
            TeamRosterPlayer.role == role
        ).count()



        if role_count >= 2:

            return {
                "error": f"Maximum 2 players with role {role}"
            }




        roster_player = TeamRosterPlayer(
            roster_id=roster_id,
            player_id=vlr_player.player_id,
            valuation=value,
            role=role
        )


        db.add(roster_player)

        db.commit()

        db.refresh(roster_player)



        return {

            "success": True,

            "player": player_name,

            "team": current_team,

            "role": role,

            "rating": valuation["rating"],

            "value": value,

            "budget_remaining": MAX_BUDGET - (total_value + value)

        }





    def get_roster(
        self,
        db: Session,
        roster_id: int
    ):


        players = db.query(
            TeamRosterPlayer
        ).filter(
            TeamRosterPlayer.roster_id == roster_id
        ).all()



        result = []



        for p in players:


            player_data = profile(
                p.player_id
            )



            result.append({

                "player_id": p.player_id,

                "name": player_data.handle,

                "real_name": player_data.real_name,

                "team": (
                    player_data.current_teams[0].name
                    if player_data.current_teams
                    else None
                ),

                "role": p.role,

                "valuation": p.valuation

            })



        return result





    def update_role(
        self,
        db: Session,
        roster_id: int,
        player_id: int,
        role: str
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




        player.role = role


        db.commit()

        db.refresh(player)



        return {

            "success": True,

            "player_id": player_id,

            "role": role

        }





    def remove_player(
        self,
        db: Session,
        roster_id: int,
        player_id: int
    ):


        player = db.query(
            TeamRosterPlayer
        ).filter(
            TeamRosterPlayer.roster_id == roster_id,
            TeamRosterPlayer.player_id == player_id
        ).first()



        if not player:

            return {
                "error": "Player not found"
            }




        db.delete(player)

        db.commit()



        return {

            "success": True,

            "removed": player_id

        }





    def delete_roster(
        self,
        db: Session,
        roster_id: int
    ):


        roster = db.query(
            TeamRoster
        ).filter(
            TeamRoster.id == roster_id
        ).first()



        if not roster:

            return {
                "error": "Roster not found"
            }



        db.delete(roster)

        db.commit()



        return {

            "success": True,

            "deleted_roster": roster_id

        }





    def analysis(
        self,
        db: Session,
        roster_id: int
    ):

        ROLE_MAP = {

            "jett": "duelist",
            "neon": "duelist",
            "raze": "duelist",
            "yoru": "duelist",
            "phoenix": "duelist",
            "iso": "duelist",
            "waylay": "duelist",

            "omen": "smoke",
            "brimstone": "smoke",
            "viper": "smoke",
            "astra": "smoke",
            "harbor": "smoke",
            "clove": "smoke",

            "killjoy": "sentinel",
            "cypher": "sentinel",
            "sage": "sentinel",
            "chamber": "sentinel",
            "vyse": "sentinel",

            "sova": "initiator",
            "fade": "initiator",
            "skye": "initiator",
            "breach": "initiator",
            "gekko": "initiator",
            "kayo": "initiator"

        }



        players = db.query(
            TeamRosterPlayer
        ).filter(
            TeamRosterPlayer.roster_id == roster_id
        ).all()



        if not players:

            return {
                "error": "Roster is empty"
            }




        total_value = sum(
            p.valuation
            for p in players
            if p.valuation
        )


        ratings = []

        tier2_count = 0

        manual_roles = {}

        agent_roles = {}



        for p in players:


            data = get_player_valuation(
                p.player_id,
                None
            )


            ratings.append(
                data.get("rating",0)
            )


            if data.get("tier") == "tier_2":

                tier2_count += 1



            if p.role:

                manual_roles[p.role] = manual_roles.get(
                    p.role,
                    0
                ) + 1



            stats = agent_stats(
                p.player_id,
                timespan="all"
            )



            agents = []


            for stat in stats:

                if stat.agent and stat.agent.lower() != "all":

                    agents.append({

                        "agent": stat.agent.lower(),

                        "usage": stat.usage_count or 0

                    })



            agents = sorted(
                agents,
                key=lambda x: x["usage"],
                reverse=True
            )[:2]



            chosen_role = None



            for agent in agents:

                role = ROLE_MAP.get(
                    agent["agent"]
                )

                if role:

                    if agent_roles.get(role,0) < 2:

                        chosen_role = role

                        break



            if chosen_role:

                agent_roles[chosen_role] = agent_roles.get(
                    chosen_role,
                    0
                ) + 1





        raw_rating = sum(ratings) / len(ratings)


        tier2_penalty = tier2_count * 0.10


        composition_penalty = 0



        if agent_roles.get("duelist",0) > 2:

            composition_penalty += 0.05


        if agent_roles.get("smoke",0) == 0:

            composition_penalty += 0.05




        final_rating = (
            raw_rating
            - tier2_penalty
            - composition_penalty
        )



        if final_rating > MAX_AVERAGE_RATING:

            final_rating = MAX_AVERAGE_RATING



        if final_rating < 0:

            final_rating = 0




        return {

            "players": len(players),

            "budget_used": total_value,

            "budget_remaining": MAX_BUDGET-total_value,

            "tier_2_players": tier2_count,

            "manual_roles": manual_roles,

            "agent_roles": agent_roles,

            "raw_rating": round(raw_rating,3),

            "tier_2_penalty": round(tier2_penalty,3),

            "composition_penalty": round(composition_penalty,3),

            "team_rating": round(final_rating,3)

        }