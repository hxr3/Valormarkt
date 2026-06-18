def adjust_value(
    base_value,
    form_score
):


    multiplier = 1



    if form_score >= 85:

        multiplier = 1.15


    elif form_score >=70:

        multiplier = 1.05


    elif form_score <50:

        multiplier = 0.85





    return round(
        base_value * multiplier
    )