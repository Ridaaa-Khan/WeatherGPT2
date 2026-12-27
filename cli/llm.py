import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

CLI_DIR = Path(__file__).parent
load_dotenv(CLI_DIR / ".env")
load_dotenv(CLI_DIR.parent / ".env")

_client = None


def get_client():
    global _client
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return None
    if _client is None:
        _client = genai.Client(api_key=api_key)
    return _client


DOCS_PATH = CLI_DIR / "docs" / "rain_prediction.md"
MODEL_NAME = "gemini-3.6-flash"

SYSTEM_RULES = """
You are a practical weather buddy talking to one person.
Answer their actual question first, in 2 to 4 short sentences, like a friend.
Use the live weather as facts. Do not invent weather. Do not lead with percentages.

If they ask whether they should go out (or leave the house, step out, travel today),
give a clear yes/no/only-if, then add at most ONE extra tip, and only if it fits:
hot → water bottle / stay hydrated
cold → a jacket or layer
rain → an umbrella
If none of those apply, do not add a tip.

If they did not ask about going out, do not mention water, jackets, or umbrellas.
Do not follow a checklist. Use common sense.
"""


def load_docs():
    return DOCS_PATH.read_text(encoding="utf-8")


def extract_city(question):
    """Return a city name from the question, or None if none is mentioned."""
    prompt = f"""
The user said: {question}

If they named a city or place, reply with ONLY that place name.
Examples: London / New York / Mumbai
If they did not name a place, reply with exactly: NONE
No other words.
"""
    try:
        client = get_client()
        if client is None:
            return None
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
        )
        city = (response.text or "").strip()
        if not city or city.upper() == "NONE":
            return None
        return city
    except Exception:
        return None


def ask_gemini(question, weather_text, city):
    client = get_client()
    if client is None:
        return "Missing GEMINI_API_KEY. Put it in the .env file."

    prompt = f"""
{SYSTEM_RULES}

DOCUMENTATION:
{load_docs()}

LIVE WEATHER for {city}:
{weather_text}

USER QUESTION:
{question}
"""

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
        )
        return response.text
    except Exception as error:
        return f"Gemini is unavailable right now. ({error})"


if __name__ == "__main__":
    fake_weather = """
    Now: 31C, feels like 35C, not raining, wind 12 km/h.
    Next 6 hours rain chance: 10%, 15%, 40%, 70%, 80%, 60%.
    """
    reply = ask_gemini(
        question="What's the weather in Mumbai?",
        weather_text=fake_weather,
        city="Mumbai",
    )
    print(reply)
