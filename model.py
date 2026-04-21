import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
df = pd.read_csv("data.csv")

# Features & target
X = df.drop("safe", axis=1)
y = df["safe"]

# Train model
model = RandomForestClassifier(n_estimators=100, max_depth=5)
model.fit(X, y)

# Save model
pickle.dump(model, open("model.pkl", "wb"))

print("Model trained with location data!")