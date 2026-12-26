def remove_characters(word, count):
    """Keeps one character, removes the next few, and repeats to the end.

    Args:
        word (str): The string to work on.
        count (int): How many characters to remove after each one that is kept.

    Returns:
        str: The new string. The original string is returned if count is zero
            or negative. An empty string is returned unchanged.
    """
    # If there the count value is invalid - negative or zero - or word is empty return word
    # Make a slice of the word with the step giving by the user (count). For each character o that slice add to new_string.
    if (count == 0 or count < 0) or (word == ""): 
        return word
    new_word = ""
    for char in word[::count+1]:
        new_word += char
    return new_word


def run_tests():
    # Write at least 5 assert statements here. 
    # it checks when all the inputs given are valid.
    # I chose it because the user needs to make sure the program structure is correct when inputs are all valid.
    assert remove_characters("Breno", 1) == "Beo", "Error in the program structure. When all input values are valid it should return a valid output."

    # it checks when string is empty.
    # I chose it because the user needs to make sure the string isn't empty to return a modified word.
    assert remove_characters("", 3) == "", "If provided word is an empty string it will return an empty string eventually."

    # it checks when one input is not as expected (count)
    # I chose it because the user needs to make sure to give a positive integer as count value, otherwise will return word as it is.
    assert remove_characters("Lorenna", -6) == "Lorenna", "Error in the program structure. When all input values are valid it should return a valid output."

    # it checks when all the inputs given are valid.
    # I chose it because the user needs to make sure the program structure is correct when inputs are all valid (yes, seed can be any data type).
    assert remove_characters("Gustavo Lima", 2) == "Gtoi", "Error in the program structure. When all input values are valid it should return a valid output."

    # it checks when one of the inputs is invalid (word)
    # I chose it because the user needs to make sure all the given inputs are valid
    assert remove_characters("Eight", 4) == "E", "Error in the program structure. When all input values are valid it should return a valid output."



if __name__ == '__main__':
    # Prompt the user for the values: a word and count value
    word = input("Enter a word: ")
    count = int(input("Enter a count value: "))
    run_tests()
    print("Test passed")
