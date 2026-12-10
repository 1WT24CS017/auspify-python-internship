import requests

API_KEY = "47482399fcee4da3b402f86debef5b72"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def fetch_weather(city):
    if not API_KEY or API_KEY == "YOUR_API_KEY_HERE":
        return None, "Please set your OpenWeatherMap API_KEY in weather_app.py."

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        data = response.json()

        if response.status_code == 200:
            weather_info = {
                "city": data.get("name", city),
                "country": data.get("sys", {}).get("country", ""),
                "temp": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "condition": data["weather"][0]["description"].title(),
                "wind_speed": data["wind"]["speed"],
            }
            return weather_info, None

        message = data.get("message", "Could not fetch weather data.").capitalize()
        return None, f"API Error ({response.status_code}): {message}"

    except requests.exceptions.ConnectionError:
        return None, "Network error: Please check your internet connection."
    except requests.exceptions.Timeout:
        return None, "Request timed out: Please try again."
    except Exception as exc:
        return None, f"Unexpected error: {exc}"


def display_weather(info):
    location = f"{info['city']}, {info['country']}" if info["country"] else info["city"]
    print(f"\n=== Weather in {location} ===")
    print(f"Condition  : {info['condition']}")
    print(f"Temperature: {info['temp']} °C (Feels like {info['feels_like']} °C)")
    print(f"Humidity   : {info['humidity']}%")
    print(f"Wind Speed : {info['wind_speed']} m/s")


def main():
    print("=== Weather Information App ===")
    while True:
        city = input("\nEnter city name (or 'q' to quit): ").strip()
        if city.lower() == "q":
            print("Goodbye!")
            break
        if not city:
            print("Please enter a valid city name.")
            continue

        info, error = fetch_weather(city)
        if error:
            print(error)
        else:
            display_weather(info)


if __name__ == "__main__":
    main()