# PROGRAM NAME=updated_q4.py
# ---------------------------
# This program takes a word or sentence and flips it around so that it appears backwards. It has a
# small function that checks whether the input is actually a piece of text, and if it is, the
# program goes through each letter one by one and builds a reversed version of it. If the input is
# not text, it returns an error. At the end, the program shows two examples by reversing “Hello
# World” and “Python” to demonstrate how the function works.

def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """

    # Step 1 — Check if s is a string
    if not isinstance(s, str):
        return -1  # return -1 if s is not a string

    # Step 2 — Reverse the string manually
    reversed_s = ""
    for char in s:
        reversed_s = char + reversed_s  # put the character in front

    # Step 3 — Return the reversed string
    return reversed_s


# Task 2
# Invoke the function "string_reverse" using the given scenarios:

result1 = string_reverse("Hello World")
print("Scenario 1 result:", result1)

result2 = string_reverse("Python")
print("Scenario 2 result:", result2)
