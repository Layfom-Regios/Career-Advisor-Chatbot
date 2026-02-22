🎯 AI Career Advisor Chatbot

A production-ready, domain-specific chatbot built using Google Gemini API and Streamlit.
The chatbot provides structured, realistic, and personalized career guidance for students and professionals.

🚀 Features

Multi-turn conversation memory
Structured and intelligent career advice
Secure API key management using environment variables
Modular backend architecture
Logging and error handling
Token usage control
Interactive Streamlit UI
AWS EC2 deployment ready

🏗 Project Structure
career-advisor-chatbot/
│
├── app.py                      # Streamlit UI
│
├── backend/
│   ├── gemini_client.py        # Gemini API integration
│   ├── conversation_manager.py # Conversation memory
│
├── prompts/
│   ├── system_prompt.py        # System prompt rules
│   ├── prompt_builder.py       # Prompt construction
│
├── config/
│   ├── settings.py             # Configuration file
│
├── utils/
│   ├── logger.py               # Logging system
│
├── requirements.txt
├── README.md
└── .gitignore
🧠 Technical Highlights
1️⃣ Gemini API Integration

Secure key handling via .env
Modular API client
Exception handling with fallback response
Logging of API calls and errors

2️⃣ Multi-Turn Memory

Structured role-based chat history
Session-based memory management
Context preserved across messages
Token control using history trimming

3️⃣ Prompt Engineering

Domain-specific system prompt
Structured response format
Realistic and safe career advice
Intelligent personalization

4️⃣ Clean Architecture

Separation of UI and backend
Config-driven design
No hardcoded credentials

🛠 Tech Stack

Python
Google Gemini API
Streamlit
Loguru (Logging)
python-dotenv

🔐 Environment Setup

Create a .env file in the root folder:

GEMINI_API_KEY=your_api_key
MODEL_NAME=gemini-1.5-flash
MAX_HISTORY=6

⚠ Do not commit .env to GitHub.

⚙ Installation
1. Clone the repository
git clone https://github.com/YOUR_USERNAME/production-career-advisor-genai.git
cd production-career-advisor-genai
2. Create virtual environment
python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows
3. Install dependencies
pip install -r requirements.txt
4. Run the app
streamlit run app.py

Open:

http://localhost:8501
☁ Deployment

The application is designed for deployment on AWS EC2 with:

Public IP access
Environment variable configuration
Security group setup
Background execution