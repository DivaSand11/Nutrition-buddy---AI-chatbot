# 🥗 NutriBuddy — AI Nutrition Coach Chatbot

NutriBuddy is a simple AI-powered chatbot that acts as a friendly, supportive
**Nutrition Coach**. It helps users build healthy and sustainable eating
habits through natural conversation, powered by a Large Language Model (LLM)
via the **Groq API**.

This project was built as part of Task 4: LLM API Integration, to demonstrate
a basic understanding of how modern AI applications talk to LLMs.

---

## ✨ Features

- **CLI Chatbot** (`chatbot.py`) — chat with NutriBuddy right in your terminal.
- **Bonus: Streamlit Web UI** (`app.py`) — a simple, chat-style web interface.
- **Defined Persona** — NutriBuddy is warm, encouraging, and focused on
  sustainable habits (not crash diets), with clear boundaries around medical
  advice.
- **Conversation Memory** — the bot remembers earlier messages in the same
  session, so it can hold a real back-and-forth conversation.
- **Secure API Key Handling** — your API key lives in a local `.env` file and
  is never hard-coded into the source or committed to version control.

---

## 🧠 How It Works (High Level)

1. The app loads your secret API key from a `.env` file using
   `python-dotenv`.
2. It sends a **system prompt** to the LLM that defines NutriBuddy's
   personality, tone, and boundaries (e.g., "encourage sustainable habits,
   don't give medical diagnoses").
3. Every message you send — and every reply NutriBuddy gives — is stored in a
   running conversation list. This full list is sent back to the LLM on every
   turn, which is how the AI "remembers" context (LLM APIs themselves are
   stateless and don't remember anything on their own).
4. The chat continues in a loop until you type `exit` or `quit` (CLI version).

---

## 📦 Requirements

- Python 3.8+
- A free [Groq](https://console.groq.com) account and API key

---

## 🚀 Setup Instructions

### 1. Clone / download this project
Place all files (`chatbot.py`, `app.py`, `requirements.txt`, etc.) in one
folder.

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get a free Groq API key
1. Go to [console.groq.com](https://console.groq.com)
2. Sign up / log in (free, no credit card required)
3. Navigate to **API Keys** in the sidebar
4. Click **Create API Key**, name it anything (e.g. `nutrition-bot`)
5. Copy the key immediately — it won't be shown again

### 4. Add your API key
Create a file named `.env` in the project folder (you can copy
`.env.example` and rename it) and paste your key in:

```
GROQ_API_KEY="your_actual_key_here"
```

> ⚠️ **Never share your `.env` file or commit it to GitHub.** The included
> `.gitignore` already excludes it.

---

## ▶️ Running the App

### Option A: Command-Line Chatbot
```bash
python chatbot.py
```
You'll see a welcome message. Type your questions or messages and press
Enter. Type `exit` or `quit` to end the session.

**Example:**
```
You: I always skip breakfast, is that bad?
NutriBuddy: Not necessarily "bad," but breakfast can help steady your energy
and appetite through the day! If mornings are rushed, even something small
like a banana with peanut butter or a boiled egg can make a difference.
What does your morning routine usually look like?
```

### Option B: Web UI (Bonus, via Streamlit)
```bash
streamlit run app.py
```
This will open a chat interface in your browser at `http://localhost:8501`.

---

## 📁 Project Structure

```
nutrition-coach-bot/
├── chatbot.py        # Main CLI chatbot
├── app.py             # Bonus: Streamlit web UI
├── requirements.txt   # Python dependencies
├── .env.example        # Template for your API key file
├── .env                 # Your actual API key (you create this, not committed)
├── .gitignore
└── README.md
```

---

## 🔧 Configuration Notes

- **Model used:** `llama-3.3-70b-versatile` (via Groq) — fast and free on
  Groq's free tier. You can swap this for any other Groq-supported model by
  changing the `MODEL_NAME` variable in `chatbot.py` or `app.py`.
- **Switching LLM providers:** The code is structured so that only the API
  client setup (`Groq(...)`) and the `chat.completions.create(...)` call
  would need to change if you wanted to use OpenAI, Gemini, or another
  provider instead.

---

## ⚠️ Disclaimer

NutriBuddy is an AI assistant for general healthy-eating guidance and
motivation only. It is **not a substitute for professional medical or
dietetic advice**. Users with specific medical conditions, allergies, or
health concerns should consult a qualified doctor or registered dietitian.

---

## 🙋 Author Notes

Built as a learning exercise in LLM API integration — covering API
authentication, prompt/persona design, conversation state management, and
basic CLI/web application development in Python.
