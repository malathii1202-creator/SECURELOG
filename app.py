import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="SECURELOG",
    page_icon="🔐",
    layout="wide"
)

# Dashboard heading
st.title("🔐 SECURELOG")
st.subheader("Security Log Analyzer & Threat Detection Dashboard")

st.write("Monitor security events and identify suspicious login activity.")

# Load security logs
@st.cache_data
def load_logs():
    return pd.read_csv("data/sample_logs.csv")

df = load_logs()

# Calculate statistics
total_events = len(df)
successful_logins = len(df[df["status"] == "success"])
failed_logins = len(df[df["status"] == "failed"])

# Display metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Events", total_events)
col2.metric("Successful Logins", successful_logins)
col3.metric("Failed Logins", failed_logins)

st.divider()

# Display security records
st.header("📋 Security Event Monitoring")

ip_list = ["All"] + sorted(df["ip_address"].unique().tolist())

selected_ip = st.selectbox(
    "Filter by IP Address",
    ip_list
)
username_list = ["All"] + sorted(df["username"].unique().tolist())

selected_user = st.selectbox(
    "Filter by Username",
    username_list
)

filtered_df = df.copy()

if selected_ip != "All":
    filtered_df = filtered_df[filtered_df["ip_address"] == selected_ip]

if selected_user != "All":
    filtered_df = filtered_df[filtered_df["username"] == selected_user]

st.dataframe(filtered_df, width="stretch")



# Display event summary
st.header("📊 Login Activity Summary")

summary = df["status"].value_counts()

st.bar_chart(summary)
# Detect suspicious login activity
st.header("🚨 Suspicious Login Detection")

failed_attempts = df[df["status"] == "failed"]

ip_failures = failed_attempts["ip_address"].value_counts()

suspicious_ips = ip_failures[ip_failures >= 3]

if not suspicious_ips.empty:

    suspicious_df = suspicious_ips.reset_index()

    suspicious_df.columns = ["ip_address", "failed_attempts"]

    suspicious_df["severity"] = suspicious_df["failed_attempts"].apply(
        lambda count: "High" if count >= 5 else "Medium"
    )

    st.warning("Repeated failed login attempts detected!")

    st.subheader("Threat Severity Classification")

    st.dataframe(suspicious_df)

else:
    st.success("No repeated failed login attempts detected.")

st.caption("SECURELOG | Cybersecurity Capstone Project")