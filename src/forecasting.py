import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np
import os

# Ensure output folder exists
os.makedirs("outputs", exist_ok=True)


def train_model(df):

    # Features & target
    features = [
        "year", "month", "day", "day_of_week",
        "lag_1", "lag_7", "lag_14",
        "rolling_mean_7", "rolling_mean_14"
    ]

    X = df[features]
    y = df["sales"]

    # Train-test split (last 20% for testing)
    split_index = int(len(df) * 0.8)

    X_train, X_test = X[:split_index], X[split_index:]
    y_train, y_test = y[:split_index], y[split_index:]

    model = LinearRegression()
    model.fit(X_train, y_train)

    return model, X_test, y_test


def evaluate_model(model, X_test, y_test):

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))

    print(f"MAE: {mae:.2f}")
    print(f"RMSE: {rmse:.2f}")

    return predictions


def generate_forecast(df, model):

    features = [
        "year", "month", "day", "day_of_week",
        "lag_1", "lag_7", "lag_14",
        "rolling_mean_7", "rolling_mean_14"
    ]

    df["forecast"] = model.predict(df[features])

    df.to_csv("outputs/forecast.csv", index=False)

    return df