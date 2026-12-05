import operator

import pytest
from utils_anviks.cell import Cell

N = 10_000
BIG = 10**6  # avoid CPython's small-int cache
KINDS = ["cardinal", "diagonal", "all"]


def expect_raises(exc_type, func, *args):
    """Like ``pytest.raises``, but without its own per-call allocations."""
    try:
        result = func(*args)
    except exc_type:
        return
    except BaseException as e:
        raise AssertionError(f"expected {exc_type.__name__}, got {e!r}") from None
    raise AssertionError(f"expected {exc_type.__name__}, got {result!r}")


@pytest.mark.limit_leaks("1 KB")
def test_new():
    for _ in range(N):
        Cell(BIG, BIG)


@pytest.mark.limit_leaks("1 KB")
def test_init():
    c = Cell(BIG, BIG)
    for _ in range(N):
        c.__init__(BIG, BIG)


@pytest.mark.limit_leaks("1 KB")
@pytest.mark.parametrize("name", ["row", "column"])
def test_coordinate_properties(name):
    c = Cell(BIG, BIG)
    for _ in range(N):
        getattr(c, name)


@pytest.mark.limit_leaks("1 KB")
@pytest.mark.parametrize("name", ["up", "down", "left", "right", "transposed"])
def test_cell_properties(name):
    c = Cell(BIG, BIG)
    for _ in range(N):
        getattr(c, name)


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
def test_repr():
    c = Cell(BIG, BIG)
    for _ in range(N):
        repr(c)


@pytest.mark.limit_leaks("1 KB")
def test_complex():
    c = Cell(BIG, BIG)
    for _ in range(N):
        complex(c)


@pytest.mark.limit_leaks("1 KB")
@pytest.mark.parametrize("kind", KINDS)
def test_neighbours(kind):
    c = Cell(BIG, BIG)
    for _ in range(N):
        c.neighbours(kind)


@pytest.mark.limit_leaks("1 KB")
def test_neighbours_invalid_kind():
    c = Cell(BIG, BIG)
    for _ in range(N):
        expect_raises(ValueError, c.neighbours, "sideways")


@pytest.mark.limit_leaks("1 KB")
@pytest.mark.parametrize("kind", KINDS)
def test_is_neighbour(kind):
    a, b = Cell(BIG, BIG), Cell(BIG + 1, BIG + 1)
    for _ in range(N):
        a.is_neighbour(b, kind)


@pytest.mark.limit_leaks("1 KB")
def test_is_neighbour_invalid_args():
    a, b = Cell(BIG, BIG), Cell(BIG + 1, BIG + 1)
    for _ in range(N):
        expect_raises(ValueError, a.is_neighbour, b, "sideways")
        expect_raises(TypeError, a.is_neighbour, (BIG, BIG), "all")


@pytest.mark.limit_leaks("1 KB")
@pytest.mark.parametrize(
    "name", ["manhattan_distance", "euclidean_distance", "chebyshev_distance"]
)
def test_distances(name):
    a, b = Cell(BIG, BIG), Cell(-BIG, -BIG)
    for _ in range(N):
        getattr(a, name)(b)


@pytest.mark.limit_leaks("1 KB")
@pytest.mark.parametrize(
    "name", ["manhattan_distance", "euclidean_distance", "chebyshev_distance"]
)
def test_distances_invalid_arg(name):
    a = Cell(BIG, BIG)
    method = getattr(a, name)
    for _ in range(N):
        expect_raises(TypeError, method, (BIG, BIG))


@pytest.mark.limit_leaks("1 KB")
@pytest.mark.parametrize("kind", KINDS)
def test_neighbour_directions(kind):
    Cell.neighbour_directions(kind)  # warm up the cached tuples
    for _ in range(N):
        Cell.neighbour_directions(kind)


@pytest.mark.limit_leaks("1 KB")
def test_neighbour_directions_invalid_kind():
    for _ in range(N):
        expect_raises(ValueError, Cell.neighbour_directions, "sideways")


@pytest.mark.limit_leaks("1 KB")
def test_arithmetic():
    a, b = Cell(BIG, BIG), Cell(1, 1)
    for _ in range(N):
        a + b
        a - b
        a + (1, 1)
        a + 1j
        -a


@pytest.mark.limit_leaks("1 KB")
def test_reflected_arithmetic():
    a = Cell(BIG, BIG)
    for _ in range(N):
        (1, 1) + a
        (1, 1) - a
        1j + a
        1j - a
        1 + a
        1 - a


@pytest.mark.limit_leaks("1 KB")
def test_arithmetic_invalid_operand():
    a = Cell(BIG, BIG)
    for _ in range(N):
        expect_raises(TypeError, operator.add, a, "cell")
        expect_raises(TypeError, operator.sub, a, "cell")
        expect_raises(TypeError, operator.add, a, (1, 2, 3))


@pytest.mark.limit_leaks("1 KB")
def test_comparison():
    a, b = Cell(BIG, BIG), Cell(BIG, BIG + 1)
    for _ in range(N):
        a == b
        a != b
        a == a
        a == (BIG, BIG)
        a != "cell"
