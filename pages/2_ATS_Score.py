import streamlit as st
import os

from utils.parser import ResumeParser
from utils.ats import ATS

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

st.title("🎯 ATS Score Calculator")

resume = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

jd = st.text_area(
    "Paste Job Description"
)

if resume and jd:

    path = os.path.join(
        UPLOAD_FOLDER,
        resume.name
    )

    with open(path, "wb") as f:
        f.write(resume.getbuffer())

    if resume.name.endswith(".pdf"):
        resume_text = ResumeParser.extract_pdf(path)
    else:
        resume_text = ResumeParser.extract_docx(path)

    result = ATS.calculate_score(
        resume_text,
        jd
    )

    st.header("ATS Result")

    st.metric(
        "ATS Score",
        f"{result['score']} %"
    )

    st.progress(result["score"] / 100)

    st.write("---")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Matched Skills")

        if result["matched"]:
            for skill in result["matched"]:
                st.success(skill)
        else:
            st.warning("No skills matched")

    with col2:

        st.subheader("Missing Skills")

        if result["missing"]:
            for skill in result["missing"]:
                st.error(skill)
        else:
            st.success("No missing skills")

    st.write("---")

    st.subheader("Resume Skills")

    st.write(", ".join(result["resume_skills"]))

    st.subheader("Job Description Skills")

    st.write(", ".join(result["jd_skills"]))