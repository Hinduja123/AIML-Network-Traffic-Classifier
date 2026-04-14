import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# Create model folder if not exists
os.makedirs("model", exist_ok=True)

# Load dataset
df = pd.read_csv("data/dataset.csv")

print("Dataset preview:")
print(df.head())

# Convert protocol
df['protocol'] = df['protocol'].map({'TCP': 0, 'UDP': 1})

# Features & labels
X = df[['protocol', 'length', 'is_encrypted']]
y = df['label']

# Train model
model = RandomForestClassifier(n_estimators=50, random_state=42)
model.fit(X, y)

# Save model
joblib.dump(model, "model/model.pkl")

print("Model trained and saved!")