import requests
from datetime import datetime as dt
from config import LAT, LON

def get_weather_info():
    url = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&current_weather=true"
    try:
        r = requests.get(url, timeout=10)
        data = r.json()
        temp = data["current_weather"]["temperature"]
        wind_kmh = data["current_weather"]["windspeed"]
        wind_ms = round(wind_kmh / 3.6, 1)
        weather_code = data["current_weather"]["weathercode"]
    except Exception:
        temp, wind_ms, weather_code = "--", "--", -1

    current_hour = dt.now().hour
    is_night = 22 <= current_hour < 6

    icon_map = {
        0: "clear-night" if is_night else "clear-day",
        1: "partly-cloudy-night" if is_night else "partly-cloudy-day",
        2: "partly-cloudy-night" if is_night else "partly-cloudy-day",
        3: "overcast",
        45: "fog", 48: "fog",
        51: "drizzle", 53: "drizzle", 55: "drizzle",
        61: "rain", 63: "rain", 65: "rain",
        71: "snow", 73: "snow", 75: "snow",
        95: "thunderstorms",
    }
    icon_name = icon_map.get(weather_code, "clear-day")

    return {
        "temp": temp,
        "wind": wind_ms,
        "icon": icon_name
    }