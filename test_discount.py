from parking import member_discount

def test_discount_5():
    assert member_discount(5) == 0
def test_discount_6():
    assert member_discount(6) == 5
def test_discount_10():
    assert member_discount(10) == 10