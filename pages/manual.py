import streamlit as st
import pandas as pd
import zipfile
import os
import tempfile
import time

from pipeline import run_pipeline
from config import AI_RESULTS   

from core.capture import start_capture
from core.feature import extract
from core.preprocess import preprocess_data
from core.flow import create_flows
from core.detect import detect
from core.explain import explain_anomalies

st.set_page_config(layout="wide")

# ---------------- TITLE ----------------
st.title("📊 Manual Network Traffic Analysis")

# ---------------- PIPELINE UI ----------------
def show_pipeline(step):

    steps = ["📡 Capture","📥 Features","⚙️ Preprocess","🌐 Flow","🤖 Detect","🧠 AI"]

    cols = st.columns(len(steps))

    for i, col in enumerate(cols):
        color = "#00ffcc" if i == step else "#1f2937"
        text = "black" if i == step else "white"

        col.markdown(
            f"<div style='text-align:center;padding:10px;background:{color};color:{text};border-radius:10px'>{steps[i]}</div>",
            unsafe_allow_html=True
        )

# =========================================================
# PART 1
# =========================================================
st.markdown("---")
st.header("📂 Upload Dataset (CSV / ZIP)")

file = st.file_uploader(
    "Upload CSV or ZIP (Large files supported)",
    type=["csv", "zip"]
)

# -------- HANDLE FILE --------
if file:

    file_type = file.name.split(".")[-1].lower()

    # ================= CSV =================
    if file_type == "csv":

        st.success("CSV Uploaded ✅")

        # ⚠️ SAFE LOAD (CHUNK BASED)
        try:
            df = pd.read_csv(file, nrows=1000)  # preview only
            st.dataframe(df)

        except Exception as e:
            st.error(f"Error reading CSV: {e}")

    # ================= ZIP =================
    elif file_type == "zip":

        st.success("ZIP Uploaded ✅")

        with tempfile.TemporaryDirectory() as tmpdir:

            zip_path = os.path.join(tmpdir, file.name)

            # Save ZIP temporarily
            with open(zip_path, "wb") as f:
                f.write(file.read())

            # Extract ZIP
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(tmpdir)

            st.info("ZIP Extracted")

            # Find CSV inside ZIP
            csv_files = []
            for root, dirs, files in os.walk(tmpdir):
                for f in files:
                    if f.endswith(".csv"):
                        csv_files.append(os.path.join(root, f))

            if not csv_files:
                st.error("No CSV found inside ZIP ❌")
            else:
                st.success(f"Found {len(csv_files)} CSV file(s)")

                # Preview first CSV
                preview_file = csv_files[0]

                try:
                    df = pd.read_csv(preview_file, nrows=1000)
                    st.write(f"Preview: {os.path.basename(preview_file)}")
                    st.dataframe(df)

                except Exception as e:
                    st.error(f"Error reading extracted CSV: {e}")

# RUN PIPELINE
if st.button("▶ Run Dataset Pipeline"):

    progress = st.progress(0)

    for i in range(6):
        show_pipeline(i)
        progress.progress((i+1)*15)
        time.sleep(0.4)

    run_pipeline(progress)

    st.success("✅ Completed")

    try:
        df = pd.read_csv(AI_RESULTS)
        st.dataframe(df)

        if "Anomaly" in df["anomaly"].values:
            st.error("🚨 Attack Detected")
            st.audio("alert.mp3")

    except:
        st.warning("No results found")

# =========================================================
# PART 2
# =========================================================
st.markdown("---")

loader = st.empty()

def spinner():
    loader.markdown("""
    <div style="display:flex;justify-content:center;margin:20px;">
        <div style="width:60px;height:60px;border:6px solid #1f2937;
        border-top:6px solid #00ffcc;border-radius:50%;
        animation:spin 1s linear infinite"></div>
    </div>

    <style>
    @keyframes spin{
        0%{transform:rotate(0deg);}
        100%{transform:rotate(360deg);}
    }
    </style>
    """, unsafe_allow_html=True)

st.header("📡 Live Capture Mode")

# CAPTURE
if st.button("🎯 Capture 10s"):
    spinner()
    start_capture()
    loader.empty()
    st.success("Capture Done")

# ANALYSIS
if st.button("⚙ Run Analysis"):

    spinner()

    show_pipeline(1); extract()
    show_pipeline(2); preprocess_data()
    show_pipeline(3); create_flows()
    show_pipeline(4); detect()

    loader.empty()
    st.success("Analysis Done")

# AI
if st.button("🧠 AI Explain"):
    spinner()

    show_pipeline(5)
    explain_anomalies()

    loader.empty()
    st.success("AI Done")

    try:
        df = pd.read_csv(AI_RESULTS)
        st.dataframe(df)

        if "Anomaly" in df["anomaly"].values:
            st.error("🚨 Attack Detected")
            st.audio("alert.mp3")

    except:
        st.warning("No AI results")

# BACK
st.markdown("---")
if st.button("⬅ Back"):
    st.switch_page("app.py")