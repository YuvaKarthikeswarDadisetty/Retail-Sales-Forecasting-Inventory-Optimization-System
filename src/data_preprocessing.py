import pandas as pd

def load_and_clean_data(file_path):

    # Load dataset
    df = pd.read_csv(file_path)

    # Convert date column
    df["date"] = pd.to_datetime(df["date"])

    # Sort data
    df = df.sort_values(by="date")

    # Remove duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df["sales"] = df["sales"].fillna(df["sales"].mean())

    # Reset index
    df = df.reset_index(drop=True)

    # Extract time features
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["day"] = df["date"].dt.day
    df["day_of_week"] = df["date"].dt.weekday

    return df


def save_processed_data(df, output_path):
    df.to_csv(output_path, index=False)