"""
AI Nutrition Coach — CLI Chatbot
----------------------------------
A simple command-line chatbot that acts as a friendly, supportive
Nutrition Coach, powered by the Groq LLM API.

How it works (in plain English):
1. We load a secret API key from a hidden .env file (never from code).
2. We give the AI a "personality" using a system prompt.
3. We keep a running list of the conversation so the AI remembers
   what was said earlier in the same session.
4. We loop forever, asking the user for a message, until they type
   "exit" or "quit".
"""

import os
import sys
from dotenv import load_dotenv
from groq import Groq

# ---------------------------------------------------------------------
# STEP 1: Load the secret API key from the .env file
# ---------------------------------------------------------------------
load_dotenv()  # reads the .env file in this folder and loads its variables

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    print("❌ ERROR: No API key found.")
    print("   Please create a '.env' file in this folder with the line:")
    print('   GROQ_API_KEY="your_key_here"')
    sys.exit(1)

client = Groq(api_key=API_KEY)

# ---------------------------------------------------------------------
# STEP 2: Define the Nutrition Coach's personality (system prompt)
# ---------------------------------------------------------------------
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
  prescribe treatments, or give advice for serious medical issues (eating disorders,
  diabetes management, allergies requiring medical supervision, etc.).
- If a user brings up a medical concern, gently encourage them to consult a doctor
  or registered dietitian, while still being kind and supportive.
- Never shame users about their weight, body, or food choices.

Tone: friendly, upbeat, encouraging — like a coach who genuinely wants the user
to succeed, one small step at a time.
"""

# ---------------------------------------------------------------------
# STEP 3: Set up conversation memory
# ---------------------------------------------------------------------
# This list stores the whole conversation so far. The API is "stateless"
# (it forgets everything between calls), so WE have to resend the full
# history every single time to give the AI context/memory.
conversation_history = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

MODEL_NAME = "llama-3.3-70b-versatile"  # a free, fast Groq model


def get_ai_response(user_message: str) -> str:
    """Send the user's message (plus full history) to the LLM and return its reply."""
    conversation_history.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=conversation_history,
        temperature=0.7,
        max_tokens=500,
    )

    ai_reply = response.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": ai_reply})
    return ai_reply


def main():
    print("=" * 60)
    print("🥗  Welcome to NutriBuddy — your AI Nutrition Coach!")
    print("    Type your message and press Enter.")
    print("    Type 'exit' or 'quit' anytime to end the chat.")
    print("=" * 60)

    # A friendly opening message so the chat doesn't start empty
    print("\nNutriBuddy: Hi there! 👋 I'm so glad you're here. What's on your"
          " mind today — a meal you're planning, a habit you want to build,"
          " or just some questions about eating well?\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ("exit", "quit"):
            print("\nNutriBuddy: Take care! Remember, small consistent steps"
                  " beat perfection every time. See you next time! 🌱")
            break

        if not user_input:
            continue  # ignore empty messages, just ask again

        try:
            reply = get_ai_response(user_input)
            print(f"\nNutriBuddy: {reply}\n")
        except Exception as e:
            print(f"\n⚠️ Something went wrong talking to the AI: {e}\n")


if __name__ == "__main__":
    main()
