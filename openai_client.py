import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from config import MODEL_NAME, TRANSLATION_SYSTEM_PROMPT, get_correction_prompt

load_dotenv()


def get_api_key() -> str | None:
    key = os.getenv("OPENAI_API_KEY")
    if key and key.strip():
        return key.strip()

    try:
        import streamlit as st

        if hasattr(st, "secrets") and "OPENAI_API_KEY" in st.secrets:
            secret_key = str(st.secrets["OPENAI_API_KEY"]).strip()
            if secret_key:
                return secret_key
    except Exception:
        pass

    return None


def chat_completion(messages: list[dict]) -> str:
    api_key = get_api_key()
    if not api_key:
        raise ValueError("OPENAI_API_KEY is not set")

    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
    )
    return response.choices[0].message.content or ""


def get_correction(
    user_text: str, theme_id: str, correction_strictness: str
) -> dict[str, str]:
    api_key = get_api_key()
    if not api_key:
        raise ValueError("OPENAI_API_KEY is not set")

    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": get_correction_prompt(theme_id, correction_strictness),
            },
            {"role": "user", "content": user_text},
        ],
        response_format={"type": "json_object"},
    )
    raw = response.choices[0].message.content or "{}"
    data = json.loads(raw)

    suggested = str(data.get("suggested", "")).strip()
    notes = str(data.get("notes", "")).strip()
    if not suggested and not notes:
        raise ValueError("Correction response is empty")

    return {"suggested": suggested, "notes": notes}


def get_translation(english_text: str) -> str:
    messages = [
        {"role": "system", "content": TRANSLATION_SYSTEM_PROMPT},
        {"role": "user", "content": english_text},
    ]
    return chat_completion(messages)
