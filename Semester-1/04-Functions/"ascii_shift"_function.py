# this exercise uses the values (index) of the characters based on the ASCII table
def ascii_shift(word, direction):
    """Shifts each letter in a string one position up or down the alphabet.

    Args:
        word (str): The string to shift.
        direction (str): The direction to shift, either 'up' or 'down'.
            This is case sensitive.

    Returns:
        str: The new string. Letters wrap around the ends of the alphabet and
            keep their case, and all other characters are left as they are.
            The original string is returned if the direction is not valid.
    """
    # create a variable to store the word's character after the modification
    ascii_changed = ""
    # make sure the input values provided are according what the prompt asks:
        # word: cannot be empty
        # direction: has to be either up or down (insensitive)
    if word == "" or direction.lower() not in ["up", "down"]:
        return word
    # shifting up
    # create a new word adding all characters of the word changed 1 value up based on the ascii table (non-alphabetic characters doesn't change)
    # when the characters is Z or z you need to subtract 25 from it to get to A/a, instead of doing plus 1
    if direction.lower() == "up":
        for i in word:
            if i.isalpha() == True:
                if i in "zZ":
                    ascii_changed += chr(ord(i)-25)
                else:
                    ascii_changed += chr(ord(i)+1)
            else:
                ascii_changed += i
        return ascii_changed
     # shifting down
    # create a new word adding all characters of the word changed 1 value down based on the ascii table (non-alphabetic characters doesn't change)
    # when the characters is A or a you need to add 25 to it to get to Z/z, instead of doing minus 1
    if direction.lower() == "down":
        for i in word:
            if i.isalpha() == True:
                if i in "aA":
                    ascii_changed += chr(ord(i)+25)
                else:
                    ascii_changed += chr(ord(i)-1)
            else:
                ascii_changed += i
        return ascii_changed

def run_tests():
    # 5 assert statements:
    # it checks the program when inputs are valid
    # chose it because it's normal inputs and direction starting with uppercase (to attempt case insensitiveness)
    assert ascii_shift("car", "Down") == "bzq", "Program should perform normally when both inputs given are valid"
    # it checks the program when direction value is missing
    # chose it because no value for direction is provided, so the string returns unchanged
    assert ascii_shift("ranch", "") == "ranch", "Program should empty string when no direction value is provided"
    # it checks the program when word is missing
    # chose it because no value for word was given, then it returns an empty string
    assert ascii_shift("", "Up") == "", "Program should empty string when no word is provided"
    # it checks the program when direction input is invalid 
    # chose it because it shows that one direction value is different to the expect the word remains unchanged
    assert ascii_shift("proper", "Right") == "proper", "Program should perform normally when both values are valid (regardless of their case)"
    # it checks the program when word has non-alphabetic characters (such as numbers and symbols)
    # chose it because the program performs normally, just keep the non-alphabetic characters unchanged
    assert ascii_shift("mylove9#$", "up") == "nzmpwf9#$", "Program should keep non-alphabetic characters unchanged but manipulate the alphabetic ones normally"

if __name__ == '__main__':
    # when the program starts, run your unit tests to prove your function works
    word = input("Enter a word: ")
    direction = input("Enter a direction (up/down): ")
    run_tests()
    print("Test passed")
