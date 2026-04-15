import pandas as pd
import numpy as np

def generate_retail_data():
    np.random.seed(42)

    dates = pd.date_range(start="2023-01-01", periods=365)

    data = []

    products = ["Milk", "Bread", "Eggs", "Rice", "Sugar"]
    stores = ["Store_A", "Store_B"]

    for date in dates:
        for product in products:
            for store in stores:
                
                base_sales = np.random.randint(20, 50)

                # Seasonality (weekend boost)
                if date.weekday() >= 5:
                    base_sales += np.random.randint(10, 20)

                # Trend
                trend = (date.dayofyear / 365) * 10

                sales = int(base_sales + trend + np.random.normal(0, 5))

                data.append([
                    date,
                    store,
                    product,
                    max(sales, 0)
                ])

    df = pd.DataFrame(data, columns=["date", "store", "product", "sales"])

    return df


if __name__ == "__main__":
    df = generate_retail_data()
    df.to_csv("data/raw/retail_sales.csv", index=False)
    print("Dataset generated successfully!")