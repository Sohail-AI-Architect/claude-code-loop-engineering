from issue2 import is_adult


def test_is_adult():
    assert is_adult(20) is True
    assert is_adult(15) is False
