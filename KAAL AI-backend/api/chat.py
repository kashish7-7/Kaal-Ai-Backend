from fastapi import APIRouter
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel

from services.shloka import get_relevant_shloka
from services.ai import generate_ai_response

router = APIRouter()


class ChatRequest(BaseModel):
    message: str


SHLOKA_KEYWORDS = [
    "shloka",
    "shlok",
    "geeta",
    "gita",
    "bhagavad gita",
    "sanskrit verse",
    "quote a shloka",
    "help me",
    "guide me"
    "Assist me"
"Support me"
"Aid me"
"Lend me a hand"

"Could you help me?"
"I need some help"
"Can you assist me?"
"I could use some help"

"I'm struggling"
"I need support"
"I need someone to help me"
"I'm stuck"

"Thoda help chahiye"
"Mujhe madad chahiye"
"Help kar do"
"Thoda support chahiye"

"Direct me"
"Instruct me"
"Advise me"
"Show me the way"

"Lead me"
"Mentor me"
"Help me understand"
"Walk me through this"

"Give me direction"
"Help me figure this out"
"I need guidance"
"I don't know what to do next"

"Thoda guide karo"
"Direction de do"
"Samjha do"
"Bata do kya karna hai"

]


def wants_shloka(text: str) -> bool:
    text = text.lower()
    return any(k in text for k in SHLOKA_KEYWORDS)


@router.post("/chat", response_class=PlainTextResponse)
def chat(req: ChatRequest):
    user_message = req.message.strip()

    if wants_shloka(user_message):
        shloka = get_relevant_shloka(user_message)
        reply = generate_ai_response(f"{user_message}\n\n{shloka}")
        return reply

    reply = generate_ai_response(user_message)
    return reply
