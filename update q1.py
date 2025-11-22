def swap(x, y):
    # """
    # Task 1
    # - Create a function that would swap the value of x and y using only x and y as variables.
    # - x and y must be numeric.
    # - Return -1 if x and y is not numeric, and
    # - print the swapped values if both x and y are numeric.
    # """

    #Work through function
    # Step 1 - Validate the variables x and y are numerics (i.e. integer or float)
    # If not an integer or float, return an error code of -1.
    if not( isinstance(x, (int, float)) and isinstance(y, (int, float))):
        return -1

    print("BEFORE Swapped values ", x, y)

    # Step 2 - At this point if code still runs, means that x and y are both numerics. The variables
    # are swapped using a tuple operation
    x, y = y, x

    # Step 3 - Print the swapped values
    print("AFTER Swapped values ", x, y)

    # Step 4 - Return values to the calling function
    return(x, y)


# Task 2
# Invoke the function "swap" using the following scenarios:
# Use function call to swap with values - "Apple", 10
print(swap("Apple", 10))

# Use function call to swap with values -  9, 17
print(swap(9, 17))

###################################### End of Code