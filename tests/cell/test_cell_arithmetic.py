import pytest

from utils_anviks import Cell


@pytest.mark.parametrize(
    ("a", "b", "result"),
    [
        pytest.param((3, 5), (2, 9), (5, 14)),
        pytest.param((-3, -5), (2, 9), (-1, 4)),
    ],
)
def test_add(a: tuple[int, int], b: tuple[int, int], result: tuple[int, int]):
    assert Cell(*a) + Cell(*b) == Cell(*result)


@pytest.mark.parametrize(
    ("a", "b", "result"),
    [
        pytest.param((3, 5), (2, 9), (1, -4)),
        pytest.param((-3, -5), (2, 9), (-5, -14)),
    ],
)
def test_sub(a: tuple[int, int], b: tuple[int, int], result: tuple[int, int]):
    assert Cell(*a) - Cell(*b) == Cell(*result)


@pytest.mark.parametrize(
    ("a", "result"),
    [
        pytest.param((3, 5), (-3, -5)),
        pytest.param((-3, -5), (3, 5)),
    ],
)
def test_neg(a: tuple[int, int], result: tuple[int, int]):
    assert -Cell(*a) == Cell(*result)
