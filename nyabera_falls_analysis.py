"""
Identify the 25 drugs most frequently associated with patient falls
using the openFDA FAERS (adverse event) API.

Usage: python fda_falls.py
Output: prints a table and saves top25_falls.csv
"""

import requests
import pandas as pd

URL = "https://api.fda.gov/drug/event.json"
PARAMS = {
    # Adverse event reports where the reaction is "FALL"
    "search": 'patient.reaction.reactionmeddrapt:"FALL"',
    # Tally those reports by drug name
    "count": "patient.drug.medicinalproduct.exact",
    "limit": 25,
}


def fetch_top_drugs():
    r = requests.get(URL, params=PARAMS, timeout=30)
    r.raise_for_status()
    results = r.json()["results"]
    df = pd.DataFrame(results).rename(columns={"term": "drug", "count": "report_count"})
    df["drug"] = df["drug"].str.title()
    df.index = range(1, len(df) + 1)
    return df


if __name__ == "__main__":
    df = fetch_top_drugs()
    print(df.to_string())
    df.to_csv("top25_falls.csv", index_label="rank")
    print("\nSaved top25_falls.csv")
