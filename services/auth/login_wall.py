import streamlit as st
from services.persistence.exercise_repository import get_or_create_user


def render_login_wall():
    if st.session_state.get("user_id") is not None:
        return True

    st.title("Real-Time AI Gym Trainer")
    st.markdown("Welcome to the Real-Time AI Gym Trainer!")

    with st.form("login_form", clear_on_submit=False):
        username = st.text_input(
            "Name (Unique)",
            placeholder="unique name e.g. kosireddy rohit vinay",
        )
        submit_button = st.form_submit_button("Start session")

    if submit_button:
        if not username.strip():
            st.error("Name cannot be empty.")
            return False

        user = get_or_create_user(username)

        st.session_state["username"] = user["username"]
        st.session_state["user_id"] = user["id"]
        st.rerun()
        return True

    return False
