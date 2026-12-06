from flask import (
    Flask,
    render_template,
    jsonify
)
from services.weather import get_weather_info
from services.calendar import get_calendar_data
from services import spotify as spoti

app = Flask(__name__)

@app.route("/")
def index():
    weather_data = get_weather_info()
    calendar_data = get_calendar_data()
    spotify_data = spoti.get_spotify_info()

    return render_template(
        "index.html", 
        temp=weather_data["temp"], 
        wind=weather_data["wind"], 
        icon=weather_data["icon"],
        forecast=weather_data["forecast"],
        spotify=spotify_data,
        calendar=calendar_data
    )

@app.route("/api/calendar/<int:year>/<int:month>")
def api_calendar(year, month):
    return jsonify(get_calendar_data(year, month))

@app.route("/api/spotify")
def api_spotify():
    return jsonify(spoti.get_spotify_info())

@app.route("/spotify/<action>", methods=["POST"])
def spotify_action(action):
    try:
        if action == "play_pause":
            spoti.play_pause()
        elif action == "next":
            spoti.next_track()
        elif action == "prev":
            spoti.prev_track()
        return jsonify({"status": "ok"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route("/spotify/seek/<int:position_ms>", methods=["POST"])
def spotify_seek(position_ms):
    try:
        spoti.seek(position_ms)
        return jsonify({"status": "ok"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route("/spotify/volume/<int:volume>", methods=["POST"])
def spotify_volume(volume):
    try:
        spoti.set_volume(volume)
        return jsonify({"status": "ok"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)