import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

# ---------------------------
# Setup
# ---------------------------
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="AI Content Generator")

st.title("✍️ AI Content Generator")

# ---------------------------
# Inputs
# ---------------------------
topic = st.text_input("Enter Topic")

tone = st.selectbox(
    "Select Tone",
    ["Formal", "Casual", "Technical", "Creative"]
)

format_type = st.selectbox(
    "Content Type",
    ["Blog Post", "LinkedIn Post", "Twitter Thread"]
)

word_limit = st.slider("Word Limit", 50, 1000, 200)

# ---------------------------
# Prompt Builder
# ---------------------------
def build_prompt(topic, tone, format_type, word_limit):
    return f"""
    Generate a {format_type} on the topic: "{topic}".

    Tone: {tone}
    Word limit: {word_limit}

    Guidelines:
    - Make it engaging and clear
    - Keep it structured
    """

# ---------------------------
# Generate Button
# ---------------------------
if st.button("Generate Content"):

    if not topic.strip():
        st.warning("Please enter a topic")
    else:

        prompt = build_prompt(topic, tone, format_type, word_limit)

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a professional content writer."},
                {"role": "user", "content": prompt}
            ]
        )

        content = response.choices[0].message.content

        # ---------------------------
        # Output
        # ---------------------------
        st.subheader("📄 Generated Content")
        st.write(content)

        # Download option
        st.download_button("Download", content)