// --- 1. Смена фона ---
document.addEventListener('DOMContentLoaded', () => {
    const hour = new Date().getHours();
    const body = document.body;
    if (hour >= 6 && hour < 12) {
        body.style.background = 'linear-gradient(135deg, #89f7fe 0%, #66a6ff 100%)';
    } else if (hour >= 12 && hour < 18) {
        body.style.background = 'linear-gradient(135deg, #a1c4fd 0%, #c2e9fb 100%)';
    } else if (hour >= 18 && hour < 21) {
        body.style.background = 'linear-gradient(135deg, #f6d365 0%, #fda085 100%)';
    } else {
        body.style.background = 'linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%)';
    }
    body.style.backgroundSize = 'cover';
    body.style.backgroundRepeat = 'no-repeat';
});

// --- 2. Живые часы ---
function updateClock() {
    const now = new Date();
    const hours = String(now.getHours()).padStart(2, '0');
    const minutes = String(now.getMinutes()).padStart(2, '0');
    const options = { day: 'numeric', month: 'long' };
    const dateStr = now.toLocaleDateString('ru-RU', options);

    document.querySelector('.time').textContent = `${hours}:${minutes}`;
    document.querySelector('.date').textContent = dateStr;
}
updateClock();
setInterval(updateClock, 1000);

// --- 3. Управление Spotify ---
function spotifyAction(action) {
    fetch(`/spotify/${action}`, { method: 'POST' })
        .then(response => {
            if (response.ok) {
                setTimeout(updateSpotifyData, 300); // Обновляем данные вместо перезагрузки страницы
            } else {
                console.error("Ошибка сервера:", response.status);
            }
        })
        .catch(err => console.error('Ошибка сети:', err));
}

function formatTime(ms) {
    if (!ms || ms === 0) return "0:00";
    const totalSeconds = Math.floor(ms / 1000);
    const minutes = Math.floor(totalSeconds / 60);
    const seconds = totalSeconds % 60;
    return `${minutes}:${seconds < 10 ? '0' : ''}${seconds}`;
}

// Жесткий путь к логотипу (Jinja тут не работает)
const spotifyLogo = "/static/img/spotify-logo.svg";

function updateSpotifyData() {
    fetch('/api/spotify')
        .then(response => response.json())
        .then(data => {
            const trackEl = document.getElementById('sp-track');
            const artistEl = document.getElementById('sp-artist');
            const cover = document.getElementById('sp-cover');
            const currentTimeEl = document.getElementById('sp-current-time');
            const totalTimeEl = document.getElementById('sp-total-time');
            const fillEl = document.getElementById('sp-progress-fill');
            const playBtn = document.getElementById('sp-play-btn');

            if (data.is_playing) {
                trackEl.textContent = data.track;
                artistEl.textContent = data.artist;
                if (cover.src !== data.cover) cover.src = data.cover;
                playBtn.textContent = "⏸";

                currentTimeEl.textContent = formatTime(data.progress);
                totalTimeEl.textContent = formatTime(data.duration);
                
                if (data.duration > 0) {
                    const percent = (data.progress / data.duration) * 100;
                    fillEl.style.width = `${percent}%`;
                } else {
                    fillEl.style.width = '0%';
                }
            } else {
                trackEl.textContent = "---";
                artistEl.textContent = "---";
                cover.src = spotifyLogo;
                playBtn.textContent = "▶";
                currentTimeEl.textContent = "0:00";
                totalTimeEl.textContent = "0:00";
                fillEl.style.width = '0%';
            }

            if (data.volume !== undefined && volumeSlider) {
                if (document.activeElement !== volumeSlider) {
                    volumeSlider.value = data.volume;
                }
            }
        })
        .catch(err => console.error('Ошибка обновления Spotify:', err));
}

// --- 4. Логика перемотки ---
document.getElementById('sp-progress-bar').addEventListener('click', function(e) {
    const rect = this.getBoundingClientRect();
    const clickX = e.clientX - rect.left;
    const percent = clickX / rect.width;
    
    const totalTimeStr = document.getElementById('sp-total-time').textContent;
    const parts = totalTimeStr.split(':');
    const totalSeconds = parseInt(parts[0]) * 60 + parseInt(parts[1]);
    
    if (totalSeconds > 0) {
        const seekMs = Math.floor(percent * totalSeconds * 1000);
        fetch(`/spotify/seek/${seekMs}`, { method: 'POST' })
            .then(() => {
                document.getElementById('sp-progress-fill').style.width = `${percent * 100}%`;
                document.getElementById('sp-current-time').textContent = formatTime(seekMs);
            });
    }
});

// --- 5. Логика громкости ---
const volumeSlider = document.getElementById('sp-volume-slider');
let volumeTimeout;

volumeSlider.addEventListener('input', function() {
    const vol = this.value;
    clearTimeout(volumeTimeout);
    volumeTimeout = setTimeout(() => {
        fetch(`/spotify/volume/${vol}`, { method: 'POST' })
            .catch(err => console.error('Ошибка громкости:', err));
    }, 100);
});

// Запускаем интервал обновления Spotify
setInterval(updateSpotifyData, 1000);
updateSpotifyData();