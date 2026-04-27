from datetime import datetime, timedelta

CATEGORIES = [
    "Food",
    "Transport",
    "Shopping",
    "Bills",
    "Entertainment",
    "Health",
    "Education",
    "Salary",
    "Investment",
    "Other"
]


# Current week dates
def get_current_week_dates():
    """
    Returns list of dates for current week (Monday to Sunday)
    """
    today = datetime.today()
    start_of_week = today - timedelta(days=today.weekday())

    week_dates = []

    for i in range(7):
        day = start_of_week + timedelta(days=i)
        week_dates.append(day.date())

    return week_dates

#Format date
def format_date(date_obj):
    """
    Converts date to YYYY-MM-DD format string
    """
    if isinstance(date_obj, str):
        return date_obj

    return date_obj.strftime("%Y-%m-%d")