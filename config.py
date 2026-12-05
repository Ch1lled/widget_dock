import os
from dotenv import load_dotenv

load_dotenv()

LAT = 55.65
LON = 37.40

SPOTIFY_CLIENT_ID = os.environ["SPOTIFY_CLIENT_ID"]
SPOTIFY_CLIENT_SECRET = os.environ["SPOTIFY_CLIENT_SECRET"]
SPOTIFY_REDIRECT_URI = "http://127.0.0.1:8888/callback"
SPOTIFY_SCOPE = "user-read-playback-state user-modify-playback-state user-read-currently-playing"