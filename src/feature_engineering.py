import pandas as pd

def create_features(df):

    # Sort data (VERY IMPORTANT)
    df = df.sort_values(by=["store", "product", "date"])

    # Time features
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["day"] = df["date"].dt.day
    df["day_of_week"] = df["date"].dt.weekday

    # Lag features
    df["lag_1"] = df.groupby(["store", "product"])["sales"].shift(1)
    df["lag_7"] = df.groupby(["store", "product"])["sales"].shift(7)
    df["lag_14"] = df.groupby(["store", "product"])["sales"].shift(14)

    # Rolling features
    df["rolling_mean_7"] = df.groupby(["store", "product"])["sales"].shift(1).rolling(7).mean()
    df["rolling_mean_14"] = df.groupby(["store", "product"])["sales"].shift(1).rolling(14).mean()

    # Drop rows with NaN (created due to lagging)
    df = df.dropna()

    return df