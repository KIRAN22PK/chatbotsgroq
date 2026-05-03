import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv
import PyPDF2

# Load env
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="Text Summarizer")

st.title("📝 AI Text Summarizer")

# ---------------------------
# Sidebar options
# ---------------------------
st.sidebar.title("Settings")

summary_type = st.sidebar.selectbox(
    "Summary Length",
    ["Short", "Medium", "Detailed"]
)

bullet_points = st.sidebar.checkbox("Bullet Point Summary")

# ---------------------------
# PDF Upload
# ---------------------------
uploaded_file = st.file_uploader("Upload PDF (optional)", type="pdf")

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

pdf_text = ""
if uploaded_file:
    pdf_text = extract_text_from_pdf(uploaded_file)
    st.success("PDF loaded successfully!")

# ---------------------------
# Text Input
# ---------------------------
user_text = st.text_area("Enter text to summarize")

# Combine PDF + Text
final_text = pdf_text + "\n" + user_text

# ---------------------------
# Prompt Builder
# ---------------------------
def build_prompt(text, summary_type, bullet):
    length_map = {
        "Short": "Summarize in 3-4 lines.",
        "Medium": "Summarize in 8-10 lines.",
        "Detailed": "Provide a detailed summary."
    }

    bullet_instruction = "Use bullet points." if bullet else ""

    return f"""
    {length_map[summary_type]}
    {bullet_instruction}
    Text:
    {text}
    """

# ---------------------------
# Summarize Button
# ---------------------------
if st.button("Summarize"):

    if not final_text.strip():
        st.warning("Please enter text or upload a PDF")
    else:

        prompt = build_prompt(final_text, summary_type, bullet_points)

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a helpful summarization assistant."},
                {"role": "user", "content": prompt}
            ]
        )

        summary = response.choices[0].message.content

        st.subheader("📌 Summary")
        st.write(summary)