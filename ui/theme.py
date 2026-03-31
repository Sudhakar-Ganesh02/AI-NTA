import streamlit as st

def apply_theme():
    st.markdown("""
    <style>
    .stApp {
        background: radial-gradient(circle, #020617, #0f172a);
        color: #00ffcc;
    }
    </style>
    """, unsafe_allow_html=True)