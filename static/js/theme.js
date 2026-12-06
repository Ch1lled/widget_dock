// --- Смена фона в зависимости от времени суток ---
document.addEventListener('DOMContentLoaded', () => {
    const hour = new Date().getHours();
    const body = document.body;
    if (hour >= 6 && hour < 12) {
        //body.style.background = 'linear-gradient(135deg, #89f7fe 0%, #66a6ff 100%)';
        bgImage = '/static/img/background/morning.jpg';
    } else if (hour >= 12 && hour < 18) {
        //body.style.background = 'linear-gradient(135deg, #a1c4fd 0%, #c2e9fb 100%)';
        bgImage = '/static/img/background/day.jpg';
    } else if (hour >= 18 && hour < 21) {
        //body.style.background = 'linear-gradient(135deg, #f6d365 0%, #fda085 100%)';
        bgImage = '/static/img/background/evening.jpg';
    } else {
        //body.style.background = 'linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%)';
        bgImage = '/static/img/background/night.jpg';
    }
    body.style.backgroundImage = `url('${bgImage}')`;
    body.style.backgroundPosition = 'center';

    body.style.backgroundSize = 'cover';
    body.style.backgroundRepeat = 'no-repeat';
});