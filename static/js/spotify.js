// --- Управление Spotify ---
const spotifyLogo = "/static/img/spotify-logo.svg";

function formatTime(ms) {
    if (!ms || ms === 0) return "0:00";
    const totalSeconds = Math.floor(ms / 1000);
    const minutes = Math.floor(totalSeconds / 60);
    const seconds = totalSeconds % 60;
    return `${minutes}:${seconds < 10 ? '0' : ''}${seconds}`;
}

function spotifyAction(action) {
    fetch(`/spotify/${action}`, { method: 'POST' })
        .then(response => {
            if (response.ok) {
                setTimeout(updateSpotifyData, 300);
            } else {
                console.error("Ошибка сервера:", response.status);
            }
        })
        .catch(err => console.error('Ошибка сети:', err));
}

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
            const volumeSlider = document.getElementById('sp-volume-slider'); // Перенесли сюда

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

// Инициализация элементов управления Spotify при загрузке
document.addEventListener('DOMContentLoaded', () => {
    // Перемотка
    const progressBar = document.getElementById('sp-progress-bar');
    if (progressBar) {
        progressBar.addEventListener('click', function(e) {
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
    }

    // Громкость
    const volumeSlider = document.getElementById('sp-volume-slider');
    let volumeTimeout;
    if (volumeSlider) {
        volumeSlider.addEventListener('input', function() {
            const vol = this.value;
            clearTimeout(volumeTimeout);
            volumeTimeout = setTimeout(() => {
                fetch(`/spotify/volume/${vol}`, { method: 'POST' })
                    .catch(err => console.error('Ошибка громкости:', err));
            }, 100);
        });
    }

    // Запуск таймера обновления
    setInterval(updateSpotifyData, 1000);
    updateSpotifyData();
});