# this exercise uses the characters values (index) based on the ASCII table
def direction_shift(word, direction):
    """Shifts every character in a string one position to the left or right.

    Args:
        word (str): The string to shift.
        direction (str): The direction to shift, either 'left' or 'right'.
            This is case sensitive.

    Returns:
        str: The shifted string. The original string is returned if it is
            empty or if the direction is not valid.
    """
    # create a variable to store the word's character after the modification
    shifted_word = ""
    # make sure the input values provided are according what the prompt asks:
        # word: cannot be empty
        # direction; has to be either right or left (insensitive)
    if word == ""  or direction.lower() not in ["right", "left"]:
        return word
    # shifting right
    # create a new word adding all characters of word excluding the last one, which is added as first letter instead
    if direction.lower() == "right":
        shifted_word += word[-1]
        for i in range(len(word) - 1):
            shifted_word += word[i]
        return shifted_word
    # create a new word adding all characters of word excluding the first one, which is added at the end instead
    # shifting left
    if direction.lower() == "left":
        for i in range(1, len(word)):
            shifted_word += word[i]
        shifted_word += word[0]
        return shifted_word

def run_tests():
    # 5 assert statements:
    # it checks the program when inputs are valid
    # chose it because it's normal inputs and will move the given word to the left
    assert direction_shift("morning", "left") == "orningm", "Program should accept two valid inputs normally"
    # chose it because it's an invalid input (up), shall return the string without modification
    # it checks the program when direction input is invalid
    assert direction_shift("soup", "up") == "soup", "Program should return string without modification if direction is invalid"
    # it checks the program when word input isn't given
    # chose it because it's an empty string (word wasn't provided), word will return normally no modifications made to it
    assert direction_shift("", "left") == "", "Program should return no string if no string is given"
    # it checks the program when there's a different case to the direction provided value
    # chose it's a case insensitive case. "Right" starts with uppercase, but the word will normally me moved to the right
    assert direction_shift("warrior", "Right") == "rwarrio", "Program should accept two valid inputs normally"
    # it checks the program when direction value isn't provided
    # chose it because no information is provided to direction, word will return without modification
    assert direction_shift("river", "") == "river", "Program should return string without modification if direction is not provided"
    # it checks the program when the word is made by only two characters
    # chose it because it's a two character word, they're just reversed (right/left lead to same result)
    assert direction_shift("up", "right") == "pu", "Program should return string without modification if direction is not provided"

if __name__ == '__main__':
    word = input("Enter a word: ")
    direction = input("Enter a direction (right/left): ")
    # when the program starts, run your unit tests to prove your function works
    run_tests()
    print("Test passed")
