import snowflake.connector
import pandas as pd

# -----------------------------
# CONNECT TO SNOWFLAKE
# -----------------------------
conn = snowflake.connector.connect(
    user='SHUBHAMPATHADE',
    password='Ironman3Ironman3',
    account='zv77706.ap-south-1.aws',
    warehouse='COMPUTE_WH',
    database='CRICKET_DB',
    schema='MATCH_SCHEMA'
)

cursor = conn.cursor()

# ==================================================
# 1️⃣ LOAD MATCH SUMMARY DATA
# ==================================================
df_summary = pd.read_csv("data/match_data.csv")

for index, row in df_summary.iterrows():
    insert_query = """
    INSERT INTO MATCH_SUMMARY 
    (match_id, match_name, match_type, venue, status, inning, runs, wickets, overs, run_rate)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    
    cursor.execute(insert_query, (
        row['match_id'],
        row['match_name'],
        row['match_type'],
        row['venue'],
        row['status'],
        row['inning'],
        row['runs'],
        row['wickets'],
        row['overs'],
        row['run_rate']
    ))

print("✅ Match Summary Loaded")


# ==================================================
# 2️⃣ LOAD ML PREDICTIONS
# ==================================================
df_pred = pd.read_csv("data/match_predictions.csv")

# Create table if not exists
cursor.execute("""
CREATE OR REPLACE TABLE MATCH_PREDICTIONS (
    match_id STRING,
    runs FLOAT,
    wickets INT,
    overs FLOAT,
    run_rate FLOAT,
    win_probability FLOAT
)
""")

for index, row in df_pred.iterrows():
    insert_query = """
    INSERT INTO MATCH_PREDICTIONS
    (match_id, runs, wickets, overs, run_rate, win_probability)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    
    cursor.execute(insert_query, (
        row['match_id'],
        row['runs'],
        row['wickets'],
        row['overs'],
        row['run_rate'],
        row['win_probability']
    ))

print("✅ ML Predictions Loaded")

# -----------------------------
conn.commit()
cursor.close()
conn.close()

print("🚀 All Data Successfully Loaded into Snowflake!")