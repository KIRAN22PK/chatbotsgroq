🤖 AI Chatbot (Custom Assistant)
📌 Overview:-
This project is a conversational AI chatbot built using Streamlit and Groq API. It supports multiple assistant roles like Tutor, Friend, and Coding Assistant, each maintaining its own conversation history.

🚀 Features:-
Real-time chat interface
Multiple assistant roles
Separate chat memory per role
Reset chat functionality
Fast responses using Groq LLM

⚙️ How It Works (Step-by-Step):-
User selects an assistant role (Tutor/Friend/Coding).
Chat history is stored using Streamlit session state.
User enters a message.
System prompt is generated based on selected role.
Messages are sent to Groq API.
AI generates a response.
Response is displayed and stored in session state.

🧠 Tech Stack:-
Python
Streamlit
Groq API

▶️ How to Run:-
pip install -r requirements.txt
python -m streamlit run app.py