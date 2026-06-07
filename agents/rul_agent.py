def predict_rul(probability):

    probability = int(
        probability.replace("%", "")
    )

    if probability >= 90:
        return "3 Days"

    elif probability >= 80:
        return "7 Days"

    elif probability >= 70:
        return "15 Days"

    elif probability >= 50:
        return "30 Days"

    return "60+ Days"