import requests
import json
import os

def extract():

    url = "https://api.github.com/search/repositories?q=stars:>50000"

    response = requests.get(url)

    data = response.json()

    os.makedirs("/opt/airflow/data", exist_ok=True)

    with open("/opt/airflow/data/raw_data.json", "w") as f:
        json.dump(data, f)

    print("Extract complete")

    return data