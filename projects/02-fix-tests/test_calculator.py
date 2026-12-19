from calculator import add, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract_basic():
    assert subtract(5, 3) == 2


def test_subtract_negative():
    assert subtract(10, 4) == 6
