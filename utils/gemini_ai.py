import os
from dotenv import load_dotenv
import google.generativeai as genai
from utils.gemini_ai import get_resume_feedback

# Load Environment Variables
load_dotenv()

# Configure Gemini API
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Load Model
model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def analyze_resume(resume_text, jd_text=""):
    """
    Analyze Resume using Gemini AI.
    """

    prompt = f"""
You are an ATS Resume Expert.

Analyze the following resume against the given job description.

Return your response in Markdown.

# Resume Summary

# Strengths

# Weaknesses

# Missing Skills

# ATS Improvement Suggestions

# Interview Readiness

Resume:

{resume_text}

Job Description:

{jd_text}
"""

    try:

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        return f"❌ Gemini Error: {e}"


# Wrapper Function
def get_resume_feedback(resume_text, jd_text=""):
    """
    Used by Upload_Resume.py
    """
    return analyze_resume(
        resume_text,
        jd_text
    )