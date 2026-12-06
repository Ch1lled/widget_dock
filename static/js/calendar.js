// --- Логика календаря ---
document.addEventListener('DOMContentLoaded', () => {
    const titleEl = document.getElementById('cal-title');
    if (!titleEl) return; // Если календаря нет на странице, выходим

    let currentYear = parseInt(titleEl.textContent.split(' ')[1]);
    let currentMonth = new Date().getMonth() + 1; 

    function renderCalendar(data) {
        const grid = document.getElementById('cal-grid');
        
        // Удаляем старые дни, оставляя только заголовки (первые 7 элементов)
        while (grid.children.length > 7) {
            grid.removeChild(grid.lastChild);
        }

        titleEl.textContent = `${data.month_name} ${data.year}`;
        
        data.weeks.forEach(week => {
            week.forEach((day, index) => {
                const dayDiv = document.createElement('div');
                if (day === 0) {
                    dayDiv.className = 'cal-day empty';
                } else {
                    dayDiv.className = 'cal-day';
                    dayDiv.textContent = day;
                    if (index > 4) dayDiv.classList.add('weekend');
                    if (day === data.today) dayDiv.classList.add('today');
                }
                grid.appendChild(dayDiv);
            });
        });
    }

    function loadCalendar(year, month) {
        fetch(`/api/calendar/${year}/${month}`)
            .then(res => res.json())
            .then(data => {
                currentYear = year;
                currentMonth = month;
                renderCalendar(data);
            })
            .catch(err => console.error('Ошибка календаря:', err));
    }

    document.getElementById('cal-prev').addEventListener('click', () => {
        let newMonth = currentMonth - 1;
        let newYear = currentYear;
        if (newMonth < 1) {
            newMonth = 12;
            newYear -= 1;
        }
        loadCalendar(newYear, newMonth);
    });

    document.getElementById('cal-next').addEventListener('click', () => {
        let newMonth = currentMonth + 1;
        let newYear = currentYear;
        if (newMonth > 12) {
            newMonth = 1;
            newYear += 1;
        }
        loadCalendar(newYear, newMonth);
    });

    document.getElementById('cal-today').addEventListener('click', () => {
        const now = new Date();
        loadCalendar(now.getFullYear(), now.getMonth() + 1);
    });
});