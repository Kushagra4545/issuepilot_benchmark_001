from numbers_utils import sum_numbers


def test_sum():
    assert sum_numbers(5) == 15


def test_zero():
    assert sum_numbers(0) == 0