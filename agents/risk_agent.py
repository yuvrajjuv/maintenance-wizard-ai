def predict_failure(issue):

    issue = issue.lower()

    if "vibration" in issue:
        return {
            "probability": "92%",
            "severity": "Critical"
        }

    elif "temperature" in issue:
        return {
            "probability": "78%",
            "severity": "High"
        }

    elif "pressure" in issue:
        return {
            "probability": "65%",
            "severity": "Medium"
        }

    return {
        "probability": "40%",
        "severity": "Low"
    }