import os
import requests

def main():
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        raise SystemExit("Aseta ympäristömuuttuja OPENWEATHER_API_KEY (OpenWeather API key).")

    place = input("Anna paikkakunnan nimi: ").strip()
    if not place:
        raise SystemExit("Paikkakunnan nimi ei voi olla tyhjä.")

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": place,
        "appid": api_key,
        "units": "metric",
        "lang": "fi",
    }

    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()

    description = data["weather"][0]["description"]
    temp_c = data["main"]["temp"]

    print(f"Sää: {description}")
    print(f"Lämpötila: {temp_c:.1f} °C")

if __name__ == "__main__":
    main()
