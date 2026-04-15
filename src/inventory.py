import pandas as pd
import numpy as np
import os

# Ensure output folder exists
os.makedirs("outputs", exist_ok=True)


def calculate_inventory(df):

    # Lead time (days)
    lead_time = 5

    # Service level factor (95%)
    z = 1.65

    # Group by store & product
    result = []

    grouped = df.groupby(["store", "product"])

    for (store, product), group in grouped:

        avg_demand = group["forecast"].mean()
        std_demand = group["forecast"].std()

        # Safety Stock
        safety_stock = z * std_demand * np.sqrt(lead_time)

        # Reorder Point
        reorder_point = (avg_demand * lead_time) + safety_stock

        # Current stock (simulated)
        current_stock = np.random.randint(50, 200)

        # Reorder decision
        reorder_flag = current_stock < reorder_point

        result.append({
            "store": store,
            "product": product,
            "avg_demand": round(avg_demand, 2),
            "safety_stock": round(safety_stock, 2),
            "reorder_point": round(reorder_point, 2),
            "current_stock": current_stock,
            "reorder_needed": reorder_flag
        })

    inventory_df = pd.DataFrame(result)

    # Save output
    inventory_df.to_csv("outputs/inventory_recommendations.csv", index=False)

    return inventory_df