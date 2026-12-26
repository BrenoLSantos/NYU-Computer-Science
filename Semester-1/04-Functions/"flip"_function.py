def flip(word):
    """Swaps the first half of a string with the second half.

    Args:
        word (str): The string to flip.

    Returns:
        str: The flipped string. If the string has an odd number of characters,
            the middle character stays in the middle. An empty string is
            returned unchanged.
    """
    # create a variable to store the word's character after the modification
    # if word is an empty string returns it without any modifications
    # create a variable to be able to use the character index in operations (.index() is confusing, only considers first occurance of the character)
    # instead, if create a variable for index starting at 0, that increases by 1 after each iteration, we'll be able to have an "artificial index" - I made a search to figure it out
    if word == "":
        return word
    part_a = ""
    part_b = ""
    part_extra = ""
    index = 0
    # there're three cases, string in first half (adds to part_a), second half (adds to part_b), or equals to middle index (adds to part_extra)
    for char in word:
        if len(word) % 2 == 0:
            if index in range(len(word)//2):
                part_a += char
            elif index in range(len(word)//2, len(word)):
                part_b += char
        else:
            if index in range((len(word)-1)//2):
                part_a += char
            elif index == ((len(word)-1)//2): 
                part_extra += char
            elif index in range(((len(word)-1)//2)+1, len(word)):
                part_b += char
        index += 1
    # when it's done, joint the three separate variables into one string
    return part_b + part_extra + part_a

def run_tests():
    # 5 assert statements:
    # it checks the program when input is valid
    # chose it because it's a normal impact with an odd length
    assert flip("house") == "seuho", "Program should perform normally when input given is valid"
    # it checks the program when input is valid
    # chose it because it's a normal impact with an even length
    assert flip("casa") == "saca", "Program should perform normally when input given is valid"
    # it checks the program when input is missing
    # chose it because the argument isn't provided, returning an empty string
    assert flip("") == "", "Program should return an empty string when no word is provided"
    # it checks the program when input is valid
    # chose it because it's a normal input with an odd length (due to space)
    assert flip("Ca Sa") == "Sa Ca", "Program should perform normally when input given is valid (it can include space)"
    # 5 assert statements:
    # it checks the program when input is valid
    # chose it because it's a normal input with both digits and alphabetic characters
    assert flip("89dh21") == "h2189d", "Program should perform normally when input given is valid"

if __name__ == '__main__':
    # when the program starts, run your unit tests to prove your function works
    word = input("Enter a word: ")
    run_tests()
    print("Test passed")
