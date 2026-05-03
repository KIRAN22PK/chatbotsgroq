📝 AI Text Summarizer
📌 Overview:-
This application summarizes long text or PDF documents into concise, meaningful content using AI.

🚀 Features:-
Text input summarization
PDF upload support
Summary length control
Bullet-point summaries

⚙️ How It Works:-
User inputs text or uploads a PDF.
PDF text is extracted using PyPDF2.
User selects summary type (Short/Medium/Detailed).
Prompt is generated accordingly.
Request sent to Groq API.
AI returns summarized content.
Output displayed on UI.

🧠 Tech Stack:-
Python
Streamlit
Groq API
PyPDF2

▶️ How to Run:-
pip install -r requirements.txt
python -m streamlit run app.py