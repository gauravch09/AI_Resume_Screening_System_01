import streamlit as st
import os

from utils.parser import ResumeParser
from utils.gemini_ai import analyze_resume

UPLOAD_FOLDER = "uploads"

st.title("🤖 AI Resume Feedback")

resume = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

jd = st.text_area("Paste Job Description")

if resume and jd:

    path = os.path.join(
        UPLOAD_FOLDER,
        resume.name
    )

    with open(path, "wb") as f:
        f.write(resume.getbuffer())

    if resume.name.endswith(".pdf"):
        text = ResumeParser.extract_pdf(path)
    else:
        text = ResumeParser.extract_docx(path)

    with st.spinner("Analyzing Resume..."):

        feedback = analyze_resume(
            text,
            jd
        )

    st.markdown(feedback)