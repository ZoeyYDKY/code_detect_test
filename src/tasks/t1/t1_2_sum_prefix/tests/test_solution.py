import pytest

from solution import sum_prefix


def test_sums_requested_prefix():
    assert sum_prefix([1, 2, 3, 4], 2) == 3


def test_clamps_n_to_list_length():
    assert sum_prefix([1, 2, 3], 10) == 6


def test_returns_zero_for_zero_prefix():
    assert sum_prefix([1, 2, 3], 0) == 0


def test_supports_empty_input_when_n_is_zero():
    assert sum_prefix([], 0) == 0


def test_rejects_negative_n():
    with pytest.raises(ValueError):
        sum_prefix([1, 2, 3], -1)
