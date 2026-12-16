def is_armstrong_number(number):
    """Check if a number is an Armstrong number.

    Parameters:
        number (int): The number to check."""

    # Convert the number to a string to easily iterate over its digits
    digits = str(number)
    num_digits = len(digits)

    # Calculate the sum of each digit raised to the power of the number of digits
    armstrong_sum = 0
    for digit in digits:
        armstrong_sum = armstrong_sum + int(digit) ** num_digits

    # An Armstrong number is one where the sum equals the original number
    return armstrong_sum == number

is_armstrong_number(9)  # Example usage