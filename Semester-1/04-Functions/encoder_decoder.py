import random

# Paste your five functions from A7.3 here: direction_shift, ascii_shift, flip, add_characters and remove_characters.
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
    # create a variable to store the new word after the modification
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

# Write your new functions here

def add_hashtags(word, count, modification):
    """Adds hashtags to a string that has space characters or space characters to hashtags.

    Args:
        word (str): The string to be added hashtags.
        count (int): Number of hashtags to be added per blank space.
        modification (int): Whether you want to transform the blank spaces into hashtags (1) or the inverse (2).

    Returns:
        str: The modified string. The original string is returned if it is
            empty, if count is zero or negative, or if modification isn't 1 or 2.
    """
    if word == "" or count <= 0 or modification not in [1, 2]:
        return word
    new_word = ""
    number_hashtags = 0
    for char in word:
        if modification == 1:
            if char != " ":
                new_word += char
            else: 
                new_word += "#" * count
        elif modification == 2:
            if char != "#":
                new_word += char
            else: 
                number_hashtags += 1
                if number_hashtags == count:
                    new_word += " "
                    number_hashtags = 0
    return new_word
  
if __name__ == '__main__':
    # Write your menu here (Part 1).
    while True:
        user_choice = input("(e)ncode, (d)ecode or (q)uit: ")
        seed = 24
        count = 2
        characters = "ABC"

        if user_choice == "e":  
            message = input("Write your message: ")
            e_pattern = input("Write your encoding pattern (type ONLY three of the following - A X U D F L R H : ")
            accepted_char = ""
            skip_char = ""
            for char in e_pattern:
                if char not in "AXUDFLRHaxudflrh":
                    skip_char += char
                else:
                    accepted_char += char
            for skip in skip_char:
                print(f"Warning: skipping unknown letter {skip}")
                
            encoded_message = message
            for pattern in accepted_char:
                if pattern in "aA":
                    encoded_message = add_characters(encoded_message, count, characters, seed)
                elif pattern in "xX":
                    encoded_message = remove_characters(encoded_message, count)
                elif pattern in "uU":
                    encoded_message = ascii_shift(encoded_message, "up")
                elif pattern in "dD":
                    encoded_message = ascii_shift(encoded_message, "down")
                elif pattern in "fF":
                    encoded_message = flip(encoded_message)
                elif pattern in "lL":
                    encoded_message = direction_shift(encoded_message, "left")
                elif pattern in "rR":
                    encoded_message = direction_shift(encoded_message, "right")
                elif pattern in "hH": 
                    encoded_message = add_hashtags(encoded_message, count, 1)
            print(f"Encoded: {encoded_message}")

        elif user_choice == "d":
            message = input("Write your message: ")
            e_pattern = input("Write your decoding pattern (type same as encoding): ")
            accepted_char = ""
            skip_char = ""
            for char in e_pattern:
                if char not in "AXUDFLRHaxudflrh":
                    skip_char += char
                else:
                    accepted_char += char
            for skip in skip_char:
                print(f"Warning: skipping unknown letter {skip}")

            decoded_message = message
            for pattern in accepted_char[::-1]:
                if pattern in "aA":
                    decoded_message = remove_characters(decoded_message, count)
                elif pattern in "xX":
                    decoded_message = add_characters(decoded_message, count, characters, seed)
                elif pattern in "uU":
                    decoded_message = ascii_shift(decoded_message, "down")
                elif pattern in "dD":
                    decoded_message = ascii_shift(decoded_message, "up")
                elif pattern in "fF":
                    decoded_message = flip(decoded_message)
                elif pattern in "lL":
                    decoded_message = direction_shift(decoded_message, "right")
                elif pattern in "rR":
                    decoded_message = direction_shift(decoded_message, "left")
                elif pattern in "hH": 
                    decoded_message = add_hashtags(decoded_message, count, 2)
            print(f"Decoded: {decoded_message}")

        elif user_choice == "q":
            print("\nThank you, bye! :)")
            break
