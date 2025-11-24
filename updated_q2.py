# PROGRAM NAME=updated_q2.py
# ---------------------------

# This program shows how to look for a certain value in a list and change it to something else. It
# has a function that takes three things: a list, the value you want to find, and the value you want
# to replace it with. The function goes through the list one item at a time, and whenever it sees
# the value you’re looking for, it changes it to the new value. The program also includes two
# examples: one replaces the number 2 with 5, and the other replaces the word "apple" with "orange".
# This makes it easy to see how the function works with different kinds of lists.

def find_and_replace(lst, find_val, replace_val):

    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val)
      in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """

    # Step 1 — Validate that lst is a list
    if not isinstance(lst, list):
        return -1  # Return -1 if lst is not a list

    # Step 2 — Replace all occurrences of find_val with replace_val
    # Using the for loop, loop the number of items in the list
    for index in range(len(lst)):
        # if the current item in the lst matches the searched item, the current
        # item in the lst will be replaced by the expected replace value
        if lst[index] == find_val:
            lst[index] = replace_val

    # Step 3 — Return the modified list
    return lst


# Task 2 — Invoke the function with the given scenarios

# Scenario 1
result1 = find_and_replace([1, 2, 3, 4, 2, 2], 2, 5)
print("Scenario 1 function call parameters are:", "find and replace","lst=","[1, 2, 3, 4, 2, 2]", "find_val=", 2, "replace_val=",5)

print("Scenario 1 result:", result1)

# Scenario 2
result2 = find_and_replace(["apple", "banana", "apple"], "apple", "orange")
print("Scenario 2 function call parameters are:", "find and replace","lst=",["apple", "banana", "apple"], "find_val=", "apple", "replace_val=","orange")

print("Scenario 2 result:", result2)