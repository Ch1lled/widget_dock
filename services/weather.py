import requests
from datetime import datetime as dt
from config import LAT, LON

def get_weather_info():
    # Добавляем weather_code в почасовой прогноз
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={LAT}&longitude={LON}"
        f"&current_weather=true"
        f"&hourly=temperature_2m,weather_code"
        f"&timezone=auto"
    )
    try:
        r = requests.get(url, timeout=10)
        data = r.json()
        
        # --- Текущая погода ---
        temp = data["current_weather"]["temperature"]
        wind_kmh = data["current_weather"]["windspeed"]
        wind_ms = round(wind_kmh / 3.6, 1)
        weather_code = data["current_weather"]["weathercode"]

        # --- Прогноз ---
        times = data["hourly"]["time"]
        temps = data["hourly"]["temperature_2m"]
        codes = data["hourly"]["weather_code"] 
        
        # Словарь иконок 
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

        forecast = {
            "morning": {"temp": "--", "icon": "clear-day"},
            "day": {"temp": "--", "icon": "clear-day"},
            "evening": {"temp": "--", "icon": "clear-night"},
            "night": {"temp": "--", "icon": "clear-night"}
        }
        
        target_hours = {
            "morning": {"hour": 9, "is_night": False},
            "day": {"hour": 15, "is_night": False},
            "evening": {"hour": 21, "is_night": True},
            "night": {"hour": 3, "is_night": True}
        }
        
        today = dt.now().strftime("%Y-%m-%d")
        
        for period, info in target_hours.items():
            target_str = f"{today}T{info['hour']:02d}:00"
            if target_str in times:
                idx = times.index(target_str)
                forecast[period]["temp"] = temps[idx]
                
                # Получаем код и подбираем иконку
                code = codes[idx]
                # Если ночь, но код 0 или 1 (ясно/малооблачно), меняем на ночную иконку
                if info["is_night"] and code in [0, 1, 2]:
                    night_map = {0: "clear-night", 1: "partly-cloudy-night", 2: "partly-cloudy-night"}
                    forecast[period]["icon"] = night_map.get(code, "clear-night")
                else:
                    forecast[period]["icon"] = icon_map.get(code, "clear-day")

    except Exception as e:
        print(f"Ошибка получения погоды: {e}")
        temp, wind_ms, weather_code = "--", "--", -1
        forecast = {
            "morning": {"temp": "--", "icon": "clear-day"},
            "day": {"temp": "--", "icon": "clear-day"},
            "evening": {"temp": "--", "icon": "clear-night"},
            "night": {"temp": "--", "icon": "clear-night"}
        }

    icon_name = icon_map.get(weather_code, "clear-day")

    return {
        "temp": temp,
        "wind": wind_ms,
        "icon": icon_name,
        "forecast": forecast
    }