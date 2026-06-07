def get_sop(issue):

    issue = issue.lower()

    if "vibration" in issue:
        with open("data/sop/fan_vibration.txt", "r") as f:
            return f.read()

    elif "temperature" in issue:
        with open("data/sop/high_temperature.txt", "r") as f:
            return f.read()

    elif "pressure" in issue:
        with open("data/sop/pressure_drop.txt", "r") as f:
            return f.read()

    return "No SOP found."