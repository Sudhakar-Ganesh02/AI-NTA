import streamlit as st
import pandas as pd
import os
import time
from ui.graphs import live_graph
from config import LIVE_FILE
from core.live_detect import detect_live_anomaly
from streamlit_autorefresh import st_autorefresh

# 🔄 Auto refresh every 2 seconds
st_autorefresh(interval=2000, key="soc_refresh")

st.title("📡 Live SOC Monitoring")

# 🧠 Session state (for sound control)
if "alert_played" not in st.session_state:
    st.session_state.alert_played = False

# 📁 Check file
if not os.path.exists(LIVE_FILE):
    st.warning("⏳ Waiting for packet stream...")
    st.stop()

# 📊 Load data
df = pd.read_csv(LIVE_FILE)

if df.empty:
    st.warning("📭 No packets yet...")
    st.stop()

# =========================
# 📊 METRICS PANEL
# =========================
col1, col2, col3 = st.columns(3)

col1.metric("📦 Total Packets", len(df))

if "packet_size" in df.columns:
    col2.metric("📊 Avg Packet Size", int(df["packet_size"].mean()))

col3.metric("🌐 Unique IPs", df["src_ip"].nunique())

st.divider()

# =========================
# 📈 LIVE GRAPH (SMOOTH)
# =========================
st.subheader("📈 Live Traffic (Wave View)")

if "packet_size" in df.columns:
    recent_data = df["packet_size"].tail(50)
    st.line_chart(recent_data)

# Your custom graph (kept intact)
live_graph(df)

# =========================
# 🚨 ML-BASED DETECTION
# =========================
alert_triggered, anomalies = detect_live_anomaly(df)

if alert_triggered:
    st.error("🚨 ML Detected Network Anomaly")

    if anomalies is not None:
        st.subheader("⚠️ Suspicious Packets")
        st.dataframe(
            anomalies[["src_ip", "dst_ip", "packet_size"]].tail(5),
            use_container_width=True
        )

# =========================
# 🔊 SOUND ALERT (NO SPAM)
# =========================
if alert_triggered and not st.session_state.alert_played:
    try:
        st.audio("alert.mp3")
        st.session_state.alert_played = True
    except:
        pass

# Reset when normal
if not alert_triggered:
    st.session_state.alert_played = False

# =========================
# 📋 RECENT PACKETS
# =========================
st.subheader("📋 Latest Packets")
st.dataframe(df.tail(20), use_container_width=True)

if anomalies is not None:
    count = len(anomalies)

    if count > 10:
        st.error("🚨 HIGH SEVERITY ATTACK")
    elif count > 5:
        st.warning("⚠️ MEDIUM THREAT")