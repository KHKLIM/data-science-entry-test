# PROGRAM NAME=updated_q3.py
# ---------------------------
# This program is basically used to add or change information inside something called a dictionary,
# which is just a simple way for the computer to store details in pairs, like a label and its value.
# The function checks that the information we give it is in the right format, and then it either
# adds new details or updates the ones that are already there. The two examples at the end show how
# it works: one adds a new piece of information (the city someone lives in), and the other changes
# an existing detail (the model of a car). It’s just a simple way to keep information updated.

def update_dictionary(dct, new_key, new_value):
    """
    Task
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - dct must be a dictionary.
    - new_key is the key to be added or updated.
    - new_value is the value to store for that key.
    - Return the updated dictionary.
    """

    # Step 1 — Validate input: dct must be a dictionary
    if not isinstance(dct, dict):
        return -1  # Return -1 if the first argument is not a dictionary

    # Step 2 — Add or update the key-value pair
    dct[new_key] = new_value

    # Step 3 — Return the updated dictionary
    return dct

# Scenario 1 — Add a new key-value pair
result1 = update_dictionary({"name": "John", "age": 30}, "city", "Singapore")
print("Scenario 1 result:", result1)
# Output: {"name": "John", "age": 30, "city": "Singapore"}

# Scenario 2 — Update an existing key
result2 = update_dictionary({"brand": "Toyota", "model": "Altis"}, "model", "Cross")
print("Scenario 2 result:", result2)
# Output: {"brand": "Toyota", "model": "Cross"}
