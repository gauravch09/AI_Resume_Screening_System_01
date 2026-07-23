import streamlit as st
import pandas as pd

from database.database import get_all_resumes

st.title("📊 Recruiter Dashboard")

data = get_all_resumes()

columns = [
    "ID",
    "Name",
    "Email",
    "Phone",
    "GitHub",
    "LinkedIn",
    "Skills",
    "ATS Score",
    "Predicted Role",
    "Confidence",
    "Upload Time"
]

df = pd.DataFrame(data, columns=columns)

if df.empty:

    st.warning("No resumes found.")

else:

    st.metric("Total Resumes", len(df))

    st.dataframe(df, use_container_width=True)