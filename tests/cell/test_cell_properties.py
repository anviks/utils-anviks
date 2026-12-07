from hypothesis import given, strategies as st

from utils_anviks import Cell

cells = st.builds(Cell, st.integers(-100, 100), st.integers(-100, 100))


def test_rotated_left():
    assert Cell(1, 4).rotated_left == Cell(-4, 1)


def test_rotated_right():
    assert Cell(1, 4).rotated_right == Cell(4, -1)


def test_transposed():
    assert Cell(1, 4).transposed == Cell(4, 1)


@given(cells)
def test_rotation_logic(cell: Cell):
    assert cell.rotated_left.rotated_left == cell.rotated_right.rotated_right == -cell
    assert cell.rotated_left.rotated_left.rotated_left == cell.rotated_right
    assert (
        cell.rotated_right.rotated_right.rotated_right.rotated_right
        == cell.rotated_left.rotated_left.rotated_left.rotated_left
        == cell
    )


@given(cells)
def test_transposing_logic(cell: Cell):
    assert cell.transposed.transposed == cell
