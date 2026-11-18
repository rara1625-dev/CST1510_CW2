import requests
import pandas as pd
from pathlib import Path

URL = "https://disease.sh/v3/covid-19/countries"
PARAMS = {}
RECORDS_KEY = None

KEEP = [
    "country",
    "continent",
    "cases",
    "deaths",
    "recovered",
    "active",
    "critical",
    "population"
]

MUST_HAVE = ["country", "cases"]

def get_data(url, params):
    response = requests.get(url, params=params, timeout=20)
    response.raise_for_status()
    return response.json()

def make_table(data, records_key):
    records = data[records_key] if records_key else data
    return pd.json_normalize(records)

def tidy_data(df):
    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)
    return df

def save_data(df):
    path = Path("DATA/raw.csv")
    path.parent.mkdir(exist_ok=True)
    df.to_csv(path, index=False)
    print("Saved:", path)
    print("Rows:", len(df))

if __name__ == "__main__":
    data = get_data(URL, PARAMS)
    table = make_table(data, RECORDS_KEY)
    tidy = tidy_data(table)

    print(tidy.head())
    save_data(tidy)
