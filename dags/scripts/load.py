import pandas as pd
import psycopg2

def load():

    df = pd.read_csv("/opt/airflow/data/clean_data.csv")

    conn = psycopg2.connect(
        host="postgres",
        database="etl_db",
        user="airflow",
        password="airflow"
    )

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS repositories (
            id SERIAL PRIMARY KEY,
            name TEXT,
            stars INT,
            forks INT,
            language TEXT
        )
    """)

    for _, row in df.iterrows():

        cur.execute(
            """
            INSERT INTO repositories (name, stars, forks, language)
            VALUES (%s,%s,%s,%s)
            """,
            (row["name"], row["stars"], row["forks"], row["language"])
        )

    conn.commit()
    cur.close()
    conn.close()

    print("Load complete")