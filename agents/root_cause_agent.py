import pandas as pd

def find_root_cause(issue):

    try:
        df = pd.read_csv("data/maintenance_history/history.csv")

        match = df[df["issue"].str.lower() == issue.lower()]

        if not match.empty:
            return {
                "root_cause": match.iloc[0]["root_cause"],
                "action": match.iloc[0]["action"]
            }

    except:
        pass

    return {
        "root_cause": "Unknown",
        "action": "Manual inspection required"
    }