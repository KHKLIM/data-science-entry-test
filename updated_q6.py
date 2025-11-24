# PROGRAM NAME=updated_q6.py
# ---------------------------
# This program looks through a list of numbers and tries to find the first number that is below
# zero. It checks each number one at a time using a loop. If it finds a negative number, it
# immediately returns that number. If it reaches the end of the list and didn’t find any negatives,
# it returns a message saying "No negatives". The two examples at the bottom show how it works: the
# first list contains a negative number, so the program returns it, while the second list has no
# negative numbers, so it says there are none.

def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """

    # Step 1 — Check if lst is a list
    if not isinstance(lst, list):
        return "Invalid input"

    # Step 2 — Use a while loop to look for the first negative number
    index = 0
    while index < len(lst):
        if lst[index] < 0:
            return lst[index]
        index += 1

    # Step 3 — If no negatives found
    return "No negatives"


# Task 2 — Invoke the function with the given scenarios

result1 = find_first_negative([3, 5, -1, 7, -2, 8])
print("Scenario 1 result:", result1)

result2 = find_first_negative([2, 10, 7, 0])
print("Scenario 2 result:", result2)
