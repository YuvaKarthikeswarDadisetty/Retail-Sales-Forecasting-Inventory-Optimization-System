import matplotlib.pyplot as plt
import os

os.makedirs("images", exist_ok=True)

def plot_actual_vs_forecast(df):

    plt.figure(figsize=(12,5))

    plt.plot(df["date"], df["sales"], label="Actual")
    plt.plot(df["date"], df["forecast"], label="Forecast")

    plt.legend()
    plt.title("Actual vs Forecast Sales")

    plt.savefig("images/actual_vs_forecast.png")
    plt.close()