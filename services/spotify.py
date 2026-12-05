import spotipy
from spotipy.oauth2 import SpotifyOAuth
from config import (
    SPOTIFY_CLIENT_ID, 
    SPOTIFY_CLIENT_SECRET, 
    SPOTIFY_REDIRECT_URI, 
    SPOTIFY_SCOPE
)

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
    
    # Если ничего не играет
    current = sp.current_playback()
    volume = 50
    if current and 'device' in current:
         volume = current['device'].get('volume_percent', 50)
         
    return {"is_playing": False, "track": "", "artist": "", "cover": "", "progress": 0, "duration": 0, "volume": volume}

def play_pause():
    current = sp.current_playback()
    if current and current['is_playing']:
        sp.pause_playback()
    else:
        sp.start_playback()

def next_track():
    sp.next_track()

def prev_track():
    sp.previous_track()

def seek(position_ms):
    sp.seek_track(position_ms)

def set_volume(volume):
    sp.volume(volume)