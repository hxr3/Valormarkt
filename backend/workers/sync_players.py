from backend.services.player_pipeline import get_full_player
from prisma import Prisma

db = Prisma()


def sync_player(name: str):
    db.connect()

    player = get_full_player(name)

    if not player:
        return None

    db.player.upsert(
        where={"id": player.player_id},
        data={
            "create": {
                "id": player.player_id,
                "ign": player.handle,
                "realName": player.real_name,
                "country": player.country,
                "team": player.current_teams[0].name if player.current_teams else None,
            },
            "update": {
                "ign": player.handle,
                "country": player.country,
            },
        },
    )

    db.disconnect()

    return player