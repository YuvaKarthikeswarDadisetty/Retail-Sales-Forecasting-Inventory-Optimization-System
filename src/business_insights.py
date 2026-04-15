import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("images", exist_ok=True)


def load_data():
    forecast_df = pd.read_csv("outputs/forecast.csv")
    inventory_df = pd.read_csv("outputs/inventory_recommendations.csv")

    return forecast_df, inventory_df


# 1️⃣ Top Products
def top_products(df):
    product_sales = df.groupby("product")["sales"].sum().sort_values(ascending=False)

    plt.figure(figsize=(8,5))
    product_sales.plot(kind="bar")
    plt.title("Top Selling Products")

    plt.savefig("images/top_products.png")
    plt.close()


# 2️⃣ Store Performance
def store_performance(df):
    store_sales = df.groupby("store")["sales"].sum()

    plt.figure(figsize=(6,5))
    store_sales.plot(kind="bar")

    plt.title("Store Performance")

    plt.savefig("images/store_performance.png")
    plt.close()


# 3️⃣ Forecast Trend
def forecast_trend(df):
    plt.figure(figsize=(12,5))

    plt.plot(df["date"], df["sales"], label="Actual")
    plt.plot(df["date"], df["forecast"], label="Forecast")

    plt.legend()
    plt.title("Sales Forecast Trend")

    plt.savefig("images/final_forecast_trend.png")
    plt.close()


# 4️⃣ Reorder Analysis
def reorder_analysis(inventory_df):
    counts = inventory_df["reorder_needed"].value_counts()

    plt.figure(figsize=(6,6))
    counts.plot(kind="pie", autopct='%1.1f%%')

    plt.title("Reorder Needed Distribution")

    plt.savefig("images/reorder_distribution.png")
    plt.close()


def run_business_insights():
    forecast_df, inventory_df = load_data()

    forecast_df["date"] = pd.to_datetime(forecast_df["date"])

    top_products(forecast_df)
    print("✅ Top products saved")

    store_performance(forecast_df)
    print("✅ Store performance saved")

    forecast_trend(forecast_df)
    print("✅ Forecast trend saved")

    reorder_analysis(inventory_df)
    print("✅ Reorder analysis saved")

    print("\n🎉 Business insights generated successfully!")