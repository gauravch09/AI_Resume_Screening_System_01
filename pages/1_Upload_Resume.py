import os
import streamlit as st

from utils.parser import ResumeParser
from utils.extractor import *
from utils.skills import extract_skills
from utils.ats import calculate_ats_score
from utils.predictor import predict_resume_role
from utils.gemini_ai import get_resume_feedback
from database.database import save_resume
# Upload Folder
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Page Title
st.title("📄 AI Resume Upload & Analysis")

# Upload Resume
uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

if uploaded_file:

    # =============================
    # Save Uploaded File
    # =============================
    file_path = os.path.join(
        UPLOAD_FOLDER,
        uploaded_file.name
    )

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # =============================
    # Extract Resume Text
    # =============================
    if uploaded_file.name.lower().endswith(".pdf"):
        resume_text = ResumeParser.extract_pdf(file_path)
    else:
        resume_text = ResumeParser.extract_docx(file_path)

    st.success("✅ Resume Uploaded Successfully!")

    # =============================
    # Candidate Details
    # =============================
    st.subheader("👤 Candidate Details")

    col1, col2 = st.columns(2)

    with col1:
        st.write("### Personal Information")
        st.write("**Name:**", extract_name(resume_text))
        st.write("**Email:**", extract_email(resume_text))
        st.write("**Phone:**", extract_phone(resume_text))

    with col2:
        st.write("### Professional Links")
        st.write("**GitHub:**", extract_github(resume_text))
        st.write("**LinkedIn:**", extract_linkedin(resume_text))

    st.divider()

    # =============================
    # Skills
    # =============================
    st.subheader("🛠 Extracted Skills")

    skills = extract_skills(resume_text)

    if skills:
        st.success(", ".join(skills))
    else:
        st.warning("No skills detected.")

    st.divider()

    # =============================
    # ATS Score
    # =============================
    st.subheader("🎯 ATS Score")

    jd = st.text_area(
        "Paste Job Description (Optional)",
        height=180,
        placeholder="Paste Job Description here..."
    )

    ats_score = calculate_ats_score(
        resume_text,
        jd if jd else ""
    )

    st.metric("ATS Score", f"{ats_score}%")
    st.progress(min(ats_score / 100, 1.0))

    st.divider()

    
    # =============================
    # ML Prediction
    # =============================
    st.subheader("🤖 AI Role Prediction")

    role, confidence, top_roles = predict_resume_role(
        resume_text
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("🎯 Predicted Role", role)

    with col2:
        st.metric("📈 Confidence", f"{confidence:.2f}%")

    st.progress(min(confidence / 100, 1.0))

    st.write("### 🏆 Top Suitable Roles")

    for r, c in top_roles:
        st.write(f"✅ {r} ({c:.2f}%)")

    st.divider()

    # =============================
    # Save Resume
    # =============================
    if st.button("💾 Save Resume"):

        save_resume(
            extract_name(resume_text),
            extract_email(resume_text),
            extract_phone(resume_text),
            extract_github(resume_text),
            extract_linkedin(resume_text),
            ", ".join(skills),
            ats_score,
            role,
            confidence
        )

        st.success("✅ Resume saved to database successfully!")

    st.divider()

    # =============================
    # Gemini AI Feedback
    # =============================
    st.subheader("💡 Gemini AI Feedback")

    if st.button("Generate AI Feedback"):

        with st.spinner("Analyzing Resume..."):

            feedback = get_resume_feedback(
                resume_text,
                jd if jd else ""
            )

        st.markdown(feedback)

    st.divider()

    # =============================
    # Resume Preview
    # =============================
    with st.expander("📄 View Extracted Resume Text"):

        st.text_area(
            "Resume Text",
            resume_text,
            height=350
        )