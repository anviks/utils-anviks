from typing import Iterator, Literal

class Cell:
    """Represents a location in a 2-dimensional grid."""

    def __init__(self, row: int, column: int) -> None: ...
    @property
    def row(self) -> int:
        """The row coordinate of this cell."""
        ...

    @property
    def column(self) -> int:
        """The column coordinate of this cell."""
        ...

    @property
    def up(self) -> Cell:
        """The cell above this cell."""
        ...

    @property
    def down(self) -> Cell:
        """The cell below this cell."""
        ...

    @property
    def left(self) -> Cell:
        """The cell to the left of this cell."""
        ...

    @property
    def right(self) -> Cell:
        """The cell to the right of this cell."""
        ...

    @property
    def transposed(self) -> Cell:
        """This cell with its row and column swapped."""
        ...

    @property
    def rotated_left(self) -> Cell:
        """This cell treated as a direction, rotated 90 degrees left. Equivalent to multiplying complex(cell) by 1j."""
        ...

    @property
    def rotated_right(self) -> Cell:
        """This cell treated as a direction, rotated 90 degrees right. Equivalent to multiplying complex(cell) by -1j."""
        ...

    def neighbours(
        self, neighbour_type: Literal["cardinal", "diagonal", "all"], /
    ) -> tuple[Cell, ...]:
        """
        Get the neighbours of this cell.

        The ``neighbour_type`` parameter determines which neighbours are returned:
            - ``'cardinal'``: Includes the neighbours reachable via ``up``, ``down``, ``left``, and ``right``.
            - ``'diagonal'``: Includes the diagonal neighbours only.
            - ``'all'``: Includes both the cardinal and diagonal neighbours.

        :param neighbour_type: The type of neighbours to consider.
        :return: A tuple of neighbouring cells.
        """
        ...

    def is_neighbour(
        self, other: Cell, neighbour_type: Literal["cardinal", "diagonal", "all"], /
    ) -> bool:
        """
        Check if the other cell is a neighbour of this cell.

        The ``neighbour_type`` parameter determines which cells count as neighbours:
            - ``'cardinal'``: Includes the cells reachable via ``up``, ``down``, ``left``, or ``right``.
            - ``'diagonal'``: Includes the diagonal neighbours only.
            - ``'all'``: Includes both the cardinal and diagonal neighbours.

        :param other: The other cell.
        :param neighbour_type: The type of neighbours to consider.
        :return: True if the other cell is a neighbour, False otherwise.
        """
        ...

    def manhattan_distance(self, other: Cell, /) -> int:
        """
        Calculate the Manhattan distance between this cell and another cell.

        The Manhattan distance is the sum of the absolute differences between the row and column coordinates.
        In other words, it is the distance between two points if you could only move in cardinal directions.
        ::
                  -2  -1   0   1   2
                -----------------------
            -2  |  4   3   2   3   4  |
            -1  |  3   2   1   2   3  |
             0  |  2   1   X   1   2  |
             1  |  3   2   1   2   3  |
             2  |  4   3   2   3   4  |
                -----------------------

        :param other: The other cell.
        :return: The Manhattan distance between the two cells.
        """
        ...

    def euclidean_distance(self, other: Cell, /) -> float:
        """
        Calculate the Euclidean distance between this cell and another cell.

        The Euclidean distance is the straight-line distance between two points.
        ::
                    -2  -1   0   1   2
                ------------------------
            -2  |  2.8 2.2 2.0 2.2 2.8 |
            -1  |  2.2 1.4 1.0 1.4 2.2 |
             0  |  2.0 1.0  X  1.0 2.0 |
             1  |  2.2 1.4 1.0 1.4 2.2 |
             2  |  2.8 2.2 2.0 2.2 2.8 |
                ------------------------

        :param other: The other cell.
        :return: The Euclidean distance between the two cells.
        """
        ...

    def chebyshev_distance(self, other: Cell, /) -> int:
        """
        Calculate the Chebyshev distance between this cell and another cell.

        The Chebyshev distance is the maximum of the absolute differences between the row and column coordinates.
        In other words, it is the distance between two points if you could move in cardinal and diagonal directions.
        ::
                  -2  -1   0   1   2
                -----------------------
            -2  |  2   2   2   2   2  |
            -1  |  2   1   1   1   2  |
             0  |  2   1   X   1   2  |
             1  |  2   1   1   1   2  |
             2  |  2   2   2   2   2  |
                -----------------------

        :param other: The other cell.
        :return: The Chebyshev distance between the two cells.
        """
        ...

    @staticmethod
    def neighbour_directions(
        neighbour_type: Literal["cardinal", "diagonal", "all"], /
    ) -> tuple[tuple[int, int], ...]:
        """
        Get the relative directions of a cell's neighbours.

        The ``neighbour_type`` parameter determines which directions are returned:
            - ``'cardinal'``: Includes the directions corresponding to ``up``, ``down``, ``left``, and ``right``.
            - ``'diagonal'``: Includes the diagonal directions only.
            - ``'all'``: Includes both the cardinal and diagonal directions.

        :param neighbour_type: The type of neighbours to consider.
        :return: A tuple of directions.
        """
        ...

    def __add__(self, other: Cell | tuple[int, int] | complex) -> Cell: ...
    def __radd__(self, other: Cell | tuple[int, int] | complex) -> Cell: ...
    def __sub__(self, other: Cell | tuple[int, int] | complex) -> Cell: ...
    def __rsub__(self, other: Cell | tuple[int, int] | complex) -> Cell: ...
    def __neg__(self) -> Cell: ...
    def __eq__(self, other: object) -> bool: ...
    def __ne__(self, other: object) -> bool: ...
    def __complex__(self) -> complex: ...
    def __iter__(self) -> Iterator[int]: ...
    def __hash__(self) -> int: ...
    def __repr__(self) -> str: ...
