import os
import streamlit as st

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

    # Save Uploaded Resume
    path = os.path.join(
        UPLOAD_FOLDER,
        resume.name
    )

    with open(path, "wb") as f:
        f.write(resume.getbuffer())

    # Extract Resume Text
    if resume.name.lower().endswith(".pdf"):
        resume_text = ResumeParser.extract_pdf(path)
    else:
        resume_text = ResumeParser.extract_docx(path)

    # Calculate ATS
    result = ATS.calculate_score(
        resume_text,
        jd
    )

    # Debug (remove later)
    st.write("DEBUG:", result)

    st.header("📊 ATS Result")

    st.metric(
        "ATS Score",
        f"{result.get('score', 0)} %"
    )

    st.progress(result.get("score", 0) / 100)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("✅ Matched Skills")

        matched = result.get("matched", [])

        if matched:
            for skill in matched:
                st.success(skill)
        else:
            st.warning("No matched skills")

    with col2:

        st.subheader("❌ Missing Skills")

        missing = result.get("missing", [])

        if missing:
            for skill in missing:
                st.error(skill)
        else:
            st.success("No missing skills")

    st.divider()

    st.subheader("🛠 Resume Skills")

    resume_skills = result.get("resume_skills", [])

    if resume_skills:
        st.write(", ".join(resume_skills))
    else:
        st.warning("Resume skills not found.")

    st.divider()

    st.subheader("📄 Job Description Skills")

    jd_skills = result.get("jd_skills", [])

    if jd_skills:
        st.write(", ".join(jd_skills))
    else:
        st.warning("Job description skills not found.")