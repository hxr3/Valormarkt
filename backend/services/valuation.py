from vlrdevapi.players import matches, agent_stats



def compute_player_rating(player_id: int) -> float:
    """
    Builds player metric:
    - agent performance
    - recent match form
    """


    stats = agent_stats(player_id)


    if not stats:
        return 0.75



    weighted_sum = 0
    weight_total = 0


    for s in stats:

        if s.agent and s.rating is not None and s.usage_percent is not None:

            w = max(
                s.usage_percent,
                0.01
            )

            weighted_sum += s.rating * w

            weight_total += w



    agent_rating = (
        weighted_sum / weight_total
        if weight_total
        else 0.75
    )



    try:

        m = matches(
            player_id,
            limit=15
        )


        wins = sum(
            1
            for x in m
            if x.result and "win" in x.result.lower()
        )


        total = len(m)


        form = (
            wins / total
            if total
            else 0.5
        )


    except:

        form = 0.5



    final_rating = (
        agent_rating * 0.8
    ) + (
        form * 0.2
    )


    return round(
        final_rating,
        3
    )





def normalize_team(name: str) -> str:
    return name.strip().lower()



def is_tier_1_team(team_name: str | None) -> bool:

    if not team_name:
        return False


    tier_1_teams = [

        "LOUD",
        "Sentinels",
        "G2 Esports",
        "ENVY",
        "Team Heretics",
        "Team Vitality",
        "FNATIC",
        "FUT Esports",
        "Eternal Fire",
        "Karmine Corp",
        "BBL Esports",
        "GIANTX",
        "NAVI",
        "Gentle Mates",
        "Team Liquid",
        "Paper Rex",
        "NONGSHIM REDFORCE",
        "T1",
        "Kiwoom DRX",
        "GLOBAL ESPORTS",
        "FULL SENSE",
        "Rex Regum Qeon",
        "Gen.G",
        "DetonatioN FocusMe",
        "ZETA DIVISION",
        "VARREL",
        "Team Secret",
        "EDWARD Gaming",
        "Xi Lai Gaming",
        "Bilibili Gaming",
        "ALL GAMERS",
        "DRAGON RANGER GAMING",
        "TYLOO GAMING",
        "JD GAMING",
        "100 Thieves",
        "TITAN ESPORTS CLUB",
        "Trace Esports",
        "FunPlus Phoenix",
        "WOLVES ESPORTS",
        "NOVA ESPORTS",
        "MIBR"

    ]


    return any(
        team.lower() in team_name.lower()
        for team in tier_1_teams
    )



def is_contender(team_name: str | None) -> bool:


    if not team_name:
        return False


    contending_teams = [

        "G2 Esports",
        "FNATIC",
        "Team Heretics",
        "Team Vitality",
        "Gentle Mates",
        "Paper Rex",
        "Nongshim Redforce",
        "NRG",
        "MIBR",
        "LOUD",
        "T1",
        "Leviatan",
        "Gen.G",
        "Xi Lai Gaming",
        "EDward Gaming"

    ]


    return any(
        team.lower() in team_name.lower()
        for team in contending_teams
    )



def get_team_multiplier(team_name: str | None) -> float:


    if is_contender(team_name):

        return 1.5


    if is_tier_1_team(team_name):

        return 1.0


    return 0.4


    team = normalize_team(team_name)


    return any(
        t in team
        for t in contenders
    )




def calculate_transfer_value(
    rating: float,
    team_multiplier: float
) -> int:


    base = 100_000


    value = (
        base
        *
        (rating ** 2)
        *
        team_multiplier
    )


    return int(value)




def get_player_valuation(
    player_id: int,
    team_name: str | None = None
):


    rating = compute_player_rating(
        player_id
    )


    team_multiplier = get_team_multiplier(
        team_name
    )


    value = calculate_transfer_value(
        rating,
        team_multiplier
    )


    metric_score = round(
        rating * 100
    )


    return {

        "rating": rating,

        "metric_score": metric_score,

        "team_multiplier": team_multiplier,

        "value": value

    }