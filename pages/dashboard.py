import streamlit as st

st.title("🛡 SOC Dashboard")

col1, col2 = st.columns(2)

if col1.button("📊 Manual Mode"):
    st.switch_page("pages/manual.py")

if col2.button("📡 Live Mode"):
    st.switch_page("pages/live.py")