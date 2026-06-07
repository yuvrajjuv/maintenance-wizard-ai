def get_priority(probability):

    probability = int(
        probability.replace("%", "")
    )

    if probability >= 90:
        return "P1 - Critical"

    elif probability >= 70:
        return "P2 - High"

    elif probability >= 50:
        return "P3 - Medium"

    return "P4 - Low"