🚀 AI Projects Portfolio

This repository contains a collection of AI-powered applications built using Python, Streamlit, and Groq API. These projects demonstrate practical implementations of Generative AI for real-world use cases.

📌 Projects Included
🤖 AI Chatbot (Custom Assistant)
Multi-role chatbot (Tutor, Friend, Coding Assistant)
Maintains separate conversation history
Real-time interaction using LLM
📝 Text Summarizer
Summarizes long text and PDF documents
Supports short, medium, and detailed summaries
Bullet-point summary option
📄 Resume Analyzer
Compares resume with job description
Provides ATS match score (%)
Suggests improvements and missing skills
✍️ Content Generator
Generates Blog posts, LinkedIn content, and Twitter threads
Tone customization (Formal, Casual, Technical, Creative)
Word limit control
💻 Code Explainer Tool
Explains code in simple language
Beginner and advanced modes
Bug detection and suggestions
🧠 Tech Stack
Python
Streamlit
Groq API (LLM)
PyPDF2 (for PDF parsing)
⚙️ Project Structure
ai-projects/
│── chatbot/
│── summarizer/
│── resume-analyzer/
│── content-generator/
│── code-explainer/
▶️ How to Run Any Project
Clone the repository:
git clone https://github.com/your-username/ai-projects.git
Navigate to any project:
cd chatbot
Install dependencies:
pip install -r requirements.txt
Add your API key:
Create a .env file:
GROQ_API_KEY=your_api_key_here
Run the app:
python -m streamlit run app.py
🔐 Environment Variables

Each project requires a Groq API key.

You can get it from: https://console.groq.com/