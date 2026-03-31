import streamlit as st

def live_graph(df):
    if "packet_size" in df.columns:
        st.line_chart(df["packet_size"])