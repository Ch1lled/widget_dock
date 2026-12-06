import calendar
from datetime import datetime as dt

def get_calendar_data(year=None, month=None):
    now = dt.now()
    if year is None:
        year = now.year
    if month is None:
        month = now.month

    # calendar.monthcalendar возвращает список недель, где 0 - пустые дни
    # Понедельник = 0, Воскресенье = 6
    cal = calendar.monthcalendar(year, month)
    
    # Получаем название месяца на русском
    month_names = [
        "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
        "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"
    ]
    month_name = month_names[month - 1]
    
    # Определяем, какой день сегодня (чтобы подсветить)
    today = now.day if (now.year == year and now.month == month) else None
    
    return {
        "year": year,
        "month": month,
        "month_name": month_name,
        "weeks": cal,
        "today": today
    }