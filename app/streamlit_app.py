import streamlit as st
import pandas as pd
import numpy as np

# PAGE CONFIG
st.set_page_config(
    page_title="Early Fault Detection Dashboard",
    page_icon="⚙️",
    layout="wide"
)

# HEADER
st.title("⚙️ Equipment Early Fault Detection Dashboard")
st.write("Monitoring equipment condition using data analytics & detection rules")

# SIDEBAR NAVIGATION
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Dashboard", "Fault Analysis", "Data Input"])

# SAMPLE DATA (replace later with real sensor data / AI output)
df = pd.DataFrame({
    "Time": pd.date_range("2026-01-01", periods=10, freq="H"),
    "Vibration": [0.2, 0.25, 0.3, 0.8, 0.9, 0.4, 0.3, 1.2, 1.3, 0.5],
    "Temperature": [60, 62, 61, 75, 80, 63, 62, 90, 92, 65]
})

# Simple fault rule (you can replace with ML later)
df["Fault"] = np.where(
    (df["Vibration"] > 0.7) | (df["Temperature"] > 80),
    "FAULT",
    "NORMAL"
)

# PAGE 1 - DASHBOARD
if page == "Dashboard":
    st.header("📊 System Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", len(df))
    col2.metric("Faults Detected", (df["Fault"] == "FAULT").sum())
    col3.metric("Normal Conditions", (df["Fault"] == "NORMAL").sum())

    st.line_chart(df.set_index("Time")[["Vibration", "Temperature"]])

# PAGE 2 - FAULT ANALYSIS
elif page == "Fault Analysis":
    st.header("Fault Detection Results")

    st.dataframe(df)

    st.bar_chart(df["Fault"].value_counts())

# PAGE 3 - DATA INPUT
elif page == "Data Input":
    st.header("Upload Sensor Data")
    uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

    if uploaded_file:
        new_df = pd.read_csv(uploaded_file)
        st.success("Data loaded successfully!")
        st.dataframe(new_df)
