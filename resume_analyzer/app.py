import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv
import PyPDF2
import re

# ---------------------------
# Setup
# ---------------------------
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="AI Resume Analyzer")

st.title("📄 AI Resume Analyzer")

# ---------------------------
# PDF Text Extraction
# ---------------------------
def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# ---------------------------
# Simple Skill Matching
# ---------------------------
def extract_keywords(text):
    words = re.findall(r'\b\w+\b', text.lower())
    return set(words)

def calculate_match_score(resume, jd):
    resume_words = extract_keywords(resume)
    jd_words = extract_keywords(jd)

    if not jd_words:
        return 0

    match = resume_words.intersection(jd_words)
    score = (len(match) / len(jd_words)) * 100

    return round(score, 2), match

# ---------------------------
# Inputs
# ---------------------------
uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")
job_description = st.text_area("Paste Job Description")

# ---------------------------
# Analyze Button
# ---------------------------
if st.button("Analyze Resume"):

    if not uploaded_file or not job_description.strip():
        st.warning("Please upload resume and enter job description")
    else:
        resume_text = extract_text_from_pdf(uploaded_file)

        # ---------------------------
        # Match Score
        # ---------------------------
        score, matched_words = calculate_match_score(resume_text, job_description)

        st.subheader("📊 Match Score")
        st.metric(label="ATS Match %", value=f"{score}%")

        # ---------------------------
        # LLM Feedback
        # ---------------------------
        prompt = f"""
        Analyze this resume against the job description.

        Resume:
        {resume_text}

        Job Description:
        {job_description}

        Provide:
        1. Missing skills
        2. Improvement suggestions
        3. Better resume bullet points
        """

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are an expert ATS resume reviewer."},
                {"role": "user", "content": prompt}
            ]
        )

        result = response.choices[0].message.content

        # ---------------------------
        # Output
        # ---------------------------
        st.subheader("🧠 AI Feedback")
        st.write(result)

        st.subheader("✅ Matched Keywords")
        st.write(", ".join(list(matched_words)[:30]))