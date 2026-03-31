import streamlit as st
from auth import login, signup

st.set_page_config(page_title="SOC System", layout="wide")

# -------- SESSION --------
if "page" not in st.session_state:
    st.session_state.page = "login"

# -------- LOGIN PAGE --------
if st.session_state.page == "login":

    st.title("🔐 SOC Login")

    tab1, tab2 = st.tabs(["Login", "Signup"])

    # LOGIN
    with tab1:
        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", key="login_pass")

        if st.button("Login", key="login_btn"):
            if username and password:
                user = login(username, password)

                if user:
                    st.session_state.page = "dashboard"
                    st.rerun()
                else:
                    st.error("Invalid credentials ❌")
            else:
                st.warning("Enter username & password")

    # SIGNUP
    with tab2:
        new_user = st.text_input("New Username", key="signup_user")
        new_pass = st.text_input("New Password", type="password", key="signup_pass")

        if st.button("Signup", key="signup_btn"):
            if new_user and new_pass:
                if signup(new_user, new_pass):
                    st.success("User Created ✅")
                else:
                    st.warning("User already exists ⚠️")
            else:
                st.warning("Fill all fields")

# -------- DASHBOARD --------
elif st.session_state.page == "dashboard":

    st.title("🛡 SOC Dashboard")

    col1, col2 = st.columns(2)

    if col1.button("📊 Manual Mode", key="manual_btn"):
        st.session_state.page = "manual"
        st.rerun()

    if col2.button("📡 Live Mode", key="live_btn"):
        st.session_state.page = "live"
        st.rerun()

# -------- MANUAL MODE --------
elif st.session_state.page == "manual":

    import pandas as pd
    from pipeline import run_pipeline
    from config import AI_FILE

    st.title("📊 Manual Analysis")

    if st.button("Run Pipeline", key="run_pipeline"):
        progress = st.progress(0)
        run_pipeline(progress)
        st.success("Pipeline Completed ✅")

        try:
            df = pd.read_csv(AI_FILE)
            st.dataframe(df)

            if not df.empty:
                st.error("🚨 Attack Detected")
                st.audio("alert.mp3")

        except Exception as e:
            st.error(f"Error: {e}")

    if st.button("⬅ Back", key="back_manual"):
        st.session_state.page = "dashboard"
        st.rerun()

# -------- LIVE MODE --------
elif st.session_state.page == "live":

    import pandas as pd
    import time
    from config import LIVE_FILE

    st.title("📡 Live SOC Mode")

    placeholder = st.empty()

    for i in range(50):   # LIMIT LOOP
        try:
            df = pd.read_csv(LIVE_FILE)

            with placeholder.container():
                st.dataframe(df.tail(20))

                if "packet_size" in df.columns:
                    st.line_chart(df["packet_size"])

                if len(df) > 50:
                    st.error("🚨 Anomaly Detected")
                    st.audio("alert.mp3")

            time.sleep(2)

        except Exception as e:
            st.warning(f"Waiting for packets... {e}")
            time.sleep(2)

    if st.button("⬅ Back", key="back_live"):
        st.session_state.page = "dashboard"
        st.rerun()