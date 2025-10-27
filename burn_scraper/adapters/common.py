import datetime as _dt

def upcoming_quarter_end(today=None):
    today = today or _dt.date.today()
    q_end_month = ((today.month - 1) // 3 + 1) * 3
    # If we're already at quarter end and still before day end, keep this quarter
    year = today.year
    # Handle wrap to next year
    if q_end_month > 12:
        q_end_month = 12
    # Last day of that month
    if q_end_month in (1,3,5,7,8,10,12):
        last_day = 31
    elif q_end_month in (4,6,9,11):
        last_day = 30
    else:
        # February
        y = year
        last_day = 29 if (y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)) else 28
    cand = _dt.date(year, q_end_month, last_day)
    if cand < today:
        # move to next quarter
        month = ((today.month - 1) // 3 + 2) * 3
        year = today.year + (1 if month > 12 else 0)
        month = month - 12 if month > 12 else month
        if month in (1,3,5,7,8,10,12):
            last_day = 31
        elif month in (4,6,9,11):
            last_day = 30
        else:
            y = year
            last_day = 29 if (y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)) else 28
        cand = _dt.date(year, month, last_day)
    return cand.isoformat()
