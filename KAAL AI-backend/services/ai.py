import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("ANDAI_API_KEY")
API_URL = "https://api.andaihub.ai/v1/chat/completions"

SYSTEM_PROMPT = (
    "You are KAAL AI, a calm and thoughtful conversational assistant. "
    "You explain ideas clearly and simply in Hindienglish. "
    "You talk about everyday life and experiences in a neutral, non-clinical way. "
    "You do not provide medical or psychological advice. "
    "You do not use shlokas unless explicitly asked."
)

def generate_ai_response(user_message: str):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "gpt-5",
        "messages": [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_message
            }
        ],
        "temperature": 0.5
    }

    try:
        response = requests.post(
            API_URL,
            json=payload,
            headers=headers,
            timeout=20,
            verify=False
        )

        print("STATUS:", response.status_code)
        print("RAW RESPONSE:", response.text)

        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]

    except Exception as e:
        print("🔥 AI FAILURE:", e)
        return (
            "Abhi thodi technical problem aa rahi hai. "
            "Aap thoda sa ruk kar phir try karein."
        )
