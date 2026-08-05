import os
import pandas as pd

# Load data
x_train = pd.read_csv("data/raw/x_train.csv")
x_test = pd.read_csv("data/raw/x_test.csv")
y_train = pd.read_csv("data/raw/y_train.csv")
y_test = pd.read_csv("data/raw/y_test.csv")

def fill_missing(df):
    for col in df.columns:
        if df[col].isnull().sum() > 0:
            df[col] = df[col].fillna(df[col].mean())
    return df

x_train = fill_missing(x_train)
x_test = fill_missing(x_test)

# Ensure y is 1D (not a single-column DataFrame)
y_train = y_train.squeeze()
y_test = y_test.squeeze()

# Create folder
os.makedirs("data/processed", exist_ok=True)

# Save processed files
x_train.to_csv("data/processed/x_train.csv", index=False)
x_test.to_csv("data/processed/x_test.csv", index=False)
y_train.to_csv("data/processed/y_train.csv", index=False)
y_test.to_csv("data/processed/y_test.csv", index=False)

print("Preprocessing completed.")


