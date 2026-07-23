import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Analytics Dashboard", layout="wide")

st.title("📊 ATS Analytics Dashboard")

csv_file = "Resume_Ranking.csv"

if not os.path.exists(csv_file):
    st.warning("No ranking data found. Please generate Resume Ranking first.")
    st.stop()

df = pd.read_csv(csv_file)

# ===========================
# Metrics
# ===========================

total = len(df)
highest = df["ATS Score"].max()
average = round(df["ATS Score"].mean(), 2)

c1, c2, c3 = st.columns(3)

c1.metric("Total Candidates", total)
c2.metric("Highest ATS Score", f"{highest}%")
c3.metric("Average ATS Score", f"{average}%")

st.write("---")

# ===========================
# Bar Chart
# ===========================

st.subheader("Candidate ATS Scores")

fig = px.bar(
    df,
    x="Candidate",
    y="ATS Score",
    text="ATS Score",
    title="ATS Score Comparison"
)

st.plotly_chart(fig, use_container_width=True)

# ===========================
# Pie Chart
# ===========================

st.subheader("Candidate Share")

fig2 = px.pie(
    df,
    names="Candidate",
    values="ATS Score",
    title="ATS Score Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

# ===========================
# Top Candidates
# ===========================

st.subheader("🏆 Top Candidates")

top = df.sort_values(
    by="ATS Score",
    ascending=False
)

st.dataframe(
    top,
    use_container_width=True
)