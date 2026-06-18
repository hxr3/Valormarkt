from itertools import combinations


ROLES = [
    "Duelist",
    "Controller",
    "Initiator",
    "Sentinel",
    "Flex"
]


BUDGET = 500000



def player_score(player):

    value = player.get(
        "valuation",
        1
    )

    rating = player.get(
        "rating",
        50
    )


    if value <= 0:
        value = 1


    efficiency = rating / value


    return (
        rating * 0.7
        +
        efficiency * 100000 * 0.3
    )





def optimize_team(players):


    best = None
    best_score = 0



    for team in combinations(players,5):


        total_value=sum(
            p.get("valuation",0)
            for p in team
        )


        if total_value > BUDGET:
            continue



        roles=[
            p.get("role")
            for p in team
        ]



        role_score=len(
            set(roles)
        )



        score=sum(
            player_score(p)
            for p in team
        )


        score += role_score * 50



        if score > best_score:

            best_score=score
            best=team




    return {

        "rating":
        round(best_score,2),


        "budget":
        sum(
        p.get("valuation",0)
        for p in best
        ),


        "players":
        list(best)

    }