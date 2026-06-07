def analyze_incident(query):

    query = query.lower()

    if "vibration" in query:
        return {
            "issue": "High Vibration",
            "risk": "High"
        }

    elif "temperature" in query:
        return {
            "issue": "High Temperature",
            "risk": "Medium"
        }

    elif "noise" in query:
        return {
            "issue": "Abnormal Noise",
            "risk": "Medium"
        }

    return {
        "issue": "Unknown",
        "risk": "Low"
    }