📊 Cricket Analytics Pipeline

An end-to-end cricket analytics platform that collects live match data, processes it using Python, stores it in Snowflake, applies a Machine Learning model to predict win probability, and visualizes insights in Power BI.

🚀 Project Overview

This project demonstrates how to build a modern data analytics pipeline combining:

API data ingestion

Data engineering

Machine learning prediction

Cloud data warehousing

Business intelligence dashboards

The system fetches cricket match data from an API, processes it into structured format, calculates match metrics, predicts win probability using an ML model, and displays the results in an interactive Power BI dashboard.

🏗️ Architecture
Cricket API
     │
     ▼
Python Data Pipeline
(fetch_api.py)
     │
     ▼
CSV Data Storage
(data/match_data.csv)
     │
     ▼
Machine Learning Model
(train_model.py / test_model.py)
     │
     ▼
Snowflake Data Warehouse
(MATCH_SUMMARY + MATCH_PREDICTIONS)
     │
     ▼
Power BI Dashboard
(Interactive Cricket Analytics)
⚙️ Technologies Used
Programming

Python

Data Engineering

Pandas

Requests

Machine Learning

Scikit-Learn

Joblib

Data Warehouse

Snowflake

Visualization

Power BI

Version Control

Git

GitHub

📁 Project Structure
cricket-analytics
│
├── data/
│   ├── match_data.csv
│   └── match_predictions.csv
│
├── ml/
│   ├── train_model.py
│   ├── test_model.py
│   └── win_predictor.pkl
│
├── scripts/
│   ├── fetch_api.py
│   └── load_to_snowflake.py
│
├── requirements.txt
└── README.md
📥 Data Ingestion

The script fetch_api.py collects live cricket match data from the Cricket API.

Example fields collected:

Match ID

Match Name

Match Type

Venue

Status

Innings

Runs

Wickets

Overs

Run Rate

Data is converted into structured format and stored in:

data/match_data.csv
🤖 Machine Learning Model

A Logistic Regression model is used to estimate the probability of winning a match.

Features Used

Runs

Wickets

Overs

Run Rate

Output
Win Probability (%)

Example:

India vs Australia
Win Probability: 73%

The trained model is saved as:

win_predictor.pkl
☁️ Snowflake Data Warehouse

The processed data is loaded into Snowflake tables.

Table: MATCH_SUMMARY

Stores match statistics.

Columns:

match_id

match_name

match_type

venue

status

inning

runs

wickets

overs

run_rate

load_timestamp

Table: MATCH_PREDICTIONS

Stores ML predictions.

Columns:

match_id

win_probability

📊 Power BI Dashboard

Power BI connects directly to Snowflake and visualizes match analytics.

Dashboard includes:

Key Metrics

Total Matches

Average Run Rate

Total Runs

Win Probability

Visualizations

Avg Run Rate by Match Type

Total Runs by Venue

Match Win Distribution

Win Probability Gauge

Example insights:

High scoring venues
Run rate trends
Match pressure analysis
Win probability prediction
🔄 Data Pipeline Workflow

Step 1 — Fetch API data

python scripts/fetch_api.py

Step 2 — Run ML prediction

python ml/test_model.py

Step 3 — Load data into Snowflake

python scripts/load_to_snowflake.py
📦 Installation

Clone the repository:

git clone https://github.com/yourusername/cricket-analytics.git

Navigate into the folder:

cd cricket-analytics

Install dependencies:

pip install -r requirements.txt
🔑 Environment Setup

Add your API key inside fetch_api.py:

API_KEY = "YOUR_API_KEY"

Snowflake connection is configured in:

scripts/load_to_snowflake.py
📈 Future Improvements

Possible improvements for this project:

Real-time data streaming

Better ML models (Random Forest / XGBoost)

Live dashboard refresh

Cloud deployment

Streamlit web app for predictions

Ball-by-ball match analytics

👨‍💻 Author

Vilas Bhaskar Pathade
B.Tech Information Technology Student
Interested in Data Analytics, Data Science, and AI/ML

⭐ If you like this project

Give it a star ⭐ on GitHub.
