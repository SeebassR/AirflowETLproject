import json
import pandas as pd

def transform():

    with open("/opt/airflow/data/raw_data.json") as f:
        data = json.load(f)

    repos = data["items"]

    rows = []

    for repo in repos:
        rows.append({
            "name": repo["name"],
            "stars": repo["stargazers_count"],
            "forks": repo["forks_count"],
            "language": repo["language"]
        })

    df = pd.DataFrame(rows)

    df.to_csv("/opt/airflow/data/clean_data.csv", index=False)

    print("Transform complete")

    return df