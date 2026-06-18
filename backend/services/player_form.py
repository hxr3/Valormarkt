from statistics import mean


def calculate_form(matches):

    if not matches:
        return {
            "form_score":0,
            "trend":"unknown"
        }


    ratings = []

    wins = 0

    games = 0



    for match in matches:


        rating = match.get(
            "rating",
            0
        )


        if rating:
            ratings.append(rating)



        if match.get("win"):
            wins += 1


        games += 1





    avg_rating = (
        mean(ratings)
        if ratings
        else 0
    )


    winrate = (
        wins / games
        if games
        else 0
    )




    score = (

        avg_rating * 50

        +

        winrate * 50

    )



    return {

        "form_score":
        round(score,2),


        "winrate":
        round(winrate*100,1),


        "avg_rating":
        round(avg_rating,2),



        "trend":
        (
            "rising"
            if score > 70
            else "stable"
        )

    }