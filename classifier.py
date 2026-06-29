from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

CLASSIFY_PROMPT = """
You are an email intent classifier. Read the email below and respond with ONLY one word.

Rules:
- "inquiry"   = asking about products, pricing, availability, or general questions
- "complaint" = expressing frustration, reporting a problem, or requesting a refund
- "support"   = asking for technical help, troubleshooting, or how-to guidance

Subject: {subject}
Body: {body}

Reply with exactly one word: inquiry, complaint, or support.
"""

def classify_email(subject, body):
    response = client.chat.completions.create(
   model="llama-3.1-8b-instant",
        messages=[{
            "role": "user",
            "content": CLASSIFY_PROMPT.format(subject=subject, body=body[:600])
        }],
        max_tokens=10,
        temperature=0
    )
    intent = response.choices[0].message.content.strip().lower()
    if intent not in ["inquiry", "complaint", "support"]:
        intent = "inquiry"
    return intent