import requests
import pandas as pd
from pathlib import Path
from datetime import datetime

series = {
    "CES0000000001": "Nonfarm Employment",
    "LNS14000000": "National Unemployment",
    "LNS14027659": "Less than High School",
    "LNS14027660": "High School",
    "LNS14027689": "Some College",
    "LNS14027662": "Bachelor's or Higher"
}

url = "https://api.bls.gov/publicAPI/v1/timeseries/data/"

payload = {
    "seriesid": list(series.keys()),
    "startyear": "2022",
    "endyear": str(datetime.now().year)
}

response = requests.post(url, json=payload, timeout=60)
response.raise_for_status()
result = response.json()

if result.get("status") != "REQUEST_SUCCEEDED":
    raise RuntimeError(
        f"BLS request failed: {result.get('message')}"
    )

records = []

for item in result["Results"]["series"]:
    series_id = item["seriesID"]

    for observation in item["data"]:
        period = observation["period"]
        value = observation["value"].replace(",", "").strip()

        if value in ["-", "", "N/A"]:
            continue

        if period.startswith("M") and period != "M13":
            try:
                records.append({
                    "date": f"{observation['year']}-{period[1:]}-01",
                    "indicator": series[series_id],
                    "value": float(value)
                })
            except ValueError:
                print("Skipping invalid value:", value)

df = pd.DataFrame(records)

if df.empty:
    raise ValueError("No valid data was downloaded.")

df["date"] = pd.to_datetime(df["date"])

Path("data").mkdir(exist_ok=True)

file_path = Path("data/employment_data.csv")

if file_path.exists():
    old_df = pd.read_csv(file_path, parse_dates=["date"])
    df = pd.concat([old_df, df], ignore_index=True)

df = df.drop_duplicates(
    subset=["date", "indicator"],
    keep="last"
)

df = df.sort_values(["date", "indicator"])

df.to_csv(file_path, index=False)

print("BLS data collected successfully!")
print("Total observations:", len(df))
print("Latest month:", df["date"].max().date())
print("Saved to:", file_path)
