"""Interactive demo for the educational delivery prediction models."""
from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
st.set_page_config(page_title="SAMEDAY Smart Delivery AI", page_icon="📦", layout="centered")
st.title("📦 SAMEDAY Smart Delivery AI")
st.caption("Educational prototype — synthetic data, not an official SAMEDAY tool.")

reg_path = ROOT/"models"/"delivery_time_model.joblib"
clf_path = ROOT/"models"/"late_risk_model.joblib"
if not reg_path.exists() or not clf_path.exists():
    st.warning("Models not found. Run `python main.py` from the project root first.")
    st.stop()
reg, clf = joblib.load(reg_path), joblib.load(clf_path)

with st.form("prediction"):
    distance = st.number_input("Route distance (km)", min_value=1.0, max_value=250.0, value=25.0)
    traffic = st.selectbox("Traffic", ["low", "medium", "high"], index=1)
    weather = st.selectbox("Weather", ["clear", "rain", "snow"], index=0)
    parcels = st.number_input("Parcels on route", min_value=1, max_value=200, value=45)
    hour = st.slider("Dispatch hour", 6, 22, 10)
    zone = st.selectbox("Delivery zone", ["urban", "suburban", "rural"])
    weekday = st.selectbox("Weekday (0=Monday)", list(range(7)), index=2)
    promised = st.number_input("Promised delivery duration (minutes)", min_value=10.0, max_value=600.0, value=100.0)
    submitted = st.form_submit_button("Estimate delivery")
if submitted:
    row = pd.DataFrame([{"distance_km": distance, "traffic_level": traffic, "weather": weather,
                         "packages_on_route": parcels, "dispatch_hour": hour, "delivery_zone": zone,
                         "weekday": weekday, "promised_minutes": promised}])
    minutes = float(reg.predict(row)[0])
    risk = int(clf.predict(row)[0])
    probability = float(clf.predict_proba(row)[0][1])
    c1, c2 = st.columns(2)
    c1.metric("Estimated duration", f"{minutes:.0f} min")
    c2.metric("Late risk (>15 min)", "HIGH" if risk else "LOW", f"Model probability: {probability:.0%}")
    st.info("This prediction is decision support only. Actual delivery depends on live operational conditions.")
