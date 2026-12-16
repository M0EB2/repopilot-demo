from cart import total


def test_no_discount():
    assert total([10, 20]) == 30


def test_percentage_discount():
    assert total([100, 100], discount_percent=10) == 180