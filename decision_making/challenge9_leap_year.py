def is_leap_year(year):
    """
    Returns True if leap year, else False
    """
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
