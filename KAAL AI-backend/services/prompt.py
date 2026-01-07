def build_prompt(user_message: str, emotion: str, shloka_data: dict = None, is_spiritual: bool = False):
    if not is_spiritual:
        return f"User: {user_message}. Respond as KAAL-AI in one short, warm sentence."

    # Use exact keys from create_embeddings.py metadata
    sanskrit = shloka_data.get("sanskrit", "N/A")
    translation = shloka_data.get("translation", "N/A")
    advice = shloka_data.get("advice", "N/A")

    return f"""
    You are KAAL-AI. Provide guidance in JSON format based on this Shloka:
    Sanskrit: {sanskrit}
    Meaning: {translation}
    Gita Advice: {advice}

    Respond ONLY in this JSON format:
    {{
        "language": "en",
        "acknowlegment": "...",
        "reflection": "...",
        "shloka": "{sanskrit}",
        "meaning": "{translation}",
        "advice": "{advice}"
    }}
    """