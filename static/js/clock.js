// --- Живые часы ---
function updateClock() {
    const now = new Date();
    const hours = String(now.getHours()).padStart(2, '0');
    const minutes = String(now.getMinutes()).padStart(2, '0');
    const options = { day: 'numeric', month: 'long' };
    const dateStr = now.toLocaleDateString('ru-RU', options);

    document.querySelector('.time').textContent = `${hours}:${minutes}`;
    document.querySelector('.date').textContent = dateStr;
}

// Запускаем сразу и обновляем каждую секунду
updateClock();
setInterval(updateClock, 1000);