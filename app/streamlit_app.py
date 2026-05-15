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
st.write("Monitoring equipment condition using data analytics & fault detection rules.")

# SIDEBAR
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Dashboard", "Fault Analysis", "Data Input"])

# SAMPLE DATA (FIXED VERSION)
df = pd.DataFrame({
    "Time": pd.date_range(start="2026-01-01", periods=10, freq="h"),
    "Vibration": [0.2, 0.25, 0.3, 0.8, 0.9, 0.4, 0.3, 1.2, 1.3, 0.5],
    "Temperature": [60, 62, 61, 75, 80, 63, 62, 90, 92, 65]
})

# SIMPLE FAULT DETECTION RULE
df["Status"] = np.where(
    (df["Vibration"] > 0.7) | (df["Temperature"] > 80),
    "FAULT",
    "NORMAL"
)

# DASHBOARD PAGE
if page == "Dashboard":
    st.header("📊 System Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", len(df))
    col2.metric("Faults Detected", (df["Status"] == "FAULT").sum())
    col3.metric("Normal Conditions", (df["Status"] == "NORMAL").sum())

    st.line_chart(df.set_index("Time")[["Vibration", "Temperature"]])

# FAULT ANALYSIS PAGE
elif page == "Fault Analysis":
    st.header("🚨 Fault Detection Results")

    st.dataframe(df)

    st.bar_chart(df["Status"].value_counts())

# DATA INPUT PAGE
elif page == "Data Input":
    st.header("📤 Upload Sensor Data")

    uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

    if uploaded_file is not None:
        new_df = pd.read_csv(uploaded_file)
        st.success("File uploaded successfully!")
        st.dataframe(new_df)
