# it's a self-made version of Python's built-in method, used to add an item to a list according to its index value
# a function, not a method, so the list you're adding two needs to be sent as an argument

def list_insert(the_list, location, value_to_insert):
    """Inserts a value into a list at a given location.

    Args:
        the_list (list): The list to insert into.
        location (int): The index the new value should end up at. Negative
            indexes count from the end of the list, as they do in Python.
        value_to_insert: The value to insert. It can be any data type.

    Returns:
        list: A list with the value inserted at the location, or the boolean
            False if the location is not valid.
    """
    # First, in order to add or remove and item to a list, the clever move is to create a new list in which you can send the values to.
    # The program must to return False in the following cases: 
        # If the given index (location) is out of range / greater than the length of the given list
        # Also consider it being negative, and, since it starts at -1 instead of 0, location cannot be greater than the length of the list -1.
        # Finally, if an empty string is provided and the location value is not 0
    new_list = []
    if location > len(the_list) or location < -(len(the_list))-1 or (the_list == [] and location != 0):
        return False
    # Go through each item of the given list.
        # Case #1: location is positive
            # adds all the values to the new list, but if index of the item equals the given value for location, value_to_insert is added to the new list.
        # Case #2: location is negative
            # adds all the values to the new list, but when comparing to the negative indexing is a little complex.
            # is the process of understanding what value the negative index represents as normal indexing.
            # for that, do the length of the list + negative location.
            # if index of item equals the length of the list + negative location, value_to_insert is added to the new list.
        # When location == len(new_list), it would normally add the value_to_insert to the list
        # to do so, create a final if statement.
    for item in the_list:
        if location >= 0:
            if the_list.index(item) == location:
                new_list.append(value_to_insert)
                new_list.append(item)
                continue
            new_list.append(item)
        else:
            if the_list.index(item) == (len(the_list)+location):
                new_list.append(value_to_insert)
                new_list.append(item)
                continue
            new_list.append(item)
    if location == len(new_list):
        new_list.append(value_to_insert)
    return new_list

def run_tests():
    # It checks what happens when all given input values are valid.
    # I chose it to show what happens when the program works normally with valid input values.
    assert list_insert([1, 5, 4], 1, 'José') == [1, "José", 5, 4], "There's something wrong"
    # It checks what happens when all given input values are valid, but with edge location.
    # I chose it to show what happens when the program works normally with valid input values and the given location == length(new_list) -> edge case.
    assert list_insert([67, 78, 89, 900], 4, 'Carlos') == [67, 78, 89, 900, "Carlos"], "There's something wrong"
    # It checks what happens when all given input values are valid, but location is negative.
    # I chose it to show what happens when the program works normally with valid input values but with negative indexing.
    assert list_insert([5, 9, 120, 492], -2, 'OiOiOi') == [5, 9, "OiOiOi", 120, 492], "There's something wrong"
    # It checks what happens when all given input values are valid (this time string).
    # I chose it to show what happens when the program works normally with valid input values, but location is completely out of range (will return False).
    assert list_insert(["Oi", "Hello", 555, "Salut", "Hola"], 9, "Run") == False, "There's something wrong"
    # It checks what happens when all given input values are valid and edge case (location == 0).
    # I chose it to show what happens when the program works normally with valid input values and the value is added to the beginning of the new_list.
    assert list_insert([1, 2, 3, 4, 5], 0, "Pokemon Season 8 has the best opening theme song") == ["Pokemon Season 8 has the best opening theme song", 1, 2, 3, 4, 5], "There's something wrong"


if __name__ == '__main__':

    # when the program starts, run your unit tests to prove your function works
    run_tests()
    print("Test passed")
