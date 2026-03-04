import requests
import pandas as pd
import os

API_KEY = "c3dcc266-4c34-4fdd-94ae-b563efd626ff"

url = f"https://api.cricapi.com/v1/currentMatches?apikey={API_KEY}"
response = requests.get(url)
data = response.json()

if data['status'] != "success":
    print("API request failed")
    exit()

matches = data['data']
structured_data = []

for match in matches:
    match_id = match.get('id')
    match_name = match.get('name')
    match_type = match.get('matchType')
    venue = match.get('venue')
    status = match.get('status')

    if 'score' in match:
        for inning in match['score']:
            structured_data.append({
                "match_id": match_id,
                "match_name": match_name,
                "match_type": match_type,
                "venue": venue,
                "status": status,
                "inning": inning.get('inning'),
                "runs": inning.get('r'),
                "wickets": inning.get('w'),
                "overs": inning.get('o')
            })

df = pd.DataFrame(structured_data)

# Safe Run Rate Calculation
df['run_rate'] = df.apply(
    lambda row: row['runs'] / row['overs'] if row['overs'] != 0 else 0,
    axis=1
)

print(df[['match_name','inning','runs','overs','run_rate']].head())

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

df.to_csv("data/match_data.csv", index=False)

print("\nAverage Run Rate by Match Type:")
print(df.groupby("match_type")['run_rate'].mean())

print("\nFull Data Preview:")
print(df.head())
