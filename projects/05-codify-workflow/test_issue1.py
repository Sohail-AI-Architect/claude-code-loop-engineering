from issue1 import get_first_n


def test_get_first_n():
    items = [10, 20, 30, 40, 50]
    assert get_first_n(items, 3) == [10, 20, 30]
