import os
import pandas as pd
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("data/raw/water_potability.csv")

# Features and target
X = df.drop("Sulfate", axis=1)
y = df["Sulfate"]

# Correct order
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create folder
data_path = os.path.join("raw", "data")
os.makedirs(data_path, exist_ok=True)

# Save files
X_train.to_csv(os.path.join(data_path, "x_train.csv"), index=False)
X_test.to_csv(os.path.join(data_path, "x_test.csv"), index=False)
y_train.to_frame().to_csv(os.path.join(data_path, "y_train.csv"), index=False)
y_test.to_frame().to_csv(os.path.join(data_path, "y_test.csv"), index=False)

print("Data collection completed successfully!")



