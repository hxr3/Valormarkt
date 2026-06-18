from vlrdevapi.players import agent_stats


def compute_form_score(player_id: int) -> float:
    """
    Returns normalized performance score (0.0 - 1.0)
    based on real agent performance + usage weight
    """

    stats = agent_stats(player_id)

    if not stats:
        return 0.5  # fallback neutral

    total_weight = 0
    weighted_score = 0

    for s in stats:
        if not s.agent or s.agent.lower() == "all":
            continue

        rating = getattr(s, "rating", None)
        usage = getattr(s, "usage_percent", None)

        if rating is None or usage is None:
            continue

        # normalize rating (VLR rating ~ 0.8–1.3 typical)
        normalized_rating = max(0, min((rating - 0.7) / 0.55, 1))

        weight = usage / 100

        weighted_score += normalized_rating * weight
        total_weight += weight

    if total_weight == 0:
        return 0.5

    return weighted_score / total_weight