from parking import parking_fee , is_valid_code


def test_free_hours_176():
    assert parking_fee(2) == 0

def test_paid_hours_176():
    assert parking_fee(3) == 6

def test_daily_cap_176():
    assert parking_fee(10) == 30


def test_valid_code_176():
    assert is_valid_code("ABC123456") is True


def test_invalid_code_176():
    assert is_valid_code("123") is False


