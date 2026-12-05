import pytest
from utils_anviks.cell import Cell

N = 10_000
BIG = 10**6  # avoid CPython's small-int cache


@pytest.mark.limit_leaks("1 KB")
def test_hash():
    c = Cell(BIG, BIG)
    for _ in range(N):
        hash(c)


@pytest.mark.limit_leaks("1 KB")
def test_iter():
    c = Cell(BIG, BIG)
    for _ in range(N):
        row, col = c


@pytest.mark.limit_leaks("1 KB")
@pytest.mark.parametrize("kind", ["cardinal", "diagonal", "all"])
def test_neighbours(kind):
    c = Cell(BIG, BIG)
    for _ in range(N):
        c.neighbours(kind)


@pytest.mark.limit_leaks("1 KB")
def test_arithmetic():
    a, b = Cell(BIG, BIG), Cell(1, 1)
    for _ in range(N):
        a + b
        a - b
        a + (1, 1)
        a + 1j
