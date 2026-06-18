from vlrdevapi.search import search_players
from vlrdevapi.players import profile
from backend.db.database import SessionLocal
from backend.db.models import Player, PlayerSnapshot

def get_full_player(name: str):
    session = SessionLocal()

    try:
        results = search_players(name)
        if not results:
            return None

        player = profile(results[0].player_id)

        # CHECK EXISTING PLAYER
        db_player = session.query(Player).filter(Player.id == player.player_id).first()

        if db_player is None:
            db_player = Player(id=player.player_id)
            session.add(db_player)  # 🔥 IMPORTANT (must be added here)

        # UPDATE FIELDS
        db_player.ign = player.handle
        db_player.real_name = player.real_name
        db_player.country = player.country
        db_player.current_team = (
            player.current_teams[0].name if player.current_teams else None
        )

        # SNAPSHOT
        session.add(
            PlayerSnapshot(
                player_id=player.player_id,
                ign=player.handle,
                team=db_player.current_team,
                country=player.country
            )
        )

        session.commit()

        return player

    except Exception as e:
        session.rollback()
        print("DB ERROR:", e)
        raise

    finally:
        session.close()