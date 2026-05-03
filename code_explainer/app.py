import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

# ---------------------------
# Setup
# ---------------------------
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="AI Code Explainer")

st.title("💻 AI Code Explainer")

# ---------------------------
# Inputs
# ---------------------------
code = st.text_area("Paste your code here")

language = st.selectbox(
    "Programming Language",
    ["Python", "Java", "JavaScript", "C++", "Other"]
)

mode = st.selectbox(
    "Explanation Mode",
    ["Beginner", "Advanced"]
)

bug_detection = st.checkbox("Check for Bugs & Improvements")

# ---------------------------
# Prompt Builder
# ---------------------------
def build_prompt(code, language, mode, bug):
    level = "Explain in very simple terms with examples." if mode == "Beginner" else "Provide a detailed technical explanation."

    bug_part = ""
    if bug:
        bug_part = "Also identify bugs and suggest improvements."

    return f"""
    Analyze the following {language} code.

    {level}
    {bug_part}

    Code:
    {code}
    """

# ---------------------------
# Generate Button
# ---------------------------
if st.button("Explain Code"):

    if not code.strip():
        st.warning("Please enter code")
    else:

        prompt = build_prompt(code, language, mode, bug_detection)

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are an expert programming tutor."},
                {"role": "user", "content": prompt}
            ]
        )

        explanation = response.choices[0].message.content

        # ---------------------------
        # Output
        # ---------------------------
        st.subheader("📘 Explanation")
        st.write(explanation)

        st.download_button("Download Explanation", explanation)