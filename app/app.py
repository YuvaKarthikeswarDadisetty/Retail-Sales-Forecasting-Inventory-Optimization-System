import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# ================================
# PAGE CONFIG
# ================================
st.set_page_config(
    page_title="Retail AI Dashboard",
    page_icon="📊",
    layout="wide"
)

# ================================
# PREMIUM CSS
# ================================
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #1f4037, #99f2c8);
    color: white;
}
.card {
    background: rgba(0,0,0,0.6);
    padding: 25px;
    border-radius: 15px;
    text-align: center;
}
section[data-testid="stSidebar"] {
    background-color: rgba(0,0,0,0.85);
}
</style>
""", unsafe_allow_html=True)

# ================================
# LOAD DATA
# ================================
@st.cache_data
def load_data():
    forecast = pd.read_csv("outputs/forecast.csv")
    inventory = pd.read_csv("outputs/inventory_recommendations.csv")
    forecast["date"] = pd.to_datetime(forecast["date"])
    return forecast, inventory

forecast_df, inventory_df = load_data()

# ================================
# SIDEBAR
# ================================
st.sidebar.title("⚙️ Controls")

store = st.sidebar.selectbox("Store", forecast_df["store"].unique())
product = st.sidebar.selectbox("Product", forecast_df["product"].unique())

# Simulation controls
st.sidebar.markdown("### 🔄 Simulation")
demand_multiplier = st.sidebar.slider("Demand Multiplier", 0.5, 2.0, 1.0)
noise = st.sidebar.slider("Random Noise", 0, 20, 5)

# ================================
# FILTER DATA
# ================================
df = forecast_df[
    (forecast_df["store"] == store) &
    (forecast_df["product"] == product)
].copy()

# Apply simulation
df["simulated_forecast"] = df["forecast"] * demand_multiplier + np.random.randint(-noise, noise, len(df))

# ================================
# TABS
# ================================
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Overview",
    "📈 Forecasting",
    "📦 Inventory",
    "⚡ Simulation"
])

# ================================
# TAB 1 — OVERVIEW
# ================================
with tab1:
    st.title("📊 Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    total_sales = int(df["sales"].sum())
    avg_forecast = int(df["forecast"].mean())
    growth = round(((df["forecast"].mean() - df["sales"].mean()) / df["sales"].mean()) * 100, 2)
    volatility = round(df["sales"].std(), 2)

    col1.metric("💰 Total Sales", total_sales)
    col2.metric("📈 Avg Forecast", avg_forecast)
    col3.metric("📊 Growth %", f"{growth}%")
    col4.metric("⚡ Demand Volatility", volatility)

    st.markdown("---")

    fig = px.line(df, x="date", y=["sales", "forecast"])
    st.plotly_chart(fig, use_container_width=True)

# ================================
# TAB 2 — FORECASTING
# ================================
with tab2:
    st.title("📈 Forecast Analysis")

    fig2 = px.line(df, x="date", y=["sales", "forecast", "simulated_forecast"],
                   title="Actual vs Forecast vs Simulated")

    st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### 🎯 Custom Forecast Input")

    user_lag1 = st.number_input("Lag 1 (Yesterday Sales)", value=50)
    user_lag7 = st.number_input("Lag 7 (Last Week Sales)", value=60)
    user_rolling = st.number_input("Rolling Mean", value=55)

    # Simple prediction formula
    user_prediction = (user_lag1 + user_lag7 + user_rolling) / 3

    st.success(f"📊 Predicted Sales: {round(user_prediction,2)}")

# ================================
# TAB 3 — INVENTORY
# ================================
with tab3:
    st.title("📦 Inventory Insights")

    st.dataframe(inventory_df, use_container_width=True)

    alerts = inventory_df[inventory_df["reorder_needed"] == True]

    if len(alerts) > 0:
        st.error("⚠️ Reorder Required!")
        st.dataframe(alerts)
    else:
        st.success("✅ Inventory Optimized")

# ================================
# TAB 4 — SIMULATION
# ================================
with tab4:
    st.title("⚡ Real-Time Simulation")

    st.write("Adjust demand multiplier to simulate business scenarios")

    fig3 = px.line(df, x="date", y="simulated_forecast", title="Simulated Demand")
    st.plotly_chart(fig3, use_container_width=True)

    if st.button("🎉 Run Simulation"):
        st.balloons()

# ================================
# DOWNLOAD SECTION
# ================================
st.markdown("---")
st.subheader("⬇️ Download Data")

col5, col6 = st.columns(2)

with col5:
    st.download_button(
        "Download Forecast",
        forecast_df.to_csv(index=False),
        "forecast.csv"
    )

with col6:
    st.download_button(
        "Download Inventory",
        inventory_df.to_csv(index=False),
        "inventory.csv"
    )

# ================================
# FOOTER
# ================================
st.markdown("---")
st.caption("🚀 Built by Yuva Karthikeswar | AI Retail Analytics System")