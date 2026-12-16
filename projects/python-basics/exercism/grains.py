def square(number):
    """Calculate the number of grains on a given square of the chessboard.

    Parameters:
        number (int): The square number (1-64).

    Returns:
        int: The number of grains on the specified square.

    Raises:
        ValueError: If the input number is not between 1 and 64 (inclusive).

    This function calculates the number of grains on a specific square of a chessboard,
    where each square has double the grains of the previous one, starting with 1 grain
    on the first square. The calculation is based on the formula: 2^(number - 1).
    """
    if number not in range(1, 65):
        raise ValueError("square must be between 1 and 64")
    return 2 ** (number - 1)


def total():
    """Calculate the total number of grains on the chessboard.

    Returns:
        int: The total number of grains on all 64 squares of the chessboard.

    This function calculates the total number of grains on a chessboard by summing
    the grains on each square from 1 to 64. The total is derived from the formula:
    (2^64) - 1, which represents the sum of a geometric series.
    """
    return (2 ** 64) - 1

square(4)
total()