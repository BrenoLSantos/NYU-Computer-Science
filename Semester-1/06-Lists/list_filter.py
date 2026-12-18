def list_filter(the_list, value, mode):
    """Makes a new list holding only the elements that pass a filter.

    Args:
        the_list (list): The list to filter. It is not changed.
        value: The value each element is compared with. It can be any data type.
        mode (str): 'above', 'equal' or 'below', in any combination of upper
            and lower case.

    Returns:
        list: A new list of the elements above, equal to or below the value,
            in their original order, or the boolean False if the mode is not valid.
    """
    # First make sure creating a new list to don't change the original one
    # If the mode value provided is invalid or the list provided is empty, the program should return False.
    new_list = []
    if mode.lower() not in ['below', 'equal', 'above']:
        return False
    # Go though each item in the_list
    # There are three mode cases: below (item < value), equal (item == value), and above (item > value)
    # Also if the conditions are satisfied (in case new_list goes empty), return an empty list
    for item in the_list:
        if mode.lower() == 'below':
            if item < value:
                new_list.append(item)
        elif mode.lower() == 'equal':
            if item == value:
                new_list.append(item)
        elif mode.lower() == 'above':
            if item > value:
                new_list.append(item)
    if len(new_list) == 0 or len(the_list) == 0:
        return []
    return new_list

def run_tests():
    # It checks what happens when all given input values are valid (and it won't generate an empty list)
    # I chose it to show what happens when the program works normally with valid input values.
    assert list_filter([0, 1, 2, 3, 4], 3, 'above') == [4], "There's something wrong."
    # It checks what happens when all given input values are valid and negative (and it won't generate an empty list)
    # I chose it to show what happens when the program works normally with valid input values, but also to show the mode works with negatives.
    assert list_filter([-45, 1, 532, -5, 4, -56], -6, 'below') == [-45, -56], "There's something wrong."
    # It checks what happens when all given input values are valid and strings this time (and it won't generate an empty list)
    # I chose it to show what happens when the program works normally with valid input values (with strings to prove it can be any data type - they are compared based on Unicode Table).
    assert list_filter(["butter", "high", "chocolate"], "hi", 'below') == ["butter", "chocolate"], "There's something wrong."
    # It checks what happens when all given input values are valid (and it won't generate an empty list)
    # I chose it to show what happens when the program works normally with valid input values (float), and also testing the mode "equal".
    assert list_filter([5.34, 58.3, 89.9, 89.9, 50.4, 90.8], 89.9, 'equal') == [89.9, 89.9], "There's something wrong."
    # It checks what happens when all given input values are valid (but will generate an empty list because of the given mode and value)
    # I chose it to show what happens when even with valid input an empty list may be generated if value and mode condition isn't satisfied.
    assert list_filter([1, 2, 3, 4, 5], 6, 'above') == [], "There's something wrong."
    # It checks what happens when an empty list is provided as input value.
    # I chose it to show what happens if no list value is given, then the program just returns the empty list.
    assert list_filter([], 6, 'above') == [], "There's something wrong."

if __name__ == '__main__':
    run_tests()
    print("Test passed")

