import datetime


def validate_not_empty(value):
    return value.strip() != ""


def calculate_fine(expected_date):
    today = datetime.date.today()

    if today > expected_date:
        days = (today - expected_date).days
        return days * 10   # ₹10 per day

    return 0
