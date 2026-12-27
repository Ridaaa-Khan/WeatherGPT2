import requests


def geocode(city_name):
    """Turn a city name into latitude, longitude, and a clean display name."""
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": city_name, "count": 1}
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    results = data.get("results")
    if not results:
        return None

    place = results[0]
    return {
        "name": place.get("name"),
        "country": place.get("country"),
        "latitude": place["latitude"],
        "longitude": place["longitude"],
    }


def fetch_forecast(latitude, longitude):
    """Get today's live weather for one location."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m",
        "hourly": "temperature_2m,precipitation_probability,precipitation,weather_code",
        "forecast_days": 1,
        "timezone": "auto",
    }
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def get_weather_for_city(city_name):
    """Full path: city name → location → forecast. Returns None if city is unknown."""
    place = geocode(city_name)
    if place is None:
        return None

    forecast = fetch_forecast(place["latitude"], place["longitude"])
    return {"place": place, "forecast": forecast}


if __name__ == "__main__":
    result = get_weather_for_city("Mumbai")
    if result is None:
        print("City not found.")
    else:
        print(result["place"])
        print(result["forecast"]["current"])
