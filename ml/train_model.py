import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
df = pd.read_csv("data/match_data.csv")

# Create dummy result column (for demo purpose)
# 1 = Win (runs > 150), 0 = Loss (runs <= 150)
df['result'] = df['runs'].apply(lambda x: 1 if x > 150 else 0)

# Features
X = df[['runs', 'wickets', 'overs', 'run_rate']]
y = df['result']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Logistic Regression
model = LogisticRegression()
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", accuracy)

# Save model
joblib.dump(model, "ml/win_predictor.pkl")

print("Model Saved Successfully!")