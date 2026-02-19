import streamlit as st
import time
import random

st.set_page_config(page_title="Risk Analyzer", layout="wide")

st.title("🔍 AI Risk Analyzer")

st.markdown("Analyze user risk based on behavioral inputs.")

with st.form("risk_form"):
    age = st.number_input("Enter Age", min_value=1, max_value=100)
    transactions = st.number_input("Number of Transactions", min_value=0)
    location_change = st.selectbox("Location Changed Recently?", ["No", "Yes"])

    submitted = st.form_submit_button("Analyze Risk")

if submitted:
    with st.spinner("Analyzing Risk..."):
        time.sleep(2)

        # Simple risk logic (replace with ML model later)
        risk_score = (transactions * 2)
        if location_change == "Yes":
            risk_score += 30
        if age < 25:
            risk_score += 10

        if risk_score > 70:
            st.error(f"🚨 High Risk Detected (Score: {risk_score})")
        elif risk_score > 40:
            st.warning(f"⚠ Medium Risk (Score: {risk_score})")
        else:
            st.success(f"✅ Low Risk (Score: {risk_score})")

        st.progress(min(risk_score / 100, 1.0))
