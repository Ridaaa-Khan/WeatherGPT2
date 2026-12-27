from llm import ask_gemini, extract_city
from weather import get_weather_for_city


def weather_to_text(result):
    """Turn the API JSON into a short note for Gemini. The user never sees this."""
    place = result["place"]
    current = result["forecast"]["current"]
    hourly = result["forecast"].get("hourly", {})
    rain_chances = hourly.get("precipitation_probability", [])[:6]
    temps = hourly.get("temperature_2m", [])[:6]

    return f"""
City: {place.get("name")}, {place.get("country")}
Now: {current.get("temperature_2m")}C, feels like {current.get("apparent_temperature")}C
Rain falling now: {current.get("precipitation")}
Wind: {current.get("wind_speed_10m")} km/h
Next 6 hours rain chance: {rain_chances}
Next 6 hours temperature: {temps}
"""


def main():
    print("Weather buddy. Type quit to exit.")
    print("Type city <name> to change city, for example: city Delhi")
    print()

    city = input("Which city? ").strip()
    if not city or city.lower() in {"quit", "exit"}:
        print("Bye.")
        return

    while True:
        question = input("You: ").strip()
        if not question:
            continue
        if question.lower() in {"quit", "exit"}:
            print("Bye.")
            break

        if question.lower().startswith("city "):
            new_city = question[5:].strip()
            if new_city:
                city = new_city
                print(f"Okay, using {city}.")
            continue

        maybe_new_place = any(
            word in question.lower()
            for word in (" in ", " for ", " at ")
        )

        if maybe_new_place:
            mentioned_city = extract_city(question)
            if mentioned_city:
                city = mentioned_city

        result = get_weather_for_city(city)
        if result is None:
            print("Bot: I could not find that city. Type: city <name>")
            continue

        weather_text = weather_to_text(result)
        place_name = result["place"].get("name", city)
        reply = ask_gemini(question, weather_text, place_name)
        print(f"Bot: {reply}")


if __name__ == "__main__":
    main()
