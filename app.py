from flask import (
    Flask,
    render_template,
    jsonify
)
import os
from dotenv import load_dotenv
import requests
from datetime import datetime as dt
import spotipy
from spotipy.oauth2 import SpotifyOAuth

app = Flask(__name__)
load_dotenv()

LAT = 55.65
LON = 37.40

# --- Настройка Spotify ---
SPOTIFY_CLIENT_ID = os.environ["SPOTIFY_CLIENT_ID"]
SPOTIFY_CLIENT_SECRET = os.environ["SPOTIFY_CLIENT_SECRET"]
SPOTIFY_REDIRECT_URI = "http://127.0.0.1:8888/callback"
SPOTIFY_SCOPE = "user-read-playback-state user-modify-playback-state user-read-currently-playing"

# Инициализируем клиент Spotify один раз при старте
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=SPOTIFY_CLIENT_ID,
    client_secret=SPOTIFY_CLIENT_SECRET,
    redirect_uri=SPOTIFY_REDIRECT_URI,
    scope=SPOTIFY_SCOPE,
    cache_path=".spotify_cache"
))

def get_spotify_info():
    try:
        current = sp.current_playback()
        if current and current['is_playing'] and current['item']:
            item = current['item']
            print("ДАННЫЕ АЛЬБОМА:", item.get('album', {}).get('images', []))
            return {
                "is_playing": True,
                "track": item['name'],
                "artist": item['artists'][0]['name'],
                "cover": item['album']['images'][0]['url'] if item['album']['images'] else "",
                "progress": current.get('progress_ms', 0),
                "duration": item.get('duration_ms', 0),
                "volume": current.get('device', {}).get('volume_percent', 50)
            }
    except Exception as e:
        print(f"Ошибка Spotify: {e}")
    
    # Если ничего не играет, возвращаем пустые данные, но сохраняем громкость устройства
    current = sp.current_playback() # Запрашиваем еще раз, чтобы получить устройство
    volume = 50
    if current and 'device' in current:
         volume = current['device'].get('volume_percent', 50)
         
    return {"is_playing": False, "track": "", "artist": "", "cover": "", "progress": 0, "duration": 0, "volume": volume}

@app.route("/")
def index():
    # --- Погода ---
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

    # --- Spotify ---
    spotify_data = get_spotify_info()

    # Передаем всё в шаблон
    return render_template("index.html", 
                           temp=temp, 
                           wind=wind_ms, 
                           icon=icon_name,
                           spotify=spotify_data)


@app.route("/api/spotify")
def api_spotify():
    return jsonify(get_spotify_info())


# --- Эндпоинт для управления (нажатия кнопок) ---
@app.route("/spotify/<action>", methods=["POST"])
def spotify_action(action):
    try:
        if action == "play_pause":
            current = sp.current_playback()
            if current and current['is_playing']:
                sp.pause_playback()
            else:
                sp.start_playback()
        elif action == "next":
            sp.next_track()
        elif action == "prev":
            sp.previous_track()
        return jsonify({"status": "ok"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/spotify/seek/<int:position_ms>", methods=["POST"])
def spotify_seek(position_ms):
    try:
        sp.seek_track(position_ms)
        return jsonify({"status": "ok"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route("/spotify/volume/<int:volume>", methods=["POST"])
def spotify_volume(volume):
    try:
        # Spotify API принимает громкость от 0 до 100
        sp.volume(volume)
        return jsonify({"status": "ok"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)