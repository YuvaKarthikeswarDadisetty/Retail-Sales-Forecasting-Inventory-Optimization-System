# ================================
# Retail Sales Forecasting Pipeline
# ================================

from src.data_preprocessing import load_and_clean_data
from src.feature_engineering import create_features
from src.forecasting import train_model, evaluate_model, generate_forecast
from src.visualization import plot_actual_vs_forecast
from src.inventory import calculate_inventory
from src.business_insights import run_business_insights

import os
import time

# Ensure required folders exist
os.makedirs("outputs", exist_ok=True)
os.makedirs("images", exist_ok=True)

# Start timer
start_time = time.time()

print("\n🚀 Starting Retail Sales Forecasting & Inventory Optimization Pipeline...\n")

# ================================
# STEP 1: DATA PREPROCESSING
# ================================
print("📊 Step 1: Data Preprocessing Started...")
df = load_and_clean_data("data/raw/retail_sales.csv")
print("✅ Data Preprocessing Completed!\n")

# ================================
# STEP 2: FEATURE ENGINEERING
# ================================
print("⚙️ Step 2: Feature Engineering Started...")
df = create_features(df)
df.to_csv("data/processed/feature_data.csv", index=False)
print("✅ Feature Engineering Completed!\n")

# ================================
# STEP 3: MODEL TRAINING
# ================================
print("🤖 Step 3: Model Training Started...")
model, X_test, y_test = train_model(df)
print("✅ Model Training Completed!\n")

# ================================
# STEP 4: MODEL EVALUATION
# ================================
print("📏 Step 4: Model Evaluation Started...")
predictions = evaluate_model(model, X_test, y_test)
print("✅ Model Evaluation Completed!\n")

# ================================
# STEP 5: FORECAST GENERATION
# ================================
print("📈 Step 5: Forecast Generation Started...")
df = generate_forecast(df, model)
print("✅ Forecast Generated Successfully!\n")

# ================================
# STEP 6: VISUALIZATION
# ================================
print("📊 Step 6: Visualization Started...")
plot_actual_vs_forecast(df)
print("✅ Visualization Saved!\n")

# ================================
# STEP 7: INVENTORY OPTIMIZATION
# ================================
print("📦 Step 7: Inventory Optimization Started...")
inventory_df = calculate_inventory(df)
print("✅ Inventory Optimization Completed!\n")

# ================================
# STEP 8: BUSINESS INSIGHTS
# ================================
print("📊 Step 8: Business Insights Generation Started...")
run_business_insights()
print("✅ Business Insights Generated!\n")

# ================================
# FINAL SUMMARY
# ================================
end_time = time.time()

print("🎉 PIPELINE COMPLETED SUCCESSFULLY!")
print("=====================================")
print("📂 Outputs Generated:")
print(" - outputs/forecast.csv")
print(" - outputs/inventory_recommendations.csv")
print(" - images/*.png (All visualizations)")
print("=====================================")
print(f"⏱️ Total Execution Time: {round(end_time - start_time, 2)} seconds\n")