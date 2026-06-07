import pandas as pd

def get_similar_cases(issue):

    df = pd.read_csv(
        "data/maintenance_history/history.csv"
    )

    matches = df[
        df["issue"].str.contains(
            issue,
            case=False,
            na=False
        )
    ]

    return matches.head(3)