# this exercise uses randomly selected characters
import random

def add_characters(word, count, characters, seed):
    """Adds random characters after each character in a string.

    Args:
        word (str): The string to scramble.
        count (int): How many random characters to add after each character.
        characters (str): The characters to pick from.
        seed: The seed value for the random number generator. It can be any
            data type.

    Returns:
        str: The new string. The original string is returned if it is empty,
            if count is zero or negative, or if characters is empty.
    """
    # after each char of word:
    # add the given amount (count) of character picked randomly from the given collection (characters).
    # and a seed value, as usual (defined in the beginning)
    random.seed(seed)
    new_word = ""
    if (word == "") or (count == 0 or count < 0) or (characters == ""):
        return word
    for i in word: 
        new_word += i
        for i in range(count):
            new_word += str(random.choice(characters))
    return new_word

def run_tests():
    # it checks when all the inputs given are valid.
    # I chose it because the user needs to make sure the program structure is correct when inputs are all valid.
    assert add_characters("Breno", 3, "abc", 89) == "Baccrbabeaabnbaboccb", "Error in the program structure. When all input values are valid it should return a valid output."

    # it checks when string is empty.
    # I chose it because the user needs to make sure the string isn't empty to return a modified word.
    assert add_characters("", 9, "hjk", 7) == "", "If provided word is an empty string it will return an empty string eventually."

    # it checks when one input is not as expected (count)
    # I chose it because the user needs to make sure to give a positive integer as count value, otherwise will return word as it is.
    assert add_characters("Bruno", -8, "dfg", 34) == "Bruno", "Error in the program structure. When all input values are valid it should return a valid output."

    # it checks when all the inputs given are valid.
    # I chose it because the user needs to make sure the program structure is correct when inputs are all valid (yes, seed can be any data type).
    assert add_characters("Carol", 2, "bnm", 9.3) == "Cnbabmrbnomblmm", "Error in the program structure. When all input values are valid it should return a valid output."

    # it checks when one of the inputs is invalid (word)
    # I chose it because the user needs to make sure all the given inputs are valid
    assert add_characters("8", 4, "wer", 7) == "8ewer", "Error in the program structure. When all input values are valid it should return a valid output."


if __name__ == '__main__':
    word = input("Enter a word: ")
    count = int(input("Enter a count value: "))
    characters = input("Enter a collection of characters: ")
    seed = input("Enter a seed: ")
    run_tests()
    print("Test Passed")
