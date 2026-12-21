def is_abundant(num):
    """Determines if a given integer is an abundant number.

    Args:
        num (int): The integer being evaluated.

    Returns:
        bool or str: True if num is an abundant number, False if it is not abundant
            (including 0 and negative integers). Returns "Invalid Input(s)"
            if the argument is not an integer.
    """
    # use if statements to identify it num is an abundant number (sum of its divisor > number itself)
    # 0 and 1 aren't perfect, so aren't negative integers
    if type(num) == int:
        if num == 1 or num == 0 or num < 0:
            return False
        is_divisor = 0
        for i in range(1, num):
            if num % i == 0: 
                is_divisor += i
        if num < is_divisor:
            return True
        return False
    else:
        return "Invalid Input(s)"
# don't use print() and input() functions, only the return keyword and if statements
# use IPO Docstring to explain what the function is about in the very beginning of it
# for the test requirements to be satisfied, 5 function calls need to be writeen
    # under the following conditions: 
        # abudant numbers
        # non-abundant positive integers
        # perfect numbers
        # zero
        # negative numbers
        # invalid inputs (float/string)
    # Include a comment explaining why you chose each function call and the expected output

if __name__ == '__main__':

    # Determines if a given integer is an abundant number.
    # it has to be one given argument
    # chose it because 36 is an abundant number
    # expected output: True
    is_abundant(36)
    # Determines if a given integer is an abundant number.
    # it has to be one given argument
    # chose it because 7 is positive but not an abundant number
    # expected output: False
    is_abundant(7)
    # Determines if a given integer is an abundant number.
    # it has to be one given argument
    # chose it because 6 is a perfect number, so not abundant
    # expected output: False
    is_abundant(6)
    # Determines if a given integer is an abundant number.
    # it has to be one given argument
    # chose it because 0 isn't an abundant number
    # expected output: False
    is_abundant(0)
    # Determines if a given integer is an abundant number.
    # it has to be one given argument
    # chose it because -94 isn't an abundant number (negative)
    # expected output: False
    is_abundant(-94)
    # Determines if a given integer is an abundant number.
    # it has to be one given argument
    # chose it because 85.3 is an invalid input (float)
    # expected output: "Invalid Input(s)"
    is_abundant(85.3)
    # Determines if a given integer is an abundant number.
    # it has to be one given argument
    # chose it because 85.3 is an invalid input (string)
    # expected output: "Invalid input(s)"
    is_abundant("soap")
