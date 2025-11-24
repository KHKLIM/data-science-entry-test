# PROGRAM NAME=updated_q5.py
# ---------------------------
# This program checks whether one number can be evenly divided by another number. It has a small
# function that first makes sure the two inputs are actually numbers, and it also makes sure the
# second number isn’t zero because you can’t divide by zero. After that, it tests if the first
# number divides cleanly with no leftover. If it does, the function returns True; if not, it returns
# False. At the end of the program, two examples are shown: one checks if 10 can be divided evenly
# by 2, and the other checks if 7 can be divided evenly by 3.

def check_divisibility(num, divisor):
    """
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
    """

    # Step 1 — Check if both inputs are numbers
    if not isinstance(num, (int, float)) or not isinstance(divisor, (int, float)):
        return -1  # return -1 if either one is not numeric

    # Step 2 — Check divisibility
    if divisor == 0:
        return -1  # cannot divide by zero

    if num % divisor == 0:
        return True
    else:
        return False


# Task 2
# Invoke the function with the given scenarios:

result1 = check_divisibility(10, 2)
print("Scenario 1 result:", result1)

result2 = check_divisibility(7, 3)
print("Scenario 2 result:", result2)
