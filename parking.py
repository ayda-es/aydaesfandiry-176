FREE_HOURS = 2
RATE = 6
DAILY_CAP = RATE * 5
MIN_LEN = 9
MAX_LEN = MIN_LEN + 4


def parking_fee(hours):
    """
    Calculate parking fee.
    """
    if hours <= FREE_HOURS:
        return 0

    fee = RATE * (hours - FREE_HOURS)

    if fee > DAILY_CAP:
        fee = DAILY_CAP

    return fee

def is_valid_code(code):
    """
    Check parking code format.
    """
    if len(code) < MIN_LEN or len(code) > MAX_LEN:
        return False

    if not any(char.isalpha() for char in code):
        return False

    if not any(char.isdigit() for char in code):
        return False
    return True

def member_discount(visits):
    if visits >= 10:
        return 10
    elif visits >= 6:
        return 5
    else:
        return 0
    


