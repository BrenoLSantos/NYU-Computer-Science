def is_perfect(num):
    """Determines if a given integer is a perfect number.

    Args:
        num (int): The integer being evaluated.

    Returns:
        bool or str: True if num is a perfect number, False if it is not perfect
            (including 1, 0, and negative integers). Returns "Invalid Input(s)"
            if the argument is not an integer.
    """
    # use if statements to identify it num is a perfect number (sum of its divisor == number itself)
    # 0 and 1 aren't perfect, so aren't negative integers
    if type(num) == int:
        if num == 1 or num == 0 or num < 0:
            return False
        is_divisor = 0
        for i in range(1, num):
            if num % i == 0: 
                is_divisor += i
        if num == is_divisor:
            return True
        return False
    else:
        return "Invalid Inputs"
# don't use print() and input() functions, only the return keyword and if statements
# use IPO Docstring to explain what the function is about in the very beginning of it
# for the test requirements to be satisfied, 5 function calls need to be writeen
    # under the following conditions: 
        # perfect numbers
        # non-perfect positive integers
        # special case 1
        # zero
        # negative numbers
        # invalid data types (float/string)
    # Include a comment explaining why you chose each function call and the expected output

if __name__ == '__main__':

    # Determines if a given integer is a perfect number
    # it has to be one integer as argument
    # chose it because 28 is a perfect number
    # expected output: True
    is_perfect(28)
    # Determines if a given integer is a perfect number
    # it has to be one integer as argument
    # chose it because 17 is a positive integer but not a perfect number
    # expected output: False
    is_perfect(17)
    # Determines if a given integer is a perfect number
    # it has to be one integer as argument
    # chose it because 1 is a special case
    # expected output: False
    is_perfect(1)
    # Determines if a given integer is a perfect number
    # it has to be one integer as argument
    # chose it because 0 is a special case
    # expected output: False
    is_perfect(0)
    # Determines if a given integer is a perfect number
    # it has to be one integer as argument
    # chose it because -56 is a special case (negative number)
    # expected output: False
    is_perfect(-56)
    # Determines if a given integer is a perfect number
    # it has to be one integer as argument
    # chose it because it's an invalid input (float)
    # expected output: "Invalid Input(s)"
    is_perfect(5.84)
    # Determines if a given integer is a perfect number
    # it has to be one integer as argument
    # chose it because it's an invalid input (string)
    # expected output: "Invalid Input(s)"
    is_perfect("cast")
