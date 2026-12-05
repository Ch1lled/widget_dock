import os
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()

# Вставьте сюда ваши Client ID и Secret
CLIENT_ID = os.environ["SPOTIFY_CLIENT_ID"]
CLIENT_SECRET = os.environ["SPOTIFY_CLIENT_SECRET"]
# Важно: этот URI должен ТОЧНО совпадать с тем, что вы указали в настройках Spotify (например, http://127.0.0.1:8888/callback)
REDIRECT_URI = "http://127.0.0.1:8888/callback"

# Запрашиваемые права (scopes). Нам нужны права на управление и чтение плеера.
SCOPE = "user-read-playback-state user-modify-playback-state user-read-currently-playing"

# Создаем объект авторизации, отключая автоматическое открытие браузера
auth_manager = SpotifyOAuth(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri=REDIRECT_URI,
    scope=SCOPE,
    open_browser=False,
    cache_path=".spotify_cache" # Файл, где сохранится токен
)

# Генерируем ссылку для авторизации
auth_url = auth_manager.get_authorize_url()
print("\n1. Скопируйте эту ссылку и откройте её в браузере на вашем Mac:")
print(auth_url)

# Ждем, пока пользователь вставит URL после перенаправления
print("\n2. После авторизации браузер перенаправит вас на страницу (возможно, с ошибкой, что сайт недоступен).")
print("   Скопируйте ВЕСЬ адрес из адресной строки браузера и вставьте его сюда.")
redirected_url = input("Вставьте URL: ")

# Извлекаем код из URL и обмениваем его на токены
code = auth_manager.parse_response_code(redirected_url)
token_info = auth_manager.get_access_token(code, check_cache=False)

if token_info:
    print("\n✅ Успех! Токен сохранен в файл .spotify_cache")
    print("Теперь ваш основной скрипт может использовать этот файл для управления Spotify.")
else:
    print("\n❌ Не удалось получить токен. Проверьте, правильно ли вы скопировали URL и совпадает ли Redirect URI.")