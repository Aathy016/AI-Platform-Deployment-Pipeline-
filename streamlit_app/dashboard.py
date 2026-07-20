import streamlit as st
import requests
import time
import pandas as pd
from datetime import datetime
from streamlit_autorefresh import st_autorefresh

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(page_title="AI Platform", layout="wide")

API_URL = "http://localhost:8000"

# -------------------------------
# Auto Refresh (every 5 sec)
# -------------------------------
st_autorefresh(interval=5000, key="auto_refresh")

# -------------------------------
# Sidebar
# -------------------------------
st.sidebar.title("⚙️ Control Panel")
refresh = st.sidebar.button("🔄 Manual Refresh")

# -------------------------------
# Session State Init
# -------------------------------
if "history" not in st.session_state:
    st.session_state.history = []

if "request_data" not in st.session_state:
    st.session_state.request_data = []

if "error_count" not in st.session_state:
    st.session_state.error_count = 0

# -------------------------------
# Helper Functions
# -------------------------------
def check_api():
    try:
        requests.get(f"{API_URL}/")
        return "Running ✅"
    except:
        return "Down ❌"

def get_metrics():
    try:
        res = requests.get(f"{API_URL}/metrics")
        return res.json()
    except:
        return {"requests": "-", "errors": "-", "uptime": "-"}

# -------------------------------
# Header
# -------------------------------
st.title("🚀 AI Platform Deployment Dashboard")
st.caption("Monitor • Predict • Observe • Automate")

# -------------------------------
# Metrics
# -------------------------------
status = check_api()
metrics = get_metrics()

col1, col2, col3, col4 = st.columns(4)

col1.metric("API Status", status)
col2.metric("Requests", metrics.get("requests", "-"))
col3.metric("Errors", metrics.get("errors", "-"))

# Smart error metric
if st.session_state.error_count > 0:
    col4.metric("Local Errors", st.session_state.error_count, delta="⚠️ Issues")
else:
    col4.metric("Local Errors", "0", delta="Healthy ✅")

# -------------------------------
# 🚨 Alert Banner
# -------------------------------
if st.session_state.error_count > 0:
    st.error(f"🚨 {st.session_state.error_count} Errors Detected in System")
else:
    st.success("✅ System Healthy")

st.divider()

# -------------------------------
# 🧠 Prediction Section
# -------------------------------
st.subheader("🧠 AI Prediction Engine")

text = st.text_input("Enter system log / message")

if st.button("Predict"):
    start = time.time()

    try:
        res = requests.get(f"{API_URL}/predict", params={"text": text})
        latency = round((time.time() - start) * 1000, 2)

        data = res.json()

        prediction = data.get("prediction", "Unknown")
        severity = data.get("severity", "Normal")
        confidence = data.get("confidence", "0.0")

        col1, col2, col3 = st.columns(3)
        col1.success(f"Prediction: {prediction}")
        col2.warning(f"Severity: {severity}")
        col3.info(f"Confidence: {confidence}")

        st.caption(f"⚡ Response Time: {latency} ms")

        # Save history
        st.session_state.history.append({
            "Time": datetime.now().strftime("%H:%M:%S"),
            "Input": text,
            "Prediction": prediction,
            "Severity": severity,
            "Latency (ms)": latency
        })

        # Save trend data
        st.session_state.request_data.append({
            "time": datetime.now().strftime("%H:%M:%S"),
            "latency": latency
        })

    except:
        st.session_state.error_count += 1
        st.error("API not reachable ❌")

st.divider()

# -------------------------------
# 📊 Live Trend Chart
# -------------------------------
st.subheader("📈 Request Latency Trend")

if st.session_state.request_data:
    df = pd.DataFrame(st.session_state.request_data)
    st.line_chart(df.set_index("time"))
else:
    st.info("No request data yet...")

st.divider()

# -------------------------------
# 📊 Prediction History
# -------------------------------
st.subheader("📊 Prediction History")

if st.session_state.history:
    df = pd.DataFrame(st.session_state.history)
    st.dataframe(df, use_container_width=True)
else:
    st.info("No predictions yet")

st.divider()

# -------------------------------
# 📜 System Logs
# -------------------------------
st.subheader("📜 System Logs")

try:
    logs = requests.get(f"{API_URL}/logs").json()

    if isinstance(logs, dict) and "detail" in logs:
        st.error("Logs API not working ❌")
    elif not logs:
        st.info("No logs yet...")
    else:
        for log in logs[::-1]:
            if "ERROR" in log:
                st.error("🚨 " + log)
            elif "WARNING" in log:
                st.warning("⚠️ " + log)
            else:
                st.success("✅ " + log)

except:
    st.error("Failed to fetch logs ❌")

st.divider()

# -------------------------------
# Footer
# -------------------------------
st.caption("Built with FastAPI • Streamlit • Docker • CI/CD")