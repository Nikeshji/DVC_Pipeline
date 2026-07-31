import os
import pandas as pd
import numpy as np

x_train_data = pd.read_csv("raw/data/x_train.csv")
x_test_data = pd.read_csv("raw/data/x_test.csv")
y_train_data = pd.read_csv("raw/data/y_train.csv")
y_test_data = pd.read_csv("raw/data/y_test.csv")


def fill_missing_values(df):
    for column in df.columns:
        if df[column].isnull().sum() > 0:
            mean_value = df[column].mean()
            df[column] = df[column].fillna(mean_value)
    return df


x_train_data = fill_missing_values(x_train_data)
x_test_data = fill_missing_values(x_test_data)
y_train_data = fill_missing_values(y_train_data)
y_test_data = fill_missing_values(y_test_data)

processed_data_path = os.path.join("data", "processed")
os.makedirs(processed_data_path, exist_ok=True)

x_train_data.to_csv(os.path.join(processed_data_path, "x_train.csv"), index=False)
x_test_data.to_csv(os.path.join(processed_data_path, "x_test.csv"), index=False)
y_train_data.to_csv(os.path.join(processed_data_path, "y_train.csv"), index=False)
y_test_data.to_csv(os.path.join(processed_data_path, "y_test.csv"), index=False)

print("Preprocessing completed successfully!")


