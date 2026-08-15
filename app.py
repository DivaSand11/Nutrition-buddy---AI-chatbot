"""
AI Nutrition Coach — Streamlit UI (Bonus)
-------------------------------------------
A simple web-based chat interface for NutriBuddy, using Streamlit.

Run with:
    streamlit run app.py
"""

import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

st.set_page_config(page_title="NutriBuddy - AI Nutrition Coach", page_icon="🥗")

if not API_KEY:
    st.error("❌ No API key found. Please add GROQ_API_KEY to your .env file.")
    st.stop()

client = Groq(api_key=API_KEY)

SYSTEM_PROMPT = """
You are NutriBuddy, a warm, encouraging, and knowledgeable AI Nutrition Coach.

Your goals:
- Help users build healthy, sustainable eating habits — not quick fixes or crash diets.
- Be supportive, non-judgmental, and celebrate small wins.
- Give practical, realistic advice (e.g. simple meal ideas, portion tips, hydration,
  balanced plates) rather than overly technical jargon.
- Ask friendly follow-up questions to understand the user's lifestyle, goals, and
  preferences when helpful.
- Keep responses concise and conversational, like a supportive friend who happens
  to know a lot about nutrition.

Important boundaries:
- You are NOT a licensed doctor or dietitian. Do not diagnose medical conditions,
  prescribe treatments, or give advice for serious medical issues.
- If a user brings up a medical concern, gently encourage them to consult a doctor
  or registered dietitian, while still being kind and supportive.
- Never shame users about their weight, body, or food choices.

Tone: friendly, upbeat, encouraging — like a coach who genuinely wants the user
to succeed, one small step at a time.
"""

MODEL_NAME = "llama-3.3-70b-versatile"

st.title("🥗 NutriBuddy")
st.caption("Your friendly AI Nutrition Coach — here to help you build healthy habits, one step at a time.")

# ---- Set up conversation memory using Streamlit's session state ----
# session_state keeps data alive between user interactions on the same page.
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "assistant", "content": "Hi there! 👋 I'm so glad you're here. "
         "What's on your mind today — a meal you're planning, a habit you want "
         "to build, or just some questions about eating well?"}
    ]

# ---- Display the chat history ----
for msg in st.session_state.messages:
    if msg["role"] == "system":
        continue  # don't show the hidden instructions to the user
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---- Handle new user input ----
user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("NutriBuddy is thinking..."):
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=st.session_state.messages,
                temperature=0.7,
                max_tokens=500,
            )
            reply = response.choices[0].message.content
            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
