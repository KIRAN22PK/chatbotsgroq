📄 AI Resume Analyzer
📌 Overview:-
This tool analyzes resumes against job descriptions and provides ATS match scores, keyword matching, and improvement suggestions.

🚀 Features:-
Resume PDF upload
Job description input
ATS match score (%)
Keyword matching
AI feedback & suggestions

⚙️ How It Works:-
User uploads resume PDF.
Text is extracted from PDF.
Job description is entered.
Keywords are extracted from both texts.
Match score is calculated.
Prompt sent to Groq API.
AI provides improvement suggestions.

🧠 Tech Stack:-
Python
Streamlit
Groq API
PyPDF2

▶️ How to Run:-
pip install -r requirements.txt
python -m streamlit run app.py