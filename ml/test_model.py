import joblib
import pandas as pd
import numpy as np

# Load trained model
model = joblib.load("ml/win_predictor.pkl")

# Load real match data
df = pd.read_csv("data/match_data.csv")

# Select features (IMPORTANT: must match training features order)
X = df[["runs", "wickets", "overs", "run_rate"]]

# Generate probability
df["win_probability"] = model.predict_proba(X)[:, 1] * 100

# Keep required columns
final_df = df[[
    "match_id",
    "runs",
    "wickets",
    "overs",
    "run_rate",
    "win_probability"
]]

# Save predictions
final_df.to_csv("data/match_predictions.csv", index=False)

print("✅ Predictions generated successfully!")