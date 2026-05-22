# 🤖 SAIntellect Live Website AI Chatbot

An AI-powered chatbot that dynamically reads live website data from SAIntellect Solutions and answers user queries using LLM integration.

The chatbot supports:

- ✅ Live website scraping
- ✅ AI-generated responses
- ✅ Voice input
- ✅ Voice output
- ✅ Animated chatbot UI
- ✅ FastAPI backend
- ✅ Streamlit frontend

---

# 🚀 Features

## 🔹 Live Website Data Fetching

The chatbot dynamically scrapes:

https://saintellectsolutions.com/

and uses the extracted content to answer user questions.

---

## 🔹 AI Integration

Uses:

- GROQ API
- LLaMA3 Model

for intelligent contextual responses.

---

## 🔹 Voice Assistant

Supports:

- 🎤 Speech-to-text
- 🔊 Text-to-speech

Users can ask questions using voice and receive spoken responses.

---

## 🔹 Animated UI

Frontend built using Streamlit with:

- Modern UI
- Typing animation
- Chat history
- Loading animation

---

# 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI |
| AI Model | GROQ LLaMA3 |
| Web Scraping | BeautifulSoup |
| Voice Recognition | SpeechRecognition |
| Voice Output | Browser SpeechSynthesis |

---

# 📂 Project Structure

```text
SaiIntellucte_website-chatbot/
│
├── backend/
│   ├── main.py
│   ├── scraper.py
│   ├── ai.py
│
├── frontend/
│   ├── app.py
│
├── requirements.txt
│
└── README.md
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone <your-repository-url>
```

---

## 2️⃣ Navigate to Project Folder

```bash
cd SaiIntellucte_website-chatbot
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run Backend

Open terminal inside backend folder:

```bash
cd backend
```

Run FastAPI server:

```bash
uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger API Docs:

```text
http://127.0.0.1:8000/docs
```

---

# ▶️ Run Frontend

Open another terminal:

```bash
cd frontend
```

Run Streamlit app:

```bash
streamlit run app.py
```

Frontend URL:

```text
http://localhost:8501
```

---

# 🎤 Voice Assistant Setup

If PyAudio installation fails on Windows:

```bash
pip install pipwin
pipwin install pyaudio
```

---

# 💡 Example Questions

```text
Tell me about the company
```

```text
What services does SAIntellect provide?
```

```text
Does the company provide AI solutions?
```

```text
What technologies are used?
```

---

# 🔄 System Workflow

```text
User Question
      ↓
Streamlit Frontend
      ↓
FastAPI Backend
      ↓
Live Website Scraping
      ↓
LLM Processing
      ↓
AI Response
      ↓
Voice + Animated Reply
```

---

# 📸 Demo Features

✅ Live website AI chatbot

✅ Real-time website scraping

✅ Voice-enabled assistant

✅ Animated chatbot interface

✅ Typing effect

✅ AI-generated responses

✅ Full-stack AI integration

---

# 📌 Future Improvements

- Multi-page website crawling
- RAG-based retrieval system
- Database chat history
- Authentication system
- WhatsApp integration
- Deployment on AWS/Render

---

# 👨‍💻 Developer

Suryakanta Barik

Integrated MCA Student  
AI/ML & Backend Developer

---

# 📄 License

This project is developed for educational and assignment/demo purposes.