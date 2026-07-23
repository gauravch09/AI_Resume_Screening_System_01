import streamlit as st
import sqlite3
import os
import bcrypt

DB_PATH = os.path.join("database", "resume.db")


def verify_login(username, password):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password FROM admins WHERE username=?",
        (username,)
    )

    user = cursor.fetchone()

    conn.close()

    if user:
        stored_password = user[0]

        if bcrypt.checkpw(
            password.encode(),
            stored_password
        ):
            return True

    return False


def login_page():

    st.title("🔐 AI Resume Screening System")

    st.subheader("Admin Login")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    login = st.button("Login")

    if login:

        if verify_login(username, password):

            st.session_state.logged_in = True

            st.session_state.username = username

            st.success("Login Successful!")

            st.rerun()

        else:

            st.error("Invalid Username or Password")