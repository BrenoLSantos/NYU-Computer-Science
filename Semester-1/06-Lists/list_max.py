# it's a self-made version of the Python built-in max() function
# beyond returning the largest value in a list, it also returns all the numbers of the indexes where it appears

def list_max(the_list):
    """Finds the largest element in a list and every location where it appears.

    Args:
        the_list (list): The list to search. Every element has the same data type.

    Returns:
        tuple: The largest element, then a list of every index where it is found.
            For an empty list, returns False and an empty list.
    """
        # list_max receives a list as argument and goes through each factor of it.
        # make sure if an empty list is provided, the program will return the largest as False, followed by the list empty
    locations = []
    if len(the_list) == 0:
        largest = False
        return largest, locations
    # Give largest an initial value to do operations with it. Recommended: largest = the_list[0], since it's not an empty list will be at least one factor.
    # Go through each value in the list, and if it's larger then the value stored largest, the variable largest is reassigned with this new value. 
    largest = the_list[0]
    for item in the_list:
        if item > largest:
            largest = item
    # Once the loop is done, we need to check the index of each time the largest value appears in the list.
    # Use the method .index(value, start)
        # Create a value that increases by 1 each iteration of the for loop. Will be used to avoid .index() being stuck only to the first occurancy of the value.
        # Add to the locations list only if it hasn't been added before, to avoid doubled values.
        # return largest and locations, comma separately
    prod_ind = 0
    for prod in the_list:
        if prod == largest:
            index = the_list.index(prod, prod_ind)
            if index not in locations:
                locations.append(index)
        prod_ind += 1
    return largest, locations

def run_tests():
    # It checks what happens when an empty string is provided
    # I chose it's the only case the program returns a bool and an empty string, instead of the regular return values
    assert list_max([]) == (False, []), "There's a problem"

    # It checks what happens when the values provided are all valid (int) and the mode of the largest value is 1
    # I chose it presents how the code works normally, when all given values are the same data type (int).
    assert list_max([4, 6, 2, 8, 13, 56]) == (56, [5]), "There's a problem"

    # It checks what happens when the values provided are all valid (string) and the mode of the largest value is 2
    # I chose it presents how the code works normally, when all given values are the same data type (str).    
    assert list_max(["zebra", "doce", "caramelo", "zebra", "airplane", "run"]) == ("zebra", [0, 3]), "There's a problem"
    
    # It checks what happens when the values provided are all valid (float) and the mode of the largest value is 4
    # I chose it presents how the code works normally, when all given values are the same data type (float).  
    assert list_max([6.9, 6.9, 6.9, 6.9, 6.8]) == (6.9, [0, 1, 2, 3]), "There's a problem"

    # It checks what happens when the values provided are all valid (int) and negative, and the mode of the largest value is 2
    # I chose it presents how the code works normally, when all given values are the same data type (int) and negative indexing that starts from 1 backwards, instead of 0.  
    assert list_max([-87, -2, -45, -1]) == (-1, [3]), "There's a problem"

if __name__ == '__main__':

    run_tests()
    print("Test passed")
