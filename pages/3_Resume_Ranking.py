import streamlit as st
import pandas as pd
import os

from utils.parser import ResumeParser
from utils.extractor import extract_name
from utils.ats import ATS

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

st.title("🏆 Resume Ranking System")

jd = st.text_area(
    "Paste Job Description"
)

uploaded_files = st.file_uploader(
    "Upload Multiple Resumes",
    type=["pdf", "docx"],
    accept_multiple_files=True
)

if uploaded_files and jd:

    candidates = []

    for file in uploaded_files:

        path = os.path.join(
            UPLOAD_FOLDER,
            file.name
        )

        with open(path, "wb") as f:
            f.write(file.getbuffer())

        if file.name.endswith(".pdf"):
            text = ResumeParser.extract_pdf(path)
        else:
            text = ResumeParser.extract_docx(path)

        result = ATS.calculate_score(
            text,
            jd
        )

        candidates.append({

            "Candidate": extract_name(text),

            "ATS Score": result["score"]

        })

    ranking = ATS.rank_candidates(candidates)

    df = pd.DataFrame(ranking)

    df.index += 1

    st.subheader("🏆 Candidate Ranking")

    st.dataframe(
        df,
        use_container_width=True
    )

    winner = df.iloc[0]

    st.success(

        f"🥇 Best Candidate : "
        f"{winner['Candidate']} "
        f"({winner['ATS Score']}%)"

    )

    df.to_csv(
    "Resume_Ranking.csv",
    index=False
)

    csv = df.to_csv(index=False)

    st.download_button(

        "Download Ranking",

        csv,

        "Resume_Ranking.csv",

        "text/csv"

    )