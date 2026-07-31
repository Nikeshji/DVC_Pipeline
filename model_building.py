import os
import pickle
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from DVC_Pipeline import Y_train

# Load processed data



x_train = pd.read_csv("data/processed/x_train.csv")
y_train = pd.read_csv("data/processed/y_train.csv")

x_test = pd.read_csv("data/processed/x_test.csv")
y_test = pd.read_csv("data/processed/y_test.csv")

print("X_train:", x_train.shape)
print("Y_train:", y_train.shape)
print("X_test :", x_test.shape)
print("Y_test :", y_test.shape)

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
clf.fit(x_train, y_train)

model.fit(X_train, Y_train)

# Predict
pred = model.predict(X_test)

accuracy = accuracy_score(Y_test, pred)

print(f"Accuracy: {accuracy:.4f}")


# Save model
os.makedirs("models", exist_ok=True)

with open("models/model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully.")



