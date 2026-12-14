# function definition 
def square(size):
    # IPO Docstring to document the function
    """Draws a square using '#' signs to the screen # what the function does

    Args:
        size (int): the width and height of the square # arguments function accepts

    Returns:
        None (simply prints the square) # what function returns
    """
    # create a data validation line to only accept integer arguments for square() function
    # this avoids the program to crash when an argument different to an integer is provided
    if type(size) != int:
        return 

    # create a for loop to print the character to a given argument (size), each iteration of size
    for i in range(size):
        print("#" * size)

if __name__ == '__main__':

    # regular size square, valid output 
    # output: a square made of # with height and width of 5 (5x5)
    square(5)
    print()

    # small size square, valid output 
    # output: a square made of # with height and width of 3 (3x3)
    square(3)
    print()

    # large size square, valid output 
    # output: a square made of # with height and width of 15 (15x15)
    square(15)
    print()

    # negative value, no output
    square(-5)

    # invalid data (zero value), no output (edge case)
    square(0)

    # invalid data type (string), no output
    square("apple")

    # invalid data type (float), no output
    square(5.9)
