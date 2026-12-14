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
        f"BLS data request failed: {result.get('message')}"
    )

records = []

for item in result["Results"]["series"]:
    series_id = item["seriesID"]

    for observation in item["data"]:
        period = observation["period"]

        # Only include monthly data
        if period.startswith("M") and period != "M13":
            records.append({
                "date": (
                    f"{observation['year']}-"
                    f"{period[1:]}-01"
                ),
                "indicator": series[series_id],
                "value": float(
                    observation["value"].replace(",", "")
                )
            })

df = pd.DataFrame(records)

if df.empty:
    raise ValueError("No observations were downloaded.")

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
print("Total rows:", len(df))
print("Latest month:", df["date"].max().date())
print("Saved to:", file_path)

