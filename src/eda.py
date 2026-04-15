import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create images folder if not exists
os.makedirs("images", exist_ok=True)


def load_data():
    df = pd.read_csv("data/processed/cleaned_data.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df


def sales_trend(df):
    daily_sales = df.groupby("date")["sales"].sum()

    plt.figure(figsize=(12, 5))
    daily_sales.plot()
    plt.title("Sales Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Sales")

    plt.savefig("images/sales_trend.png")
    plt.close()


def product_sales(df):
    product_sales = df.groupby("product")["sales"].sum().sort_values()

    plt.figure(figsize=(8, 5))
    product_sales.plot(kind="bar")
    plt.title("Sales by Product")
    plt.xlabel("Product")
    plt.ylabel("Total Sales")

    plt.savefig("images/product_sales.png")
    plt.close()


def store_sales(df):
    store_sales = df.groupby("store")["sales"].sum()

    plt.figure(figsize=(6, 5))
    store_sales.plot(kind="bar")
    plt.title("Sales by Store")
    plt.xlabel("Store")
    plt.ylabel("Total Sales")

    plt.savefig("images/store_sales.png")
    plt.close()


def weekday_sales(df):
    df["day_of_week"] = df["date"].dt.day_name()

    weekday_sales = df.groupby("day_of_week")["sales"].mean()

    weekday_order = [
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"
    ]

    weekday_sales = weekday_sales.reindex(weekday_order)

    plt.figure(figsize=(10, 5))
    weekday_sales.plot(kind="bar")
    plt.title("Average Sales by Day")
    plt.xlabel("Day")
    plt.ylabel("Average Sales")

    plt.savefig("images/weekday_sales.png")
    plt.close()


def heatmap(df):
    df["month"] = df["date"].dt.month

    pivot = df.pivot_table(
        values="sales",
        index="month",
        columns="product",
        aggfunc="sum"
    )

    plt.figure(figsize=(10, 6))
    sns.heatmap(pivot, cmap="coolwarm", annot=True, fmt=".0f")
    plt.title("Sales Heatmap")

    plt.savefig("images/heatmap.png")
    plt.close()


def run_eda():
    print("Starting EDA...")

    df = load_data()

    sales_trend(df)
    print("✅ Sales trend saved")

    product_sales(df)
    print("✅ Product sales saved")

    store_sales(df)
    print("✅ Store sales saved")

    weekday_sales(df)
    print("✅ Weekday sales saved")

    heatmap(df)
    print("✅ Heatmap saved")

    print("\n🎉 EDA completed! All images saved in 'images/' folder.")


if __name__ == "__main__":
    run_eda()