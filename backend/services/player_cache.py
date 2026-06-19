from backend.db.database import SessionLocal
from backend.db.models import Player


def get_cached_player(player_id):

    db = SessionLocal()

    try:

        player = (
            db.query(Player)
            .filter(
                Player.vlr_id == player_id
            )
            .first()
        )

        return player


    finally:

        db.close()



def save_player(data):

    db = SessionLocal()

    try:

        existing = (
            db.query(Player)
            .filter(
                Player.vlr_id == data["vlr_id"]
            )
            .first()
        )


        if existing:

            existing.ign = data["ign"]
            existing.real_name = data["real_name"]
            existing.country = data["country"]
            existing.current_team = data["team"]
            existing.valuation = data["valuation"]


        else:

            player = Player(

                vlr_id=data["vlr_id"],

                ign=data["ign"],

                real_name=data["real_name"],

                country=data["country"],

                current_team=data["team"],

                valuation=data["valuation"]

            )

            db.add(player)



        db.commit()


    finally:

        db.close()  