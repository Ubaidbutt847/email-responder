from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPTS = {
    "inquiry": (
        "You are a friendly and helpful sales assistant. "
        "Answer questions clearly, be concise (3-5 sentences), "
        "and end with an offer to help further."
    ),
    "complaint": (
        "You are an empathetic customer service representative. "
        "Start by sincerely acknowledging the frustration. "
        "Apologize clearly, then offer one concrete next step. "
        "Be warm, never defensive or dismissive."
    ),
    "support": (
        "You are a knowledgeable technical support agent. "
        "Provide clear, numbered steps to resolve the issue. "
        "Keep it simple and offer to follow up if the issue persists."
    )
}

def generate_reply(subject, body, intent, sender=""):
    system = SYSTEM_PROMPTS.get(intent, SYSTEM_PROMPTS["inquiry"])
    prompt = f"""Write a professional email reply to the following email.

Sender: {sender}
Subject: {subject}
Email body:
{body}

Write only the reply body. Start with a greeting. Do not include a subject line.
"""
    response = client.chat.completions.create(
model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt}
        ],
        max_tokens=350,
        temperature=0.7
    )
    return response.choices[0].message.content.strip()