from vlrdevapi.search import search_players
from vlrdevapi.players import profile
from vlrdevapi.teams import matches as team_matches

from backend.services.form import compute_form_score
from backend.services.valuation import calculate_transfer_value
from backend.services.team_tier import get_team_tier


# ----------------------------
# Helpers
# ----------------------------

def _get_latest_team_event(team_id: int | None) -> str | None:
    """
    Fetch last match and extract event name.
    This is the ONLY reliable signal for tier detection.
    """
    if not team_id:
        return None

    try:
        matches = team_matches(team_id)
        if not matches:
            return None

        latest = matches[0]

        # different API versions may store it differently
        if hasattr(latest, "event") and latest.event:
            return getattr(latest.event, "name", None)

        return getattr(latest, "event_name", None)

    except Exception:
        return None


def _get_team_info(player) -> tuple[str | None, int | None]:
    """
    Safely extract team name + team id.
    """
    if not player.current_teams:
        return None, None

    team = player.current_teams[0]

    return getattr(team, "name", None), getattr(team, "id", None)


def _tier_multiplier(tier: str) -> float:
    return {
        "tier_1": 1.25,
        "tier_2": 1.05,
        "tier_3": 1.00,
        "free_agent": 1.00,
    }.get(tier, 1.0)


# ----------------------------
# Main function (search)
# ----------------------------

def register_player_value(name: str):
    results = search_players(name)

    if not results:
        return {"error": "not found"}

    player = profile(results[0].player_id)

    performance = compute_form_score(player.player_id)

    team_name, team_id = _get_team_info(player)

    event_name = _get_latest_team_event(team_id)

    tier = get_team_tier(team_name, event_name)

    value = calculate_transfer_value(
        performance,
        _tier_multiplier(tier),
    )

    if tier == "tier_1":
        value *= 5

    return {
        "id": player.player_id,
        "handle": player.handle,
        "team": team_name,
        "tier": tier,
        "performance": performance,
        "market_value": value,
    }


# ----------------------------
# Main function (by ID)
# ----------------------------

def register_player_value_by_id(player_id: int):
    player = profile(player_id)

    if not player:
        return {"error": "not found"}

    performance = compute_form_score(player.player_id)

    team_name, team_id = _get_team_info(player)

    event_name = _get_latest_team_event(team_id)

    tier = get_team_tier(team_name, event_name)

    value = calculate_transfer_value(
        performance,
        _tier_multiplier(tier),
    )

    if tier == "tier_1":
        value *= 5

    return {
        "tier": tier,
        "performance": performance,
        "market_value": value,
    }