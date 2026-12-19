import pytest
from calc import average


def test_average_basic():
    assert average([10.0, 20.0, 30.0]) == 20.0


def test_average_single_element():
    assert average([5.0]) == 5.0
