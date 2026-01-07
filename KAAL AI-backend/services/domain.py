import re

def is_spiritual_domain(text: str) -> bool:
    text = text.lower()

    spiritual_keywords = [
        "life", "death", "afterlife", "soul", "karma", "moksha", "dharma",
        "god", "krishna", "gita", "shloka", "bhagavad",
        "fear", "anxiety", "sad", "peace", "purpose",
        "attachment", "desire", "suffering", "truth",
        "guide", "guidance", "meaning"
    ]

    greetings = [
        "hi", "hello", "hey", "bye", "goodbye",
        "how are you", "what can you do", "thank you"
    ]

    all_keywords = spiritual_keywords + greetings

    for keyword in all_keywords:
        # ✅ Match whole words only
        pattern = r"\b" + re.escape(keyword) + r"\b"
        if re.search(pattern, text):
            return True

    return False

