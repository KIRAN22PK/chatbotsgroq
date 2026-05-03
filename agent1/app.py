import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

# Load env
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="Groq Chatbot")

st.title("⚡ Groq AI Chatbot")

# -------------------------------
# Initialize session state
# -------------------------------
if "chats" not in st.session_state:
    st.session_state.chats = {
        "Tutor": [],
        "Friend": [],
        "Coding Assistant": []
    }

# -------------------------------
# Sidebar
# -------------------------------
st.sidebar.title("Settings")

agent = st.sidebar.selectbox(
    "Choose Assistant",
    ["Tutor", "Friend", "Coding Assistant"]
)

# Reset button (only current agent)
if st.sidebar.button("Reset Current Chat"):
    st.session_state.chats[agent] = []

# -------------------------------
# System Prompt
# -------------------------------
def get_system_prompt(role):
    prompts = {
        "Tutor": "You are a helpful tutor who explains concepts simply with examples.",
        "Friend": "You are casual, fun, and friendly. Talk like a close friend.",
        "Coding Assistant": "You are an expert programmer helping debug and explain code."
    }
    return prompts.get(role, "You are a helpful assistant.")

# -------------------------------
# Get current chat
# -------------------------------
messages = st.session_state.chats[agent]

# -------------------------------
# Display chat
# -------------------------------
for msg in messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -------------------------------
# Input
# -------------------------------
if prompt := st.chat_input("Ask something..."):

    # Store user message
    messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    # Prepare messages for API
    api_messages = [
        {"role": "system", "content": get_system_prompt(agent)}
    ] + messages

    # -------------------------------
    # GROQ API CALL
    # -------------------------------
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",   # ✅ latest model
        messages=api_messages
    )

    reply = response.choices[0].message.content

    # Store response
    messages.append({"role": "assistant", "content": reply})

    with st.chat_message("assistant"):
        st.markdown(reply)