import pytest

from solution import max_value


def test_returns_max_from_multiple_items():
    assert max_value([3, 7, 2, 5]) == 7


def test_returns_value_for_single_item():
    assert max_value([9]) == 9


def test_raises_value_error_for_empty_input():
    with pytest.raises(ValueError):
        max_value([])
