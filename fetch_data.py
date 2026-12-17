
from pathlib import Path
import pandas as pd
import requests

# API settings
URL = "https://api.github.com/orgs/python/repos"
PARAMS = {"per_page": 100}
RECORDS_KEY = None

RENAME = {
    "stargazers_count": "stars",
    "open_issues_count": "issues"
}

KEEP = ["name", "language", "stars", "forks",
        "issues", "size", "created_at", "updated_at"]

MUST_HAVE = ["name", "stars"]

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"


# Get data from the API
def get_data(url, params):
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


# Convert JSON into a pandas table
def make_table(data, records_key):
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")


# Clean the table
def tidy_data(df):
    df = df.rename(columns=RENAME)
    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)
    return df


# Save the data as a CSV file
def save_data(df, path):
    path.parent.mkdir(exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


if __name__ == "__main__":
    data = get_data(URL, PARAMS)

    if data is not None:
        table = make_table(data, RECORDS_KEY)
        table = tidy_data(table)
        print(table.head())
        save_data(table, RAW_FILE)