import os
import requests
import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st
from datetime import datetime, timedelta

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(page_title="GreenTech Dashboard", layout="wide")
st.title("🌿 GreenTech — Sustainability Tracker")

with st.sidebar:
    st.header("Data Ingestion")
    site = st.text_input("Site", "Plant-A")
    energy = st.number_input("Energy (kWh)", min_value=0.0, value=1200.0, step=10.0)
    fuel = st.number_input("Fuel (liters)", min_value=0.0, value=50.0, step=1.0)
    travel = st.number_input("Travel (km)", min_value=0.0, value=30.0, step=1.0)
    prod = st.number_input("Production units", min_value=0.0, value=1000.0, step=10.0)
    if st.button("Ingest record"):
        payload = {
            "timestamp": datetime.utcnow().isoformat(),
            "site": site,
            "energy_kwh": energy,
            "fuel_liters": fuel,
            "travel_km": travel,
            "production_units": prod,
        }
        r = requests.post(f"{BACKEND_URL}/ingest", json=payload, timeout=15)
        st.success(f"Ingested: {r.json()}")

    st.divider()
    st.header("Batch Upload")
    uploaded = st.file_uploader("Upload CSV with columns: timestamp,site,energy_kwh,fuel_liters,travel_km,production_units", type=["csv"])
    if uploaded is not None:
        df_up = pd.read_csv(uploaded, parse_dates=["timestamp"])
        st.dataframe(df_up.head())
        if st.button("Ingest batch"):
            for _, row in df_up.iterrows():
                payload = {
                    "timestamp": row["timestamp"].isoformat() if hasattr(row["timestamp"], "isoformat") else str(row["timestamp"]),
                    "site": row["site"],
                    "energy_kwh": float(row["energy_kwh"]),
                    "fuel_liters": float(row["fuel_liters"]),
                    "travel_km": float(row["travel_km"]),
                    "production_units": float(row.get("production_units", 0.0)),
                }
                _ = requests.post(f"{BACKEND_URL}/ingest", json=payload, timeout=15)
            st.success("Batch ingested.")

st.subheader("📈 Recent Metrics")
r = requests.get(f"{BACKEND_URL}/metrics?limit=200", timeout=15)
if r.status_code == 200:
    data = r.json()
    if len(data) > 0:
        df = pd.DataFrame(data)
        df["timestamp"] = pd.to_datetime(df["timestamp"])
        kpi1, kpi2, kpi3, kpi4 = st.columns(4)
        kpi1.metric("Total kWh", f"{df['energy_kwh'].sum():,.0f}")
        kpi2.metric("Fuel (L)", f"{df['fuel_liters'].sum():,.0f}")
        kpi3.metric("Travel (km)", f"{df['travel_km'].sum():,.0f}")
        kpi4.metric("Records", f"{len(df):,}")

        fig = px.line(df.sort_values("timestamp"), x="timestamp", y=["energy_kwh","fuel_liters","travel_km"], title="Activity Over Time")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No data yet. Ingest some records from the sidebar.")
else:
    st.error("Backend not reachable. Is it running?")

st.subheader("🤖 Predict Emissions")
col1, col2 = st.columns(2)
with col1:
    energy_p = st.number_input("Energy (kWh) — Predict", min_value=0.0, value=2000.0)
    fuel_p = st.number_input("Fuel (L) — Predict", min_value=0.0, value=80.0)
    travel_p = st.number_input("Travel (km) — Predict", min_value=0.0, value=60.0)
    prod_p = st.number_input("Production units — Predict", min_value=0.0, value=2000.0)

    if st.button("Run Prediction"):
        payload = {"records": [{
            "energy_kwh": energy_p,
            "fuel_liters": fuel_p,
            "travel_km": travel_p,
            "production_units": prod_p
        }]}
        rp = requests.post(f"{BACKEND_URL}/predict", json=payload, timeout=15)
        if rp.status_code == 200:
            st.success(f"Estimated CO₂e (kg): {rp.json()['predicted_co2e']:.2f}")
        else:
            st.error(rp.text)

with col2:
    st.markdown("**Recommendations**")
    target = st.slider("Target Reduction (%)", 5, 40, 10, step=5)
    if st.button("Get Recommendations"):
        payload = {
            "current": {
                "energy_kwh": energy_p,
                "fuel_liters": fuel_p,
                "travel_km": travel_p,
                "production_units": prod_p
            },
            "target_reduction_pct": float(target)
        }
        rr = requests.post(f"{BACKEND_URL}/recommendations", json=payload, timeout=15)
        if rr.status_code == 200:
            for i, rec in enumerate(rr.json()["recommendations"], start=1):
                st.write(f"- {rec}")
        else:
            st.error(rr.text)
