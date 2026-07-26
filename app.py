import streamlit as st
from auth.login import login_page
from database.database import create_database

create_database()

st.set_page_config(
    page_title="AI Resume Screening",
    page_icon="📄",
    layout="wide"
)
from database.database import create_database

create_database()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    login_page()

    st.stop()

st.sidebar.success(
    f"Welcome {st.session_state.username}"
)

if st.sidebar.button("Logout"):

    st.session_state.logged_in = False
    st.rerun()

st.title("📄 AI Resume Screening System")

st.info(
    "Use the Pages menu in the left sidebar to open "
    "'1_Upload_Resume'."
)

st.write("---")

col1, col2, col3 = st.columns(3)

col1.metric("Total Resumes", "0")

col2.metric("Shortlisted", "0")

col3.metric("Average ATS", "0%")